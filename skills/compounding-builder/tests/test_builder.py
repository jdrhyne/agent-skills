"""Offline CLI and Dynamic Workflow contract tests (no model or host account needed)."""

import ast
import asyncio
import contextlib
from http.server import BaseHTTPRequestHandler, HTTPServer
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest

SKILL = Path(__file__).resolve().parents[1]
PASS = [sys.executable, "-c", "pass"]
FAIL = [sys.executable, "-c", "raise SystemExit(7)"]


class Project(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name).resolve()
        self.config = self.project / ".compounding/guardrails.json"
        self.config.parent.mkdir()
        self.plan([PASS])
        self.calls = []

    def plan(self, commands):
        self.config.write_text(json.dumps({"verify_commands": commands}), encoding="utf-8")

    def cli(self, script, *args, stdin=None):
        return subprocess.run([sys.executable, str(SKILL / "scripts" / script), *args],
                              cwd=self.project, input=stdin, text=True, capture_output=True,
                              timeout=10)

    def workflow(self, name, respond, **args):
        async def agent(prompt, schema, role, **options):
            self.calls.append((role, options))
            return respond(role, prompt)

        async def parallel(items, fn):
            return await asyncio.gather(*(fn(item) for item in items))

        entry = SKILL / "workflows" / name
        code = compile(entry.read_text(), str(entry), "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
        context = {"args": {"skill_dir": str(SKILL), **args}, "WORKSPACES": (str(self.project),),
                   "agent": agent, "parallel": parallel, "phase": lambda _: None}
        initial_cwd = Path.cwd()
        try:
            os.chdir(self.project)
            with contextlib.redirect_stdout(io.StringIO()) as output:
                asyncio.run(eval(code, context))
            return json.loads(output.getvalue())
        finally:
            os.chdir(initial_cwd)

    def loop(self, respond, **args):
        return self.workflow("autonomous_loop.py", respond, goal="Exercise the fixture", **args)


def approval():
    return {"verdict": "approve", "blockers": [], "evidence": "fixture observed"}


class CheckTests(Project):
    def test_all_checks_and_real_exit_codes(self):
        self.plan([PASS, FAIL, PASS])
        proc = self.cli("verify.py")
        receipt = json.loads(proc.stdout)
        self.assertEqual((proc.returncode, receipt["unrun"]), (1, 1))
        self.assertEqual([c["exit_code"] for c in receipt["checks"]], [0, 7])
        self.assertFalse(receipt["passed"])

    def test_timeout_and_unavailable_command_block(self):
        for cmd in ([sys.executable, "-c", "import time; time.sleep(10)"], ["absent-fixture-command"]):
            with self.subTest(cmd=cmd):
                self.plan([cmd])
                proc = self.cli("verify.py", "--timeout", "1")
                self.assertEqual(proc.returncode, 1)
                result = json.loads(proc.stdout)
                self.assertFalse(result["passed"])
                self.assertIn("error", result["checks"][0])

    def test_invalid_plans_fail_before_any_execution(self):
        for commands in ([], ["echo old-shell-string"], [PASS, []]):
            with self.subTest(commands=commands):
                self.plan(commands)
                proc = self.cli("verify.py")
                self.assertEqual(proc.returncode, 2)
                self.assertFalse(json.loads(proc.stdout)["passed"])

    def test_project_cwd_and_literal_arguments(self):
        (self.project / "file with spaces").touch()
        cmd = [sys.executable, "-c", "import sys,pathlib; assert pathlib.Path(sys.argv[1]).is_file()",
               "file with spaces"]
        self.plan([cmd, PASS])
        proc = self.cli("verify.py")
        self.assertEqual(proc.returncode, 0)
        receipt = json.loads(proc.stdout)
        self.assertTrue(receipt["passed"])
        self.assertEqual(len(receipt["checks"]), 2)


class WorkflowTests(Project):
    def setUp(self):
        super().setUp()
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)

    def test_kickoff_uses_three_read_only_lenses(self):
        result = self.workflow("kickoff_audit.py", lambda role, prompt: role, idea="fixture")
        self.assertEqual(result["status"], "DRAFT")
        self.assertEqual(len(self.calls), 4)
        self.assertTrue(all(opts["type_name"] == "research" for _, opts in self.calls))

    def test_empty_plan_does_not_launch_a_worker(self):
        self.plan([])
        with self.assertRaisesRegex(ValueError, "at least one"):
            self.loop(lambda *_: self.fail(), mode="review_only")
        self.assertFalse(self.calls)

    def test_failing_check_cannot_be_greened_by_reviewers(self):
        self.plan([FAIL])
        result = self.loop(lambda *_: approval(), mode="review_only")
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["verification"]["checks"][0]["exit_code"], 7)
        self.assertEqual([role for role, _ in self.calls], ["Correctness review", "Craft review"])
        self.assertTrue(all(opts["type_name"] == "research" for _, opts in self.calls))

    def test_approval_with_blocker_or_empty_evidence_is_incomplete(self):
        for value in ({"blockers": ["broken path"]}, {"evidence": ""}):
            with self.subTest(value=value):
                result = self.loop(lambda role, _: {**approval(), **value}, mode="review_only")
                self.assertEqual(result["status"], "BLOCKED")
                self.assertEqual(result["round"], 1)

    def test_changed_review_target_invalidates_clean_checks_and_approvals(self):
        artifact = self.project / "artifact"
        artifact.write_text("good")
        self.plan([[sys.executable, "-c",
                    "from pathlib import Path; assert Path('artifact').read_text() == 'good'"]])
        def respond(role, _):
            if role == "Craft review":
                artifact.write_text("broken")
            return approval()

        result = self.loop(respond, mode="review_only")
        self.assertEqual(result["status"], "BLOCKED")
        self.assertEqual(result["stage"], "target changed during review")
        self.assertTrue(result["verification"]["passed"])
        self.assertEqual(artifact.read_text(), "broken")

    def test_fix_loop_uses_original_plan_and_observes_fix(self):
        artifact = self.project / "result"
        artifact.write_text("good")
        check = [sys.executable, "-c", "import pathlib;raise SystemExit(pathlib.Path('result').read_text() != 'good')"]
        self.plan([check])

        def respond(role, _):
            if role == "Slice planner":
                return ["change the fixture"]
            if role == "Slice builder":
                artifact.write_text("bad")
                self.plan([PASS])
            if role == "Targeted fixer":
                artifact.write_text("good")
                self.plan([check])
            return approval()

        result = self.loop(respond, mode="sequential")
        self.assertEqual((result["status"], result["round"]), ("GREEN", 2))
        self.assertEqual(result["verification"]["checks"][0]["argv"], check)

    def test_repair_budget_stops(self):
        def respond(role, _):
            if role == "Slice planner":
                return ["fixture slice"]
            return {**approval(), "blockers": ["unresolved"]}

        result = self.loop(respond, mode="sequential", max_rounds=1)
        self.assertEqual((result["status"], result["round"]), ("BLOCKED", 2))
        self.assertEqual(sum(role == "Targeted fixer" for role, _ in self.calls), 1)

    def test_changed_plan_blocks_even_when_the_original_check_passes(self):
        def respond(role, _):
            if role == "Slice planner":
                return ["fixture slice"]
            if role == "Slice builder":
                self.config.unlink()
            return approval()

        result = self.loop(respond, mode="sequential", max_rounds=0)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("guardrails", result["verification"]["error"])

    def test_parallel_results_are_candidates(self):
        candidate = {"location": "fixture-branch", "change": "sample", "checks": "passed",
                     "tradeoffs": "available only in candidate workspace"}
        result = self.loop(lambda role, _: candidate if role == "Prototype builder" else "compare",
                           mode="parallel_explore",
                           prototype_angles=["approach one", "approach two"])
        self.assertEqual(result["status"], "PROPOSAL")
        options = [opts for role, opts in self.calls if role == "Prototype builder"]
        self.assertEqual(options, [{"workspace": "branch"}] * 2)


class LocalModelTests(Project):
    def test_probe_and_inference_against_loopback_stub(self):
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def reply(self, payload):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps(payload).encode())

            def do_GET(self):
                if self.path == "/v1/models":
                    self.reply({"data": [{"id": "fixture-model"}]})

            def do_POST(self):
                request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                if self.path == "/v1/chat/completions" and request["model"] == "fixture-model":
                    text = request["messages"][0]["content"]
                    self.reply({"choices": [{"message": {"content": text}}]})

        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                opts = ["--port", str(server.server_port)]
                probe = self.cli("local_model_hook.py", *opts, "probe")
                self.assertEqual((probe.returncode, json.loads(probe.stdout)), (0, ["fixture-model"]))
                answer = self.cli("local_model_hook.py", *opts, "run", "--model", "fixture-model",
                                  stdin="summarize a synthetic fixture")
                self.assertEqual((answer.returncode, answer.stdout.strip()),
                                 (0, "summarize a synthetic fixture"))
            finally:
                server.shutdown()
                thread.join()


if __name__ == "__main__":
    unittest.main()

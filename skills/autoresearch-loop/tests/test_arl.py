"""Exercise the CLI in a disposable Git worktree."""
import json
import subprocess
import tempfile
import unittest
from pathlib import Path


CLI = Path(__file__).resolve().parents[1] / "scripts" / "arl.mjs"


class TrialTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.file = self.root / "subject.txt"
        self.file.write_text("baseline")
        self.call("git", "init", "-q")
        self.call("git", "add", self.file.name)
        self.call("git", "commit", "-qm", "fixture baseline")
        self.arl("init", "--name", "latency", "--metric", "ms", "--file", self.file.name)
        self.measure = self.root / ".auto" / "measure.sh"
        self.measure.write_text("echo 'METRIC ms=4'\n")

    def call(self, *args, success=True):
        result = subprocess.run(args, cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, (args, result.stdout, result.stderr))
        return result.stdout

    def arl(self, *args, success=True):
        return self.call("node", CLI, *args, success=success)

    def test_scoped_keep_discard_and_replay(self):
        unrelated = self.root / "unrelated.txt"
        unrelated.write_text("outside trial")
        self.call("git", "add", unrelated.name)
        scratch = self.root / "notes.txt"
        scratch.write_text("personal notes")
        self.arl("run")
        self.arl("log", "--status", "keep")
        self.file.write_text("improved")
        self.arl("run")
        self.arl("log", "--status", "keep")
        self.assertEqual(self.call("git", "diff-tree", "--no-commit-id", "--name-only", "-r", "HEAD").strip(), self.file.name)
        self.file.write_text("worse")
        self.arl("run")
        self.arl("log", "--status", "discard")
        self.arl("log", "--status", "discard", success=False)
        self.assertEqual(self.file.read_text(), "improved")
        self.assertEqual(scratch.read_text(), "personal notes")
        self.assertEqual(self.call("git", "diff", "--cached", "--name-only").strip(), unrelated.name)

    def test_failures_invalidate_previous_success(self):
        self.arl("run")
        self.measure.write_text("echo 'METRIC other=7'\n")
        self.arl("run", success=False)
        self.arl("log", "--status", "keep", "--force", success=False)
        self.arl("log", "--status", "crash")
        self.measure.write_text("echo 'METRIC ms=4'\n")
        (self.root / ".auto" / "checks.sh").write_text("exit 3\n")
        self.arl("run", success=False)
        self.arl("log", "--status", "keep", "--force", success=False)
        self.arl("log", "--status", "checks_failed")
        rows = [json.loads(s) for s in (self.root / ".auto/log.jsonl").read_text().splitlines()]
        self.assertEqual([r["status"] for r in rows], ["crash", "checks_failed"])

    def test_changes_after_measurement_block_revert_and_keep(self):
        self.file.write_text("tested change")
        self.arl("run")
        self.file.write_text("concurrent edit")
        self.arl("log", "--status", "discard", success=False)
        self.arl("log", "--status", "keep", success=False)
        self.assertEqual(self.file.read_text(), "concurrent edit")

    def test_reports_separate_metrics_and_baselines_across_segments(self):
        self.arl("run")
        self.arl("log", "--status", "keep", "--desc", "first baseline")
        self.file.write_text("reduced latency")
        self.measure.write_text("echo 'METRIC ms=2'\n")
        self.arl("run")
        self.arl("log", "--status", "keep", "--desc", "speedup")
        self.arl("init", "--name", "throughput", "--metric", "rate", "--unit", "ops/s",
                 "--direction", "higher", "--file", self.file.name)
        self.measure.write_text("echo 'METRIC rate=20'\n")
        self.arl("run")
        self.arl("log", "--status", "keep", "--desc", "second baseline")
        self.arl("finalize")
        first = (self.root / ".auto/results/segment-0.md").read_text()
        current = (self.root / ".auto/RESULTS.md").read_text()
        self.assertIn("speedup", first)
        self.assertNotIn("ops/s", first)
        self.assertNotIn("speedup", current)
        self.assertNotIn("second baseline", current)
        self.assertIn("20ops/s", current)
        self.assertEqual(current, (self.root / ".auto/results/segment-1.md").read_text())


if __name__ == "__main__":
    unittest.main()

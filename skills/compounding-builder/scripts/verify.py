#!/usr/bin/env python3
"""Run trusted project checks and emit a machine-readable verification receipt."""

import argparse
import json
import os
from pathlib import Path
import signal
import subprocess
import sys


def load_plan(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("expected a JSON object")
    commands = data.get("verify_commands")
    if not isinstance(commands, list) or not commands:
        raise ValueError("verify_commands requires at least one command")
    for argv in commands:
        if not isinstance(argv, list) or not argv or not all(isinstance(arg, str) for arg in argv):
            raise ValueError("each command must be an array of strings")
        if not argv[0].strip() or any("\0" in arg for arg in argv):
            raise ValueError("invalid executable name or argument")
    invariants = data.get("hard_invariants", [])
    if not isinstance(invariants, list) or not all(isinstance(rule, str) for rule in invariants):
        raise ValueError("hard_invariants must be an array of strings")
    if not isinstance(data.get("taste_focus", ""), str):
        raise ValueError("taste_focus must be a string")
    return data


def verify(commands, timeout):
    if type(timeout) is not int or timeout < 1:
        raise ValueError("timeout must be a positive integer")
    if not commands:
        raise ValueError("no verification commands")
    results = []
    for argv in commands:
        result = {"argv": argv, "exit_code": None}
        results.append(result)
        try:
            proc = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=sys.stderr,
                                    stderr=sys.stderr, start_new_session=True)
        except OSError as exc:
            result["error"] = str(exc)
            break
        try:
            result["exit_code"] = proc.wait(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()
            if isinstance(exc, KeyboardInterrupt):
                raise
            result["error"] = "timed out after {} seconds".format(timeout)
            break
        if result["exit_code"] != 0:
            break
    return {
        "passed": len(results) == len(commands) and all(r["exit_code"] == 0 for r in results),
        "checks": results,
        "unrun": len(commands) - len(results),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default=".compounding/guardrails.json")
    parser.add_argument("--timeout", type=int, default=120, help="per-command seconds")
    args = parser.parse_args()
    try:
        plan = load_plan(args.config)
        result = verify(plan["verify_commands"], args.timeout)
    except (ValueError, OSError) as exc:
        print(json.dumps({"passed": False, "error": str(exc)}))
        return 2
    print(json.dumps(result))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())

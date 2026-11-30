# Antigravity Dynamic Workflows

Use the host's built-in `run-workflow` skill and `run_workflow` tool. The scripts below use the documented top-level `await`, `agent`, `parallel`, `args`, and `WORKSPACES` globals. Ordinary Python cannot launch these two entrypoints. The portable verifier and local model helper are normal Python CLIs. [Google Dynamic Workflows](https://antigravity.google/docs/dynamic-workflows)

Set the primary workspace and `Cwd` to the target project. Set `Args.skill_dir` to the absolute path of this installed skill and `ScriptPath` to the absolute path of the selected workflow. The target project's executable checks run as code in the approved workflow process. Inspect the printed script, command plan, and the target project's checks before authorizing an unattended run. Use the host's normal permissions, model configuration, and time budget.

Use the Git worktree root for build and review. Reserve it for the run and put generated test output in ignored locations. The workflow fingerprints the revision, branch, index, tracked modifications, and visible untracked files around verification and review. A changed target invalidates the earlier results and stops automatic repairs. Keep ignored inputs fixed during the run. An overall deadline applies to the host workflow as well as its checks. Set a host cancellation deadline or monitor and stop the workflow at the agreed time; if neither is available, run it supervised. The command timeout covers each foreground check.

| ScriptPath relative to the skill | Required Args | Optional Args |
| --- | --- | --- |
| `workflows/kickoff_audit.py` | `skill_dir`, `idea` | `constraints` |
| `workflows/autonomous_loop.py` | `skill_dir`, `goal`, `mode` | `max_rounds` (0–3 repairs, default 2), `timeout` (seconds per check, default 120), `prototype_angles` (2–4 strings for exploration) |

For example, for a review, pass `mode` as `review_only` and a goal such as “Review the staged import change and the new fixture relative to main.” For a build, use `sequential` and name a bounded implementation slice. The loop loads `.compounding/guardrails.json` before starting workers. Use the [guardrails guide](guardrails-harness.md) to prepare that file. A pre-existing charter at `.compounding/charter.md` is optional.

Kickoff runs three read-only reviewers and returns their synthesized charter for the owner. Sequential mode runs the baseline, plans one to four slices, builds each, executes the original checks, and collects independent correctness and craft verdicts. Changing the reviewed guardrails during a build blocks the candidate. A blocking result permits at most `max_rounds` fixes before returning `BLOCKED`. Review-only executes one set of trusted checks and two read-only reviews, with zero edits by workers. Tests themselves can write files. Use a disposable checkout when needed.

`parallel_explore` runs isolated branch workers with one angle each. It returns their reported locations and tradeoffs plus a proposed adoption plan. A missing candidate location or an unverified prototype must appear in the comparison. The output is `PROPOSAL`. Verify the selected implementation in the actual adoption workspace before claiming delivery.

Read the final JSON line in the workflow output for the status and actual verification receipt. The host also captures the checks' stdout and stderr, so select commands whose output is safe to expose to that host. A failed workflow or missing tool result is incomplete. Runtime exceptions and unavailable review workers cannot produce a successful receipt. Local-model triage is an optional separate step.

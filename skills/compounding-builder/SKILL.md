---
name: compounding-builder
description: Plan a software project around what improves with use, set up deterministic checks, and run bounded build and independent review cycles. Use for project kickoff, competing prototypes, or an explicit build or review loop.
compatibility: The agent needs workspace access. The verification helper requires POSIX and Python 3.8+. The bundled multi-agent workflows require Google Antigravity Dynamic Workflows. Other hosts can follow the same procedure with their own tools.
---

# Compounding Builder

Start with the phase the user requested. A kickoff produces a charter. A build produces a verified slice. A review produces findings. These are distinct requests.

| Request | First action | Output |
| --- | --- | --- |
| “What would make this project worth building?” | Examine who benefits, what can be copied in an afternoon, and what improves with each use. | A one-page charter and a first vertical slice. |
| “Set up an unattended build loop” | Find and read the repository's existing checks, then run a baseline in the target workspace. | A reviewed command list, invariants, and a time and repair budget. |
| “Implement this slice” | Define one observable acceptance condition and the allowed files. | An implementation, independent reviews, and a verification receipt. |
| “Compare these approaches” | Give each approach an isolated workspace and the same acceptance condition. | Candidate changes, their evidence, and an adoption proposal. |
| “Audit this change” | Identify the review target, including branch, staged, unstaged, and new files as applicable. | A read-only correctness and craft review with concrete findings. |

## Kickoff

Inspect existing code and project decisions when available. Examine three questions independently. What can a competitor copy quickly, and which asset or feedback loop becomes more useful over time? What additional outcome would matter to the user, and how could a small prototype distinguish two approaches? Which checks would catch a convincing-looking but broken implementation?

Use the [project charter](templates/project-charter.md) to record the evidence, constraints, first slice, and conditions for continuing or stopping. Mark proposed pivots and unknowns. Save the charter to the project's chosen location when requested.

## Build and review

1. Read the [guardrails guide](references/guardrails-harness.md). Take the verification commands from the target project's scripts or CI. Review their side effects. For an unattended run, establish the baseline, command timeout, total time budget, and repair limit before editing.
2. Use one to four ordered slices for a build. For competing prototypes, give each builder its own isolated checkout and retain a locatable change for each candidate. If isolation is unavailable, compare designs on paper or build candidates sequentially in separate worktrees. Recheck the chosen change in its adoption workspace.
3. Execute the same checks on the resulting change. Give an independent reviewer the goal, workspace, diff base, invariants, and paths to new or generated files. Ask for a concrete file, failing condition, and impact for each correctness or defensive security finding. Give the craft reviewer the real entry point and the [review rubric](references/taste-rubric.md).
4. For a build, fix blockers within the established budget (default two repairs). Re-run the checks and both reviews after every change. For review-only, run a single read-only review pass. Use trusted, nonmutating checks in a disposable checkout when checks write into the project.
5. Report the actual check exit codes and review results for the same revision or working tree. A failed, missing, timed-out, or skipped required check blocks completion. So does an unresolved blocker or a missing required independent review. Label optional polish separately. Keep local verification, CI, and release state distinct.

On Antigravity, use the [two bundled dynamic workflows](references/antigravity.md) for automated kickoff, isolated prototype fan-out, or the bounded build/verify/review loop. On another host, coordinate these phases using its available shell and review tools. If independent review is unavailable, deliver the checks and identify the remaining review. Use the user's configured model preferences. Lighter models can summarize a short diff or sanitize diagnostics, while architecture and independent review may require deeper reasoning.

## Closeout

Identify any verified decision, failure cause, or command behavior that will save future work. Use the [closeout guide](references/memory-and-ship.md) for memory candidates and a shareable draft when requested. An optional [local model helper](references/local-model.md) can summarize selected text for the agent. A model summary never determines the verification result.

# Runtime contract — `.auto/` layout + the `arl` CLI

Ported from pi-autoresearch (MIT). Claude Code has no Pi-style extension/tool system, so pi's `run_experiment`/`log_experiment` tools are reimplemented as a dependency-free Node CLI (`scripts/arl.mjs`) the agent calls via Bash. The file conventions and the METRIC/MAD mechanics match upstream exactly.

## `.auto/` session layout (at the working-dir root)

| File | Purpose | Written by |
|------|---------|-----------|
| `.auto/prompt.md` | Objective, metrics, files in scope, off-limits, constraints, "what's been tried". A fresh agent reads this to resume. (= our CHARTER) | agent (Phase 0) |
| `.auto/measure.sh` | Trial harness. `set -euo pipefail`; emits `METRIC name=value` stdout lines. | agent / domain adapter |
| `.auto/checks.sh` | Optional guardrail backpressure (tests/lint/types). Runs after a passing benchmark; failure blocks a keep. | agent (only if constraints require) |
| `.auto/log.jsonl` | Append-only result log; survives context resets. | `arl` |
| `.auto/state.json` | Session config (name, metric, unit, direction, segment). | `arl init` |
| `.auto/ideas.md` | Hypothesis backlog. | agent |

## The METRIC contract (exact)

`measure.sh` writes lines matching `^METRIC\s+([\w.µ]+)=(\S+)$`. The primary metric name must match `arl init --metric`. Secondary metrics are tracked as tradeoff monitors. For fast noisy benchmarks (<5s), run the workload several times inside `measure.sh` and emit the **median** — this makes the confidence score reliable from the start.

## MAD confidence (exact)

After ≥3 runs in the current segment, `arl log` reports `confidence = |best_kept − baseline| / MAD`, where MAD is the Median Absolute Deviation of the segment's metric values (a robust noise floor). `≥2.0×` green (likely real), `1.0–2.0×` yellow, `<1.0×` red (within noise — re-run before trusting). Advisory only; never auto-discards. Returns n/a with <3 points or zero measurable noise.

## `arl` commands

```bash
arl init  --name "<session>" --metric <name> --file path/to/file [--file another/file] [--unit ms] [--direction lower|higher]
arl run   [--timeout 600] [--checks-timeout 300]   # runs measure.sh, parses METRIC, then checks.sh
arl log   --status keep|discard|crash|checks_failed [--metric <X>] --desc "..." \
          [--asi key=value ...] [--cost-unit tokens --cost 14200]
arl status
arl finalize  # .auto/RESULTS.md for this segment; .auto/results/segment-N.md for each segment
```

- Start at the root of an isolated Git worktree and declare each clean, tracked, regular file the trial may edit. Reserve those paths for the experiment. For sessions created before file selection was supported, restore or save pending work and start a new segment with `arl init --file ...`. Earlier log entries remain readable.
- `arl run` records the trial ID, starting revision, file diff fingerprint, primary metric and checks result. Benchmark errors, missing primary metrics and failed checks return nonzero. `arl log` consumes the matching trial once. An optional `--metric` must match the measured value.
- `keep` commits changes to the declared files after a passing trial. The clean baseline records the existing revision. A failed commit stops the operation.
- `discard`, `crash` and `checks_failed` restore only the declared files if they still match the measured trial. Staged changes to those files block the operation. Unrelated staged and untracked files stay outside the experiment. Use a single writer for each session.
- `--asi` (agent self-insight) records *what was learned*, not what was done — the only thing that survives a discard's revert. Annotate failures heavily.
- `--cost` extends pi's schema with our cost-per-trial tracking (improvement-per-cost).

## measure.sh template

```bash
#!/bin/bash
set -euo pipefail
# Fast pre-check (syntax/types) — fail in <1s before the expensive workload.
# Run the workload; for fast noisy benchmarks, repeat N times and emit the median.
result=$(run_the_workload)
echo "METRIC primary_name=$result"
# echo "METRIC secondary_name=$other"   # tradeoff monitors
```

## checks.sh template (only when correctness must hold)

```bash
#!/bin/bash
set -euo pipefail
# Suppress success noise; surface only errors (last 80 lines are fed back).
run_tests   2>&1 | tail -50
run_typecheck 2>&1 | tail -50
```

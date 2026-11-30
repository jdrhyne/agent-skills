---
name: gemini
description: Use Gemini CLI when the user asks for Gemini code review, plan review, or large-context analysis. Preserve the user's model choice and scope, and select supported execution controls from the installed CLI.
---

# Gemini CLI

## Discover the active CLI

Before assembling a command for an unfamiliar installation, inspect local capabilities:

```bash
command -v gemini
gemini --version
gemini --help
```

Use the installed help for prompt input, output formats, model selection, sandbox controls, tool policies, and session/resume options. Do not assume a pinned model list, price, context limit, or absence of resume support.

Inherit configured model preferences unless the user explicitly selected a model, including an earlier choice for this task. Preserve that selection; do not silently substitute another model or require a model-selection interview when no choice is needed.

## Match execution to the task

A code or plan review is read-only unless the user also requested edits. Running in the background does not authorize broader tool access.

| Control, when offered by the installed CLI | Meaning for a review |
| --- | --- |
| `default` approval mode | Can require interaction; arrange an interactive channel or handle a blocked prompt within the run deadline. |
| `auto_edit` approval mode | Grants edit permissions; it is not a read-only review mode. |
| `yolo` / all-tool approval | Approves all tools; do not add it merely because execution is noninteractive. |
| Sandbox | Inspect what the configured sandbox actually permits; the flag alone does not establish a read-only filesystem. |
| Tools allowed without confirmation | An auto-approval list is not necessarily a complete tool denylist or filesystem boundary. |

For read-only work, use a verified read-only environment or supported tool policy that prevents mutations. Supplying a plan/code snapshot with mutation tools disabled can avoid unnecessary repository access. A prompt saying "do not edit" does not replace enforcement of the requested boundary.

For requested edits, permit only the named workspace and necessary operations through available scoped controls. Avoid adding unrelated directories, extensions, or tool access. A timeout limits duration, not permissions.

Reuse existing authorization. If the installed CLI cannot complete the task within its authorized boundary, report the specific limitation or use an already-authorized method that preserves the user's provider and scope. Do not work around an approval prompt by enabling all-tool approval. Ask only for a missing decision or an operation outside the authorization already given.

## Prepare useful review context

Provide the target and concrete review objective:

- Code review: relevant diff, affected call paths, expected behavior, and existing tests.
- Plan review: proposed design, constraints, dependencies, and unresolved decisions.
- Large-context analysis: named directories or supplied documents and the questions to answer.

Ask for actionable findings tied to evidence and distinguish confirmed defects from uncertainties. Review suggestions remain advisory; verify them against the source before applying any separately authorized fix.

Choose the supported one-shot or interactive invocation from local help. Pass multiline content through supported stdin/file input or a correctly quoted argument. Include a model flag only to honor an explicit choice. Capture stdout, stderr, and exit status; do not discard diagnostics.

## Bound and monitor the run

Before a long run, set a deadline and retry cap appropriate to its size; five minutes and one diagnosed retry is a starting point for a small review, not a mandatory delay. Keep the process/session handle returned by the runner.

A quiet or sleeping process, zero CPU, or no open network connection alone does not prove a hang. Check the latest output, whether it awaits input, elapsed time, and the runner's status.

On cancellation or timeout:

1. Stop only the process started for this task, using its recorded handle or verified PID.
2. Request graceful termination, wait a short bounded grace period, and verify exit.
3. If it remains alive, terminate that same owned process or its verified owned process group. Do not kill processes by matching a provider or model name.

Do not use broad `pkill -f` cleanup. A separate Gemini session may belong to the user or another task.

## Complete or continue

Report the chosen target, command outcome, assessed findings, and any timeout or partial result. A zero exit status is not proof of an empty review.

Resume only the intended session using capabilities discovered from local help, or start a new session with the relevant context when appropriate. Continue already-authorized follow-up work without a mandatory question after every command. Report an unresolved credential, capability, or permission blocker rather than changing settings or widening scope.

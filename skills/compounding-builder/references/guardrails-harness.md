# Guardrails and verification

Run from the target project. Set `SKILL_DIR` to the absolute directory containing the installed `SKILL.md`. Use an existing project verification plan or create `.compounding/guardrails.json` when setup is requested. Example for a project that defines these scripts:

```json
{
  "verify_commands": [
    ["npm", "run", "typecheck"],
    ["npm", "test"]
  ],
  "hard_invariants": ["A missing input returns an actionable error."],
  "taste_focus": "CLI error messages and exit status"
}
```

Record at least one real check. Each command is a nonempty array of executable and arguments, executed directly. When moving from an older guardrails file, convert shell strings to argument arrays. Put any required shell logic in a reviewed project test script. Keep credentials out of command arguments. The two descriptive fields are optional and go to the reviewers.

```sh
python3 "$SKILL_DIR/scripts/verify.py" --timeout 120
```

The helper runs foreground checks in the current directory. The timeout is per command in seconds. Output from the checks goes to stderr. Stdout contains a JSON receipt. Exit 0 means every configured command ran and exited 0. Exit 1 identifies a failed or unavailable check and the number left unrun. Exit 2 identifies unusable instructions. A timeout terminates the command's process group. Keep the same reviewed commands across a baseline and candidate. Inspect changed test implementations for weakened assertions.

Treat project code and verification commands as executable code. Review them and their effects before running them in an environment approved for the task. Do not run an unknown project's commands solely because its guardrails file lists them. Check the actual feature entry point separately if a green suite does not exercise the requested behavior.

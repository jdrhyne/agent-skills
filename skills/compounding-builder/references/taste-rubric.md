# Craft review

Exercise the changed surface. Record the observed behavior, the user's expected outcome, and a reproducible example for each finding.

| Surface | What to exercise |
| --- | --- |
| User interface | Complete the primary action. Check hierarchy, focus, empty, loading, error, and persisted states. Try the layout at the relevant sizes. |
| CLI or library | Use the documented entry point with a valid and an invalid input. Check stdout versus stderr, return values or exit codes, examples, and error recovery. |
| Internal code | Follow one real caller. Check whether the abstraction earns its cost, exceptions preserve context, and tests would fail on a real regression. |

Use `approve` when acceptance criteria hold, `polish` for specific nonblocking improvements, and `block` for an observed broken promise. A reviewer can record an unexercised surface as a coverage gap. Missing evidence for a required criterion blocks the run. Give optional style preferences as suggestions.

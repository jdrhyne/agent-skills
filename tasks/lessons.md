# Maintenance observations

## 2026-11-29 · Public skill catalog

- **Discovery metadata.** The previous validator accepted a package whose required fields appeared only in a Markdown body example. Matching lines across the whole file hid the missing YAML fields. Keep a failing body-only fixture with the metadata parser.
- **Builder verification.** A review fixture changed a file after a passing check. The initial public port still reported success because it combined results from different workspace states. The regression in `skills/compounding-builder/tests/test_builder.py` checks that a change during review invalidates the receipt.
- **Installer and batch operations.** Independent fixtures showed that a text comparison missed a changed executable bit and that a queued downloader kept issuing requests after a denial. Exercise filesystem semantics and the next observable side effect in addition to the command's return status. See the regression suites in `clawdbot/skill-sync/tests/` and `clawdbot/gallery-scraper/tests/`.

# Maintenance observations

## 2026-11-29 · README arcade cover

- The restored cover still advertised Remotion after the package was retired. A byte-for-byte comparison preserved the old label. Check the marquee against the current skill names as well as checking its placement and column widths.
- The catalog rewrite moved the original cover into a collapsed footer, and the reader experienced it as removed. When restructuring this README, preserve the cover’s visible placement beneath the title. Compare the fenced artwork with the original revision and check that reading it requires no click.

## 2026-11-29 · Public skill catalog

- **Discovery metadata.** The previous validator accepted a package whose required fields appeared only in a Markdown body example. Matching lines across the whole file hid the missing YAML fields. Keep a failing body-only fixture with the metadata parser.
- **Builder verification.** A review fixture changed a file after a passing check. The initial public port still reported success because it combined results from different workspace states. The regression in `skills/compounding-builder/tests/test_builder.py` checks that a change during review invalidates the receipt.
- **Installer and batch operations.** Independent fixtures showed that a text comparison missed a changed executable bit and that a queued downloader kept issuing requests after a denial. Exercise filesystem semantics and the next observable side effect in addition to the command's return status. See the [archived installer regression](https://github.com/jdrhyne/agent-skills/tree/467654507b92375d685f0912825a0b306727c261/clawdbot/skill-sync/tests) and the [gallery tests](../clawdbot/gallery-scraper/tests/).

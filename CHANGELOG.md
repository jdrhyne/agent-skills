# Changelog

## [Unreleased]

### Added

- Add `compounding-builder` with a portable verification helper, Antigravity kickoff and build workflows, and offline regression tests.
- feat(release): add a schema-versioned ten-skill ClawHub manifest with exact source provenance and bounded catalog metadata.
- feat(release): add manual validation, dry-run preview, and independently gated production publication jobs.
- test(release): add fail-closed structural, token-level, authentication-config, and adversarial release regression coverage.

### Changed

- Refresh host installation guidance and document the runtime requirements of every catalog package.
- Validate and render the catalog from parsed YAML frontmatter, including a pull-request check.
- Repair experiment isolation, credential guidance, report generation, release checking, skill installation and worker approval handling. The [catalog review](docs/skill-review-2026-11-29.md) records the scope and verification limits.
- fix(skills): harden Google Ads, Jira, Context Recovery, Nudocs, Nutrient OpenClaw, Todo Tracker, GSC, GA4, Munger Observer, and Gong for their planned versions.
- chore(packaging): exclude tests, Python caches, compiled Python, and stale local ClawHub metadata from all ten release packages.
- docs(release): record public baselines, external reviewer requirements, SHA-bound confirmation, and the approval-only sysadmin-toolbox deprecation boundary.

### Security

- security(release): keep registry credentials out of arguments and output, require an owner-only temporary config, and remove it after gated publication.
- security(release): reject unreviewed jobs, steps, command aliases, computed executables, stale slugs, migrations, and destructive registry commands.

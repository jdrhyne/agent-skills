# ClawHub skill refresh wave plan

This plan implements the 2026-08-29 review of Jonathan Rhyne's public ClawHub skills sourced from this repository. It reuses the shared `planner-orchestrator`, `contract-architect`, `implementation-worker`, and `critic-reviewer` roles without repo-specific variants.

Registry publication, visibility changes, deletion, merging, and transfer are outside implementation scope until Jonathan approves the final release gate.

## Waves

| Wave | Tasks | Gate |
| --- | --- | --- |
| AS-W0 | AS-T1 | Sources and public versions are mapped; no unresolved ownership ambiguity. |
| AS-W1 | AS-T2, AS-T3, AS-T4 | P0 credential, excessive-agency, and deprecation findings pass critic review. |
| AS-W2 | AS-T5, AS-T6, AS-T7 | Portability, privacy, destructive-action, and ambiguity tests pass. |
| AS-W3 | AS-T8, AS-T9, AS-T10 | Provider contracts and progressive-disclosure checks pass. |
| AS-W4 | AS-T11 | Release manifest and provenance workflow are dry-run safe. |
| AS-W5 | AS-T12 | Full validation is green and every registry mutation remains approval-gated. |

## Execution ledger

| Task | Status | Owner | Evidence / blocker |
| --- | --- | --- | --- |
| AS-T1 | completed | planner-orchestrator | Canonical source is `jdrhyne/agent-skills` at `a4d31ad`; public versions and verification decisions are recorded in `docs/clawhub-release/public-baseline.json`. |
| AS-T2 | completed | implementation-worker | Read-only routing, credential safety, bounded mutation previews, provider-aware analysis, and 9 offline tests are implemented. |
| AS-T3 | completed | implementation-worker | Capability discovery, bounded batch approval, untrusted-content handling, package cleanup, and 9 offline tests are implemented. |
| AS-T4 | completed | contract-architect | Source removal is preserved and the approval-gated hide/deprecation record is in `docs/clawhub-release/sysadmin-toolbox.md`. |
| AS-T5 | completed | implementation-worker | Stable IDs, structured-field-only monotonic ID recovery, exact literal matching, atomic mode-600 writes, locking, backups, confirmations, and 11 shell cases pass. |
| AS-T6 | completed | implementation-worker | Gong credential isolation, exact company-local midnight provenance, official nested response schemas, strict pagination, bounds, signal-safe cleanup, and 29 tests pass; Nudocs exact-identity data/action gates and 8 contract tests pass. |
| AS-T7 | completed | implementation-worker | Current-thread-first recovery, approval-gated external sources, untrusted-content handling, conflict evidence, consent-gated persistence, and 9 routing tests pass. |
| AS-T8 | completed | implementation-worker | Protected loopback OAuth, current GSC/GA4 contracts, strict state-specific freshness and finite metrics, exact compatibility/metadata schemas, bounded pagination/retries, quotas/CSV output, and 9 GSC plus 10 GA4 tests pass. |
| AS-T9 | completed | implementation-worker | Canonical OpenClaw metadata, plugin 0.1.1 and ten-tool routing, protected secret guidance, per-call DWS estimate/confirmation gates, and 11 contract tests pass without a live tool call. |
| AS-T10 | completed | implementation-worker | Current/manual evidence defaults, opt-in bounded history, untrusted-input handling, evidence/counterevidence/uncertainty, non-diagnostic language, native scheduling consent, and 10 tests pass. |
| AS-T11 | completed | contract-architect | Release metadata, exact catalog and baseline binding, duplicate-key rejection, ordered ignore profiles, and pinned ClawHub 0.23.3 packager-negation regression checks pass 46 adversarial tests. |
| AS-T12 | completed | critic-reviewer | Independent final critic found no remaining P0/P1 issues: 46 release tests, 104 package Python tests, 11 Todo cases, exact manifest/baseline/ignore attacks, pinned ClawHub 0.23.3 packaging, repository validation, generated README, compilation, shell, data parsing, and diff gates pass. Merge, authentication, metered DWS requests, and registry mutations remain unexecuted. |

## Validation policy

- Use the repository's real `./scripts/validate-skills.sh` entrypoint.
- Add deterministic, offline fixtures for helpers and routing/safety behavior.
- Treat scanner timeouts or missing external credentials as not-run, never as passes.
- Do not invoke live provider writes or credit-consuming Nutrient operations.
- Do not publish, hide, delete, merge, or transfer a ClawHub listing during implementation.

## November 29 catalog review

The [catalog review](../skill-review-2026-11-29.md) records the package-level findings. This work targets the GitHub collection. The August ten-package ClawHub publication manifest has a separate release process.

| Task | Depends on | Role and write scope | Validation and state |
| --- | --- | --- | --- |
| R1 | — | Planner, inventory and existing work | 34 packages at public revision `439cd3a`. Open PRs 29 and 30 add separate packages. Complete. |
| R2 | R1 | Implementation, new builder folder | Clean installation and offline workflow fixtures. Independent review reproduced target drift and verified the regression fix. Complete. |
| R3 | R1 | Implementation, existing skills and prompts | Read every entrypoint, check bundled tools by risk, and exercise scoped fixes with offline fixtures. Complete. |
| R4 | R1 | Maintainer, catalog tooling and docs | Baseline false-pass fixture, corrected metadata validation, generated README and current host documentation. Complete. |
| R5 | R2, R3, R4 | Reviewer, integrated candidate | Local verification receipts in the review. Public push and draft PR require owner approval. |

## Follow-up catalog pruning

| Task | Depends on | Write scope and owner | Acceptance |
| --- | --- | --- | --- |
| P1 | R5 | Maintainer, removed folders and README | Remove the 15 selected packages, preserve the eight featured entries, and map the four upstream replacements. |
| P2 | R5 | Release maintainer, ClawHub contract and tests | Only the nine retained slugs can enter a new batch. Preserve the dated baseline and all publication gates. |
| P3 | R5 | Catalog maintainer, compatibility and contributor docs | Each of the 20 retained skills has an install path. Current instructions use retained tools. |
| P4 | P1–P3 | Reviewer, integrated worktree | Compare the filesystem and generated catalog, verify migration links, and run the catalog and release checks offline. |

P1–P4 passed locally. Comparing package paths with `4676545` found the 15 requested removals and exactly 20 retained entries in both catalogs. All four upstream destinations contain a skill entrypoint. The catalog validator, 168 Python tests (including 47 release tests), the Todo Tracker shell suite, and the report generator’s template and conversion tests passed. The earlier 35-package review remains a dated record.

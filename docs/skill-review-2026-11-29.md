# Skill catalog review · November 29, 2026

This is the assessment of the [35-package candidate](https://github.com/jdrhyne/agent-skills/tree/467654507b92375d685f0912825a0b306727c261) before pruning. The current [catalog and migration table](../README.md#removed-skills-and-replacements) cover the 20 retained packages and the destinations for retired skills.

The baseline is the [public main revision](https://github.com/jdrhyne/agent-skills/tree/439cd3a9da78c4f463a0c0b5ba30a217b24b7c3b). It contains 34 packages across four directories. This review covered every entrypoint and followed the scripts and references needed for the findings below. The proposed addition brings the catalog to 35. Read the [compatibility matrix](../COMPATIBILITY.md) for installation requirements.

## Which workflow to use

| If you want to… | Start with | Expected result |
| --- | --- | --- |
| Decide whether an idea is worth building, then prove one slice | `compounding-builder` | A charter, a bounded implementation, or an independent review, depending on the request |
| Optimize a specific measurable outcome | `autoresearch-loop` | An experiment log tied to real measurements and scoped Git changes |
| Break a project down before implementation | `planner` | A plan with dependencies and acceptance checks |
| Execute the independent tasks in an existing plan | `parallel-task` | Validated results for the selected wave |
| Coordinate multiple workers across Git worktrees | `task-orchestrator` | Isolated changes, worker status, and reviewable evidence |

These packages have distinct outputs. Keeping their names and paths also preserves existing installation references.

## Findings and dispositions

| Packages | Finding and disposition | Evidence or limit |
| --- | --- | --- |
| compounding-builder | Prepare a public edition. The local source assumed one installation path and could return green with zero checks and a reviewer blocker. Keep the kickoff, prototype comparison, build, review and closeout phases. | Clean-copy tests run actual child commands. Workflow orchestration uses a host double. Live Antigravity execution is outstanding. |
| autoresearch-loop | Repair keep/discard. Limit changes to declared tracked files and tie each recorded decision to a fresh measured revision. Older sessions need a newly initialized scope before further trials. | Disposable Git repositories exercise the CLI. |
| task-orchestrator, parallel-task | Remove automatic approval, unrestricted execution and forced cleanup from the orchestration recipe. Require evidence before marking delegated work complete. | Procedure and CLI contract review. No external workers launched. |
| planner, design-audit | Keep both. One produces a task plan and the other evaluates a visible interface against a design rubric. | Entrypoint review. The design rubric reflects an editorial point of view. |
| elegant-reports | Repair conversion failure handling. A failed request previously triggered a second upload, and an error response could be mistaken for a PDF. | Local template rendering and a synthetic DWS client. |
| ga4, gsc, google-ads | Keep the bounded query, freshness, and account-change rules. Google Ads checks the installed API client before choosing a version. | Offline suites for all three. No authenticated Google account exercised. |
| gong | Make the private temporary result file honor the caller’s temporary directory on macOS. | The existing signal-cleanup test failed before the fix and passed afterward. |
| context-recovery, nudocs, nutrient-openclaw | Keep their context, document identity, transfer and credit boundaries. The Nutrient plugin’s reviewed version was still the npm latest tag, 0.1.1, on the review date. | Offline contract tests. Registry metadata does not establish deployed tool behavior. |
| jira, salesforce, zendesk | Resolve the tracker before using a bare issue key. Remove Salesforce examples that expose credentials. Correct Zendesk discovery metadata, credential handling and pagination guidance. | Jira contract tests and source review. No live records accessed. |
| last30days | Make the research window, available sources and saved outputs explicit. Remove instructions that risk overwriting existing credential configuration. | Local fixtures. Social and search provider coverage depends on the configured backend. |
| remotion | Keep the selectively loaded rules. Their local links resolve. | Static review. The examples were not rendered against a specific Remotion version. |
| codex, gemini, command-creator | Replace stale runtime assumptions with the installed CLI’s contract. Remove blanket approval instructions. Align custom command paths with the named target host. | Installed CLI help and host documentation. No paid agent calls. |
| auto-updater, clawdbot-release-check | Scope updates to the named installation. Separate a manual release check from scheduling and delivery. | Local release fixtures and CLI inspection. Real update, scheduling and notification delivery were not exercised. |
| clawddocs | Use the live documentation index and page sources. Legacy placeholder commands should signal when their operation is unavailable. | Direct helper runs. |
| gallery-scraper, skill-sync | Keep authenticated downloads in the browser. Scope local installs to named packages and preserve the prior copy during replacement. | Synthetic download and install tests. No private gallery or public push exercised. |
| knowledge-graph, self-improving-agent, todo-tracker | Keep their distinct storage purposes. Clarify scoped persistence in the knowledge graph. Preserve the existing task IDs and approval rules in the tracker. | Entrypoint review and Todo Tracker shell regressions. |
| frontend-design, humanizer, web-design-guidelines | Improve accessible naming, preserve source facts in writing samples, and use fetched design criteria within the scope of the requested review. | Static review of instructions and worked examples. |
| munger-observer, senior-engineering | Keep both. The former examines a bounded decision and counterevidence. The latter supplies engineering judgment during implementation. | Munger Observer contract tests and static review of Senior Engineering. |

## Catalog maintenance

The earlier validator accepted an invalid package when `name:` and `description:` appeared only in a body example. The catalog and validator now use the same YAML parser for discovery metadata. The validator checks required fields and folder names and rejects duplicate keys. Host-specific metadata is preserved. A pull-request check runs the metadata tests and verifies the generated README.

The former compatibility estimate counted 33 entries and mixed host availability with access to credentials and services. The replacement matrix names the actual prerequisites for every package. Installation instructions were checked against the [Agent Skills specification](https://agentskills.io/specification), [Codex discovery](https://learn.chatgpt.com/docs/build-skills), [Claude Code skills](https://code.claude.com/docs/en/skills), and [OpenClaw configuration](https://docs.openclaw.ai/tools/skills-config).

Five packages still declared `metadata.clawdbot`. Their emoji, platform, dependency and installer fields now use the documented `metadata.openclaw` key. The public directory named `clawdbot/` remains a stable install path. [OpenClaw skill metadata](https://docs.openclaw.ai/tools/skills)

For `elegant-reports`, npm reported two high-severity affected packages and one moderate before the lockfile refresh. Updating within the existing ranges resolved Axios 1.21.1, form-data 4.0.6 and follow-redirects 1.16.3. A clean install, all ten render combinations, and a second audit passed. This is a dated registry check, not a certification of the renderer.

## Verification

- `./scripts/validate-skills.sh` validated 35 packages and reproduced the generated README. The compatibility table links to all 35 package folders.
- Python unittest discovery ran 175 tests across repository tooling and package suites, including 46 release-contract tests with the pinned ClawHub 0.23.3 packager and 14 builder tests. The builder also passed in a freshly copied installation.
- The Todo Tracker and Skill Sync shell suites passed. The report generator passed its configured npm test across ten template/theme combinations.
- The tests used disposable repositories, local HTTP fixtures, mocked provider responses, and read-only documentation lookups. Live Antigravity orchestration, paid inference, metered document processing, production credentials, public delivery and hosted CI were outside this local run.

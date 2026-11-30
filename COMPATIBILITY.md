# Skill compatibility

Use this table to decide which folder to install. Requirements come from the repository entrypoints and their bundled tools. Cross-host behavior depends on the tools and permissions available in the individual session. Installation paths are in the [README](README.md#installation).

| Package | What you need for the documented workflow |
| --- | --- |
| [autoresearch-loop](skills/autoresearch-loop/) | Node.js, Git, a disposable experiment workspace, and a repeatable measurement command. |
| [compounding-builder](skills/compounding-builder/) | A coding agent, a project with executable checks, and Python 3 for the bundled tools. Automated workflow execution has additional host requirements in the skill. |
| [context-recovery](skills/context-recovery/) | Access to the current conversation. Recovering older or missing material depends on the host’s history tools. |
| [design-audit](skills/design-audit/) | An interface the agent can inspect at the requested viewports, or screenshots with the review scope stated. |
| [elegant-reports](skills/elegant-reports/) | Node.js and package dependencies for HTML rendering. Hosted PDF conversion requires a Nutrient API key. |
| [ga4](skills/ga4/), [gsc](skills/gsc/) | Python dependencies from each package and read-only Google OAuth for the Analytics Data API or Search Console API. |
| [gong](skills/gong/) | Bash, curl, jq and authorized Gong API access. Activity reports also use Python and timezone data. |
| [google-ads](skills/google-ads/) | An authenticated Ads browser session or configured Google Ads API access. |
| [jira](skills/jira/) | An authenticated Jira connector or a configured Jira CLI exposing the requested operation. |
| [last30days](skills/last30days/) | Search access for web research. The bundled social research routes have separate provider and credential requirements. |
| [nudocs](skills/nudocs/) | The authenticated Nudocs CLI from `@nutrient-sdk/nudocs-cli`. |
| [nutrient-openclaw](skills/nutrient-openclaw/) | OpenClaw with the documented Nutrient plugin. DWS document processing uses an external service and consumes credits. |
| [parallel-task](skills/parallel-task/) | A task plan and a host with agent delegation for concurrent work. |
| [planner](skills/planner/) | Project context and Markdown for a task plan. |
| [remotion](skills/remotion/) | The bundled guidance can be read anywhere. Applying examples requires a React/Remotion project. |
| [salesforce](skills/salesforce/) | An authenticated Salesforce CLI (`sf`) and access to the target org. |
| [task-orchestrator](skills/task-orchestrator/) | A task plan and the native worker or local CLI backend selected in the skill. |
| [zendesk](skills/zendesk/) | Authorized access to the Zendesk API for the named tenant. |
| [auto-updater](clawdbot/auto-updater/) | OpenClaw or ClawHub for the selected installation. Recurring updates also require a scheduler. |
| [clawddocs](clawdbot/clawddocs/) | Network access to the OpenClaw docs. The package contains shell helpers. |
| [clawdbot-release-check](clawdbot/clawdbot-release-check/) | Bash and Python 3 for release checks against GitHub. Scheduling also needs a running OpenClaw gateway, its CLI, and jq. |
| [gallery-scraper](clawdbot/gallery-scraper/) | Browser access to an authorized gallery and permission to save the requested images locally. |
| [knowledge-graph](clawdbot/knowledge-graph/) | A writable local knowledge directory. Recurring extraction or synthesis uses a configured host scheduler. |
| [self-improving-agent](clawdbot/self-improving-agent/) | Writable project learning files. Optional hooks depend on the host. |
| [skill-sync](clawdbot/skill-sync/) | Git and a local skills directory. Its PR workflow also requires authenticated GitHub access. |
| [todo-tracker](clawdbot/todo-tracker/) | Bash and a writable local store for updates. |
| [codex](codex/codex/), [gemini](codex/gemini/) | The corresponding configured CLI on the machine running the command. |
| [command-creator](codex/command-creator/) | Claude Code for using the resulting command. |
| [frontend-design](prompts/frontend-design/), [humanizer](prompts/humanizer/), [senior-engineering](prompts/senior-engineering/) | Instruction-based workflows applied to the supplied design, prose, or code. |
| [munger-observer](prompts/munger-observer/) | A specific decision and its evidence. Optional prior context or scheduling depends on the host. |
| [web-design-guidelines](prompts/web-design-guidelines/) | UI source and access to the referenced Web Interface Guidelines for a current review. |

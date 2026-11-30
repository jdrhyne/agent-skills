# Skill compatibility

Use this table to decide which folder to install. Requirements come from the repository entrypoints and their bundled tools. Cross-host behavior depends on the tools and permissions available in the individual session. Installation paths are in the [README](README.md#installation).

| Package | What you need for the documented workflow |
| --- | --- |
| [autoresearch-loop](skills/autoresearch-loop/) | Node.js, Git, a disposable experiment workspace, and a repeatable measurement command. |
| [compounding-builder](skills/compounding-builder/) | A coding agent, a project with executable checks, and POSIX with Python 3.8+ for the verifier. Automated multi-agent workflows require Google Antigravity Dynamic Workflows. |
| [context-recovery](skills/context-recovery/) | Access to the current conversation. Recovering older or missing material depends on the host’s history tools. |
| [design-audit](skills/design-audit/) | An interface the agent can inspect at the requested viewports, or screenshots with the review scope stated. |
| [elegant-reports](skills/elegant-reports/) | Node.js and package dependencies for HTML rendering. Hosted PDF conversion requires a Nutrient API key. |
| [ga4](skills/ga4/), [gsc](skills/gsc/) | Python dependencies from each package and read-only Google OAuth for the Analytics Data API or Search Console API. |
| [gong](skills/gong/) | Bash, curl, jq and authorized Gong API access. Activity reports also use Python and timezone data. |
| [google-ads](skills/google-ads/) | An authenticated Ads browser session or configured Google Ads API access. |
| [jira](skills/jira/) | An authenticated Jira connector or a configured Jira CLI exposing the requested operation. |
| [nutrient-openclaw](skills/nutrient-openclaw/) | OpenClaw with the documented Nutrient plugin. DWS document processing uses an external service and consumes credits. |
| [planner](skills/planner/) | Project context and Markdown for a task plan. |
| [prove-it](skills/prove-it/) | A coding agent with shell access to run the project's own checks. Instructions only; no bundled scripts. |
| [salesforce](skills/salesforce/) | An authenticated Salesforce CLI (`sf`) and access to the target org. |
| [task-orchestrator](skills/task-orchestrator/) | A task plan and the native worker or local CLI backend selected in the skill. |
| [zendesk](skills/zendesk/) | Authorized access to the Zendesk API for the named tenant. |
| [gallery-scraper](clawdbot/gallery-scraper/) | Browser access to an authorized gallery and permission to save the requested images locally. The public URL download helper requires Python 3.8+. |
| [knowledge-graph](clawdbot/knowledge-graph/) | A writable local knowledge directory. Recurring extraction or synthesis uses a configured host scheduler. |
| [todo-tracker](clawdbot/todo-tracker/) | Bash and a writable local store for updates. |
| [codex](codex/codex/) | A configured Codex CLI on the machine running the command. |
| [munger-observer](prompts/munger-observer/) | A specific decision and its evidence. Optional prior context or scheduling depends on the host. |

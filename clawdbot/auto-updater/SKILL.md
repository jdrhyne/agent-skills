---
name: auto-updater
description: Set up or run explicitly requested OpenClaw and ClawHub updates for a named installation and selected skills, with before-and-after checks.
metadata: {"version":"1.1.0","openclaw":{"emoji":"🔄","os":["darwin","linux"]}}
---

# Auto-updater

Identify the target installation, profile, workspace and requested skill slugs. Check the installed tools before choosing an update path.

```bash
openclaw --version
openclaw update --help
openclaw update status
clawhub list
clawhub update --help
```

For an authorized core update, use the method supported by that installation. Package-managed and container deployments may require updating through their owner. For an authorized skill update, run `clawhub update <slug>` in its workspace. Reserve `--all` for an explicit request covering every installed registry skill. If local modifications conflict, report the affected files and preserve them.

For a recurring request, follow the [scheduling guide](references/agent-guide.md). A one-time status check or update needs no job. Verify core and skill versions after each change, run the installation's read-only health check and report individual failures. Repairing configuration, replacing local edits and sending a report to a new destination need their own scope.

[OpenClaw update reference](https://docs.openclaw.ai/cli/update) · [Example reports](references/summary-examples.md)

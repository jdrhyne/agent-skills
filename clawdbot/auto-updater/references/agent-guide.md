# Scheduling updates

Record the installation, authorized core or skill updates, timezone and cadence. If a notification was requested, record the exact delivery destination. Run these discovery commands on the target host.

```bash
openclaw cron list --all
openclaw cron add --help
openclaw update --help
clawhub update --help
```

Check for an existing job that covers the same installation and packages. For core-only unattended updates, also check whether the installation already uses OpenClaw's native automatic updater or an external package manager.

Create the requested job with the installed CLI's supported options. Use an isolated session with a prompt naming the exact workspace, checks and allowed updates. Use an explicit authorized destination for delivery or select `--no-deliver` when supported. Configure failure reporting without copying credentials or raw logs. Verify the saved schedule, timezone, scope and delivery route using the job ID. Disable or remove only the intended job by ID.

[OpenClaw scheduling reference](https://docs.openclaw.ai/cli/cron)

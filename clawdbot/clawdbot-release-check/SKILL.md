---
name: clawdbot-release-check
description: Check for new stable OpenClaw releases and suppress repeated notices on consecutive runs.
homepage: https://github.com/openclaw/openclaw
metadata: {"openclaw":{"emoji":"🔄","requires":{"bins":["python3"]}}}
---

# OpenClaw Release Check

Checks GitHub for stable OpenClaw releases and records each printed notice. The checker requires Python 3.8 or later.

## Installation

```bash
clawhub install clawdbot-release-check
```

## Quick Setup (cron)

Scheduling requires a running OpenClaw gateway, the `openclaw` CLI and `jq`. Set it up only when the user requests a recurring check and the delivery destination is known. The hour uses the scheduler’s default timezone.

```bash
# Add daily update check at 9am, notify via Telegram
bash "{baseDir}/scripts/setup.sh" --telegram YOUR_TELEGRAM_ID

# Custom hour
bash "{baseDir}/scripts/setup.sh" --hour 8 --telegram YOUR_TELEGRAM_ID

# Remove cron job
bash "{baseDir}/scripts/setup.sh" --uninstall
```

After setup, check the job ID, schedule and delivery route with `openclaw cron list --all`.

## Manual Usage

```bash
bash "{baseDir}/scripts/check.sh"
bash "{baseDir}/scripts/check.sh" --status
bash "{baseDir}/scripts/check.sh" --force
bash "{baseDir}/scripts/check.sh" --all-highlights
bash "{baseDir}/scripts/check.sh" --reset
bash "{baseDir}/scripts/check.sh" --help
```

## Files

- State: `~/.openclaw/clawdbot-release-check-state.json`
- Cache: `~/.openclaw/clawdbot-release-check-cache.json`

## Configuration

Environment variables:

- `OPENCLAW_STATE_DIR` — state/cache directory (default: `~/.openclaw`). Set it to the existing legacy state directory to retain earlier notification history.
- `OPENCLAW_DIR` — path to OpenClaw source/install
- `CACHE_MAX_AGE_HOURS` — cache TTL in hours (default: 24)

The checker considers stable releases in the most recent 100 returned by GitHub. Status prints installed and latest versions without consuming a notice. Notification state records that the checker printed a notice. Concurrent runs can print the same notice, and delivery to a recipient depends on the gateway. Configure one schedule per state directory.

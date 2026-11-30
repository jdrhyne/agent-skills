---
name: skill-sync
description: Sync skills between local installation and the GitHub source-of-truth repository. Use when asked to install, update, list, or push skills.
---

# Skill Sync

Manage skills from the shared GitHub repository with GitHub as canonical source of truth.

> Never commit secrets. Keep keys/tokens out of SKILL.md and scripts.

## Quick Reference

```bash
# List available skills in the repo
skill-sync list

# Install one skill
skill-sync install <skill-name>

# Install/update all skills from repo
skill-sync install --all

# Push a local skill update to repo via PR
skill-sync push <skill-name>

# Refresh local repo cache
skill-sync update
```

## Commands

### `skill-sync list`
The helper requires Bash, Git and Python 3. Lists entries in the repository’s `skills/` category. The helper operates on that category only.

### `skill-sync install <name>`
Installs a skill into the local skills directory. When the current installation differs, the helper prints the backup path before replacement.

### `skill-sync install --all`
Installs/updates all skills from repo.

### `skill-sync push <name>`
Publishes a branch and opens a draft PR in the public repository. Review the complete local folder, including untracked files and generated data, before requesting approval for that exact public upload. Run this command only after approval. A failed validation may leave the dedicated cache on its preparation branch for inspection.

### `skill-sync update`
Pulls latest repo changes without installing.

## Configuration

Default paths:
- Repo clone: `~/.agent-skills-repo`
- Local skills: set `CLAWD_SKILLS_DIR` for a custom workspace. The default keeps an existing `~/clawd/skills` installation or selects the default OpenClaw workspace under `${OPENCLAW_STATE_DIR:-$HOME/.openclaw}/workspace/skills`.
- Public PR preparation uses the repository's Python and PyYAML catalog tooling.
- Remote: `https://github.com/jdrhyne/agent-skills.git`

#!/bin/bash
#
# validate-skills.sh
# Validates all SKILL.md files across skills/, clawdbot/, codex/, prompts/
#

set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$repo_root/scripts/skill_metadata.py" validate "$repo_root"
"$repo_root/scripts/update-readme.sh" --check

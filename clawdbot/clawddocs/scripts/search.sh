#!/usr/bin/env bash
set -euo pipefail
if [[ -z ${1:-} ]]; then
  echo "Usage: search.sh <keyword>" >&2
  exit 2
fi
curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --max-time 30 https://docs.openclaw.ai/llms.txt | grep -iF -- "$1"

#!/usr/bin/env bash
set -euo pipefail
path=${1:-}
if [[ ! $path =~ ^[a-zA-Z0-9_-]+(/[a-zA-Z0-9_-]+)*$ ]]; then
  echo "Usage: fetch-doc.sh <doc/path>" >&2
  exit 2
fi
exec curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --max-time 30 "https://docs.openclaw.ai/$path.md"

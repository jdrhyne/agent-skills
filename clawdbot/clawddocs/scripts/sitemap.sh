#!/usr/bin/env bash
set -euo pipefail
exec curl --fail --silent --show-error --location --proto '=https' --proto-redir '=https' --max-time 30 https://docs.openclaw.ai/sitemap.xml

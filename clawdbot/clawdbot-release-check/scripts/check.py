#!/usr/bin/env python3
"""Print a new stable OpenClaw release, remembering the last notice."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from urllib.request import Request, urlopen


def save(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(mode="w", dir=path.parent, delete=False) as file:
        try:
            json.dump(contents, file)
            file.flush()
            os.replace(file.name, path)
        finally:
            Path(file.name).unlink(missing_ok=True)


def version(value):
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?(?:\+[0-9A-Za-z.-]+)?", value)
    if not match:
        raise ValueError("unrecognized installed or release version")
    return (*map(int, match.groups()[:3]), match[4] is None)


def installed():
    folder = os.environ.get("OPENCLAW_DIR") or os.environ.get("CLAWDBOT_DIR")
    if folder:
        return json.loads((Path(folder) / "package.json").read_text())["version"]
    raw = subprocess.check_output(["openclaw", "--version"], text=True)
    match = re.search(r"\b\d+\.\d+\.\d+(?:-[\w.-]+)?(?:\+[\w.-]+)?", raw)
    if not match:
        raise ValueError("cannot read installed OpenClaw version; set OPENCLAW_DIR")
    return match[0]


def load_releases(cache, force):
    ttl = int(os.environ.get("CACHE_MAX_AGE_HOURS", "24"))
    now = int(time.time() * 1000)
    if cache.is_file() and not force:
        try:
            data = json.loads(cache.read_text())
            if 0 <= now - data["fetchedAtMs"] < ttl * 3600000 and isinstance(data["releases"], list):
                return data["releases"]
        except (ValueError, KeyError, TypeError):
            pass
    request = Request("https://api.github.com/repos/openclaw/openclaw/releases?per_page=100",
                      headers={"Accept": "application/vnd.github+json", "User-Agent": "openclaw-release-check"})
    with urlopen(request, timeout=20) as response:
        releases = json.load(response)
    if not isinstance(releases, list) or not releases:
        raise ValueError("release lookup returned no releases")
    save(cache, {"fetchedAtMs": now, "releases": releases})
    return releases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for flag in ("status", "force", "reset", "clear-cache", "all-highlights"):
        parser.add_argument("--" + flag, action="store_true")
    args = parser.parse_args()
    folder = Path(os.environ.get("OPENCLAW_STATE_DIR", Path.home() / ".openclaw"))
    state = folder / "clawdbot-release-check-state.json"
    cache = folder / "clawdbot-release-check-cache.json"
    if args.reset or args.clear_cache:
        if args.reset:
            state.unlink(missing_ok=True)
        if args.clear_cache:
            cache.unlink(missing_ok=True)
        return
    current = installed()
    current_key = version(current)
    force = args.force or args.all_highlights
    stable = [r for r in load_releases(cache, force)
              if not r.get("draft") and not r.get("prerelease")
              and re.fullmatch(r"v?\d+\.\d+\.\d+(?:\+[0-9A-Za-z.-]+)?", r.get("tag_name", ""))]
    stable.sort(key=lambda r: version(r["tag_name"]), reverse=True)
    if not stable:
        raise ValueError("no stable release in the fetched page")
    latest = stable[0]
    tag = latest["tag_name"]
    if args.status:
        print(f"Current: {current}\nLatest: {tag}\nRelease: {latest['html_url']}")
        return
    if version(tag) <= current_key:
        return
    if not force and state.exists() and json.loads(state.read_text()).get("lastNotifiedVersion") == tag:
        return
    print(f"OpenClaw update available: {current} → {tag}\n{latest['html_url']}")
    for release in stable if args.all_highlights else stable[:1]:
        if version(release["tag_name"]) <= current_key:
            break
        lines = [line.strip() for line in (release.get("body") or "").splitlines() if line.strip()]
        if lines:
            print(f"\n{release['tag_name']} release notes:\n" + "\n".join(lines[:6])[:500])
    save(state, {"lastNotifiedVersion": tag, "lastCheckMs": int(time.time() * 1000)})


if __name__ == "__main__":
    try:
        main()
    except (OSError, KeyError, ValueError, TypeError, subprocess.CalledProcessError) as error:
        sys.exit(f"OpenClaw release check failed: {error}")

#!/usr/bin/env bash
# Exercise the install path with a disposable, offline cache.
set -euo pipefail
helper="$(cd "$(dirname "$0")/../scripts" && pwd)/skill-sync"
fixture=$(mktemp -d)
trap 'rm -r "$fixture"' EXIT
export AGENT_SKILLS_REPO="$fixture/cache" CLAWD_SKILLS_DIR="$fixture/local"
src="$AGENT_SKILLS_REPO/skills/example"
dest="$CLAWD_SKILLS_DIR/example"
mkdir -p "$AGENT_SKILLS_REPO/.git" "$src" "$dest" "$fixture/bin"
cat > "$fixture/bin/git" <<'SH'
#!/usr/bin/env bash
case "$3" in
  remote) echo 'https://github.com/jdrhyne/agent-skills.git' ;;
  symbolic-ref) echo main ;;
  rev-parse) echo fixture ;;
  status|pull) ;;
  *) exit 19 ;;
esac
SH
chmod +x "$fixture/bin/git"
export PATH="$fixture/bin:$PATH"
for command in install push; do
  if "$helper" "$command" '..' 2>/dev/null; then exit 1; fi
done
echo fixture > "$src/SKILL.md"
echo fixture > "$src/tool"
chmod 755 "$src/tool"
cp -Rp "$src/." "$dest/"
chmod 644 "$dest/tool"
"$helper" install example
test -x "$dest/tool"
test ! -x "$CLAWD_SKILLS_DIR"/.install.*/previous/tool
ln -s tool "$src/link"
ln -s SKILL.md "$dest/link"
"$helper" install example
test "$(readlink "$dest/link")" = tool
"$helper" install example | grep -q 'already matches'
echo 'PASS: skill-sync install identity, local backups and invalid slugs'

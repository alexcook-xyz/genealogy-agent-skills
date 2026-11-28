#!/usr/bin/env bash
# Install the genealogy skills and agents for ALL Claude Code sessions (user level).
#
#   ./install.sh               symlink skills into ~/.claude/skills and agents into ~/.claude/agents
#   ./install.sh --dry-run     show what would happen
#   ./install.sh --uninstall   remove only the symlinks that point into this repo
#
# Symlinks mean `git pull` in this repo updates every session. Existing real folders or files
# with the same name are never overwritten; they are skipped and reported.
# Start a new Claude Code session afterwards. Skills then work in whatever folder the session
# is in: they resolve the research repo from the current directory (see where.sh).
set -eu

repo="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"
claude_dir="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
mode="install"; dry=0
for a in "$@"; do
  case "$a" in
    --dry-run) dry=1 ;;
    --uninstall) mode="uninstall" ;;
    -h|--help) sed -n '2,10p' "$0"; exit 0 ;;
    *) echo "unknown option: $a" >&2; exit 2 ;;
  esac
done

run() { if [ "$dry" = 1 ]; then echo "  [dry-run] $*"; else "$@"; fi; }
installed=0; skipped=0; removed=0

link_item() {   # $1 = source path, $2 = destination path
  src="$1"; dst="$2"
  if [ -L "$dst" ]; then
    if [ "$(readlink -f "$dst")" = "$(readlink -f "$src")" ]; then echo "  ok      $(basename "$dst") (already linked)"; return; fi
    echo "  skip    $(basename "$dst"): symlink points elsewhere ($(readlink "$dst"))"; skipped=$((skipped+1)); return
  fi
  if [ -e "$dst" ]; then
    echo "  skip    $(basename "$dst"): a real file or folder already exists (left untouched)"; skipped=$((skipped+1)); return
  fi
  run ln -s "$src" "$dst"; echo "  link    $(basename "$dst")"; installed=$((installed+1))
}

unlink_item() { # $1 = destination path
  dst="$1"
  if [ -L "$dst" ]; then
    target="$(readlink -f "$dst" || true)"
    case "$target" in "$repo"/*) run rm "$dst"; echo "  removed $(basename "$dst")"; removed=$((removed+1)) ;; esac
  fi
}

if [ "$mode" = "install" ]; then
  run mkdir -p "$claude_dir/skills" "$claude_dir/agents"
  echo "Skills -> $claude_dir/skills"
  for d in "$repo"/skills/*/; do
    [ -f "$d/SKILL.md" ] || continue
    link_item "${d%/}" "$claude_dir/skills/$(basename "$d")"
  done
  echo "Agents -> $claude_dir/agents"
  for f in "$repo"/agents/*.md; do
    [ -f "$f" ] || continue
    link_item "$f" "$claude_dir/agents/$(basename "$f")"
  done
  echo
  echo "linked: $installed   skipped: $skipped"
  echo "Start a NEW Claude Code session to load them. Update later with: git -C \"$repo\" pull"
else
  for d in "$repo"/skills/*/; do unlink_item "$claude_dir/skills/$(basename "$d")"; done
  for f in "$repo"/agents/*.md; do unlink_item "$claude_dir/agents/$(basename "$f")"; done
  echo "removed: $removed"
fi

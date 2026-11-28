#!/usr/bin/env bash
# Print the environment the genealogy skills should use. Safe to run anywhere; changes nothing.
#
#   RESEARCH_REPO        git root of the current directory (the repo being worked on)
#   RESEARCH_REPO_STATE  initialized | uninitialized | skills-repo | not-git
#   VALIDATOR            validator to run (the repo's own tools/validate.py, else the skills repo copy)
#   SKILLS_REPO          writable clone of genealogy-agent-skills (for knowledge-capture), or empty
#   GH_REPO              owner/name of the research repo on GitHub, or empty
set -u

here="$(cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")" && pwd)"   # <skills-repo>/skills/research-repo-init/scripts
plugin_root="$(cd "$here/../../.." && pwd)"

# Writable skills clone: explicit override, else the install location, else the default path.
skills_repo=""
for c in "${GENEALOGY_SKILLS_REPO:-}" "$plugin_root" "$HOME/genealogy-agent-skills"; do
  if [ -n "$c" ] && [ -d "$c/.git" ] && [ -f "$c/CONVENTIONS.md" ]; then skills_repo="$(cd "$c" && pwd)"; break; fi
done

if root="$(git rev-parse --show-toplevel 2>/dev/null)"; then
  root="$(cd "$root" && pwd)"
  if [ -f "$root/.claude-plugin/plugin.json" ] && [ -f "$root/CONVENTIONS.md" ] && [ -d "$root/skills" ]; then
    state="skills-repo"
  elif [ -d "$root/people" ] && [ -d "$root/sources" ] && [ -d "$root/questions" ]; then
    state="initialized"
  else
    state="uninitialized"
  fi
else
  root="$(pwd)"; state="not-git"
fi

if [ -f "$root/tools/validate.py" ]; then
  validator="$root/tools/validate.py"
else
  validator="$plugin_root/skills/repo-schema-validate/scripts/validate.py"
fi

gh_repo=""
if [ "$state" != "not-git" ] && command -v gh >/dev/null 2>&1; then
  gh_repo="$(cd "$root" && timeout 8 gh repo view --json nameWithOwner -q .nameWithOwner 2>/dev/null || true)"
fi

# Values are shell-quoted (%q) so the output is safe to `eval` even when a path contains spaces.
printf 'RESEARCH_REPO=%q\n' "$root"
printf 'RESEARCH_REPO_STATE=%q\n' "$state"
printf 'VALIDATOR=%q\n' "$validator"
printf 'SKILLS_REPO=%q\n' "$skills_repo"
printf 'GH_REPO=%q\n' "$gh_repo"

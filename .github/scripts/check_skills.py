#!/usr/bin/env python3
"""Check that every SKILL.md and agent file has valid frontmatter and that skill names match folders."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
problems = []


def fm(path):
    t = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", t, re.S)
    if not m:
        return None
    d = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, _, v = line.partition(":")
            d[k.strip()] = v.strip()
    return d


for p in sorted((root / "skills").glob("*/SKILL.md")):
    d = fm(p)
    folder = p.parent.name
    if d is None:
        problems.append(f"{p.relative_to(root)}: no frontmatter")
        continue
    if not d.get("description"):
        problems.append(f"{p.relative_to(root)}: no description")
    # Existing legacy skills may differ; new skills must match their folder.
    if d.get("name") and d["name"] != folder:
        problems.append(f"{p.relative_to(root)}: name '{d['name']}' != folder '{folder}'")

for p in sorted(q for q in (root / "agents").glob("*.md") if q.name != "README.md"):
    d = fm(p)
    if d is None:
        problems.append(f"{p.relative_to(root)}: no frontmatter")
        continue
    if d.get("name") != p.stem:
        problems.append(f"{p.relative_to(root)}: name '{d.get('name')}' != file name '{p.stem}'")
    if d.get("model") not in {"opus", "sonnet", "haiku", "inherit"}:
        problems.append(f"{p.relative_to(root)}: model '{d.get('model')}' not opus/sonnet/haiku/inherit")
    if d.get("effort") not in {"low", "medium", "high", "xhigh", "max"}:
        problems.append(f"{p.relative_to(root)}: effort '{d.get('effort')}' not low/medium/high/xhigh/max")
    if not d.get("description"):
        problems.append(f"{p.relative_to(root)}: no description")

for line in problems:
    print("ERROR", line)
print(f"{len(problems)} problem(s)")
sys.exit(1 if problems else 0)

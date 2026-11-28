---
name: repo-schema-validate
description: Run the research-repository validator (frontmatter, IDs, links, citations, proven-needs-review, privacy checks) and interpret its errors. Use before every commit or PR in a research repo, and when CI fails.
---

# Repo Schema Validate

```bash
# Run these lines together in ONE shell command (each command starts a fresh shell, so the variables do not persist).
eval "$(bash <skill-dir>/../research-repo-init/scripts/where.sh)"     # sets RESEARCH_REPO, VALIDATOR, ...
python3 "$VALIDATOR" "$RESEARCH_REPO"                                 # the repo's own copy, else the skills copy
python3 <skill-dir>/scripts/validate.py --self-test                   # test the validator itself
```

`$VALIDATOR` is the repo's `tools/validate.py` when it exists, so each research repo is checked by the version
it was initialized with. In CI it runs as `python3 tools/validate.py .`.

The validator enforces `CONVENTIONS.md`. It uses only the Python standard library.

## What it checks
- Every person and source file has the required frontmatter, a matching ID, and valid values.
- Every fact has a `[[S-...]]` source that exists (only `tradition` may lack one).
- `proven` facts need a question with `proof.md` and a `review.md` with `verdict: pass`.
- Every `[[P-...]]` and `[[S-...]]` link resolves; parent, spouse, and merge targets exist.
- Question folders have `plan.md`; each question file has valid frontmatter.
- Privacy: DNA kit numbers and "match name:" lines are errors; living or recent people are warnings.

## Fixing errors
- Formatting, missing keys, broken links from renames: the `repo-clerk` agent can fix them.
- A missing source, an invalid grade, or `proven` without review needs a research decision. Do not edit the
  validator or the grade to make it pass; fix the evidence, or downgrade the grade.
- If a rule is wrong, change `CONVENTIONS.md` and the validator together, in their own PR to the skills repo.

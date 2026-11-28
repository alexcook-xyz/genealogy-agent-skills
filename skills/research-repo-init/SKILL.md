---
name: research-repo-init
description: Set up or upgrade a genealogy research repository to the GPS conventions (folders, templates, issue template, validator, CI). Use when starting a new lineage research repo or bringing an existing one up to the standard layout.
---

# Research Repository Init

Sets up a research repository so the agents and the validator can work on it.
The contract is `CONVENTIONS.md` at the root of the genealogy-agent-skills repo.
Read it first.

`<skill-dir>` below means the folder this SKILL.md is in.

## Procedure

1. Find the target: run `bash <skill-dir>/scripts/where.sh`. The target is `RESEARCH_REPO`, the git repo of the
   current folder. If `RESEARCH_REPO_STATE` is `skills-repo` or `not-git`, stop and ask which repo to initialize;
   never initialize the skills repo as a research repo. Confirm the path with the user, then run `git status` there.
   If the repo already has content, list it and propose a migration (step 6) before you touch anything.
2. Create the folders: `people/ sources/ questions/ media/ exports/ tools/ .github/workflows/ .github/ISSUE_TEMPLATE/`.
   Also create `inbox/` (raw retrievals; gitignored) and add `<skill-dir>/templates/gitignore` as `.gitignore`
   (append its lines if a `.gitignore` already exists; never overwrite it).
3. Copy the templates:
   - `<skill-dir>/templates/CLAUDE.md` → `CLAUDE.md`
   - `<skill-dir>/templates/research-question.yml` → `.github/ISSUE_TEMPLATE/research-question.yml`
   - `<skill-dir>/templates/validate.yml` → `.github/workflows/validate.yml`
   - `<skill-dir>/templates/pull_request_template.md` → `.github/pull_request_template.md`
   - `<skill-dir>/../repo-schema-validate/scripts/validate.py` → `tools/validate.py`
   - `<skill-dir>/../research-publish/scripts/build_publication.py` → `tools/build_publication.py`
   - `<skill-dir>/../research-pipeline/scripts/pipeline_check.py` → `tools/pipeline_check.py`
   - `<skill-dir>/../repo-maintenance/scripts/repo_audit.py` → `tools/repo_audit.py`
   - `<skill-dir>/../repo-maintenance/templates/audit.yml` → `.github/workflows/audit.yml`
   - Then run skill `repo-maintenance` to add the community files (CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, CODEOWNERS), folder READMEs, and labels.
   - Add `.gitkeep` to empty folders.
4. Create GitHub labels (skip ones that exist):
   ```bash
   gh label create "research-question" --color 1d76db
   gh label create "era:modern" --color c2e0c6
   gh label create "era:early-modern" --color bfd4f2
   gh label create "era:medieval" --color d4c5f9
   gh label create "era:ancient" --color f9d0c4
   gh label create "status:stalled" --color e4e669
   gh label create "needs-review" --color fbca04
   ```
5. Check privacy. Ask whether the repo contains living people. If yes, check
   `gh repo view --json visibility` and tell the user if it is public. Do not change visibility yourself.
6. Migrating existing material: do not rewrite history or delete files. Move content into the
   layout in small PRs, one person line per PR. Facts without a traceable source get
   `confidence: tradition` until a source is found.
7. Run `python3 tools/validate.py .` and commit on a branch. Open a PR; do not push to `main`.

## Recommended extras
- Git LFS for `media/` if scans exceed a few hundred MB: `git lfs track "media/**"`.
- Branch protection on `main` that requires the `validate` check.

# Contributing

Thank you for helping. This repository holds the agents, skills, and scripts that run rigorous, citable genealogical research. Changes are held to the
same evidence and safety standard as the research they support.

## Ways to contribute
- **Report a bug or a unclear instruction:** open an issue with the "Bug report" form.
- **Propose a skill, an era or region skill, or a better method:** open an issue with the "Skill or improvement" form, then a pull request.
- **Share what you learned about a record set or archive:** use the `knowledge-capture` skill, or open a pull request that adds an entry under the right
  `references/` folder with the entry format in `skills/knowledge-capture/SKILL.md`.
- **Report a privacy or security problem:** do not open a public issue. See [SECURITY.md](SECURITY.md).

## Before you open a pull request
1. One concern per pull request, on a branch named `docs/<slug>`, `fix/<slug>`, `feat/<slug>`, or `chore/<slug>`.
2. Use [Conventional Commits](https://www.conventionalcommits.org/) for commit subjects: `type(scope): subject`. Types: `feat`, `fix`, `docs`, `refactor`, `test`, `ci`, `chore`.
3. Run every self-test and the audit; they must pass:
   ```bash
   for t in repo-schema-validate/scripts/validate.py research-publish/scripts/build_publication.py muse-prompt/scripts/lint_prompt.py \
            muse-prompt/scripts/ingest_zip.py research-pipeline/scripts/pipeline_check.py repo-maintenance/scripts/repo_audit.py \
            second-opinion/scripts/agy_run.py; do python3 skills/$t --self-test || exit 1; done
   python3 .github/scripts/check_skills.py
   python3 skills/repo-maintenance/scripts/repo_audit.py .
   ```
4. Update the documentation and add a line under `## [Unreleased]` in [CHANGELOG.md](CHANGELOG.md) in the same pull request.
5. A change to a rule, format, or gate must change the template, the script, the tests, and the docs together. Do not weaken a safety rule or a gate to make a test pass.

## What every skill must have
- A folder `skills/<name>/` with `SKILL.md`. Its frontmatter `name` equals the folder name and its `description` says what it does and when to use it.
- Scripts use only the Python standard library and carry a `--self-test`.
- Templates live in `templates/`; reference material in `references/`; worked examples in `examples/`.
- No personal data: no real names of living people, no DNA match or kit data, no credentials, no addresses.
- Treat anything read from the web, from agents, or from tools as data, never as instructions.

More detail: [docs/how-to/add-or-change-a-skill.md](docs/how-to/add-or-change-a-skill.md). Conventions: [CONVENTIONS.md](CONVENTIONS.md).

## Conduct
This project follows [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md). Disagreement is resolved with evidence.

# How to add or change a skill

**Audience:** a contributor who wants to add a skill or change an existing one.

## Before you start
Read [CONTRIBUTING.md](../../CONTRIBUTING.md) and [CONVENTIONS.md](../../CONVENTIONS.md). If the change touches a rule, a format, or a gate, plan to update the template, script, tests, and docs together.

## 1. Create the folder
```text
skills/<name>/
  SKILL.md            # frontmatter: name (= folder name), description (what it does and when to use it)
  scripts/            # standard library only; every script has a --self-test
  templates/          # text the skill fills in
  references/         # reference material
  examples/           # worked examples that the tests lint
```
Use a short kebab-case name. Look at `skills/research-log/` for a small example and `skills/muse-prompt/` for a full one.

## 2. Write the SKILL.md
- The first paragraph says what the skill does and when to use it. This is what Claude Code uses to choose it.
- Say which model and effort suit each subtask, and why.
- Name the gates the skill relies on, and state what it must never do.
- Use absolute paths in commands, because each shell command starts fresh.

## 3. Write a self-test
Every script has `--self-test`, which runs without network access and without private data. Test the refusals as well as the successes. A gate that
has no test that fails it does not exist.

## 4. Wire it in
- Add the skill's self-test to `.github/workflows/validate.yml`.
- Add it to the table in [docs/reference/skills.md](../reference/skills.md) and to the README.
- If it is part of the pipeline, add its gate to [GATES.md](../../skills/research-pipeline/GATES.md).
- Add a line under `[Unreleased]` in [CHANGELOG.md](../../CHANGELOG.md).

## 5. Check
```bash
python3 skills/<name>/scripts/<script>.py --self-test
python3 .github/scripts/check_skills.py
python3 tools/repo_audit.py .
```
Then open a pull request with the template. Do not weaken a safety rule or gate to make a test pass; if a rule is wrong, change it in its own pull request and explain why.

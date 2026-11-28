# Changelog

All notable changes are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- `browser-retrieval`: retrieves record pages through Claude's built-in browser pane instead of Muse, with sign-in, bot-check, paid-order, and download stops, and a log entry for every page.

### Changed
- Agents no longer set a model. They run on the session's model; `check_skills.py` fails if an agent sets `model:`.
- `research-pipeline` is now an autonomous driver: it chooses each next step from the gate state, runs free and local work without asking, and stops only at four named hard stops (Muse, second-opinion data send, paid or remote requests, outward actions such as comments, merges, and releases).

### Added
- A lean research team for Claude Code built on the Genealogical Proof Standard: five agents (`records-searcher`, `evidence-analyst`, `adversarial-reviewer`, `dna-analyst`, `repo-clerk`) with a model and effort chosen for each task.
- Process skills: `research-pipeline` (stages with enforced gates), `gps-research-question`, `gps-research-plan`, `research-log`, `source-citation`, `evidence-classification`, `conflict-resolution`, `proof-argument`, `person-dedupe`, `confidence-grading`.
- Domain skills: `era-modern`, `era-early-modern`, `era-medieval`, `era-ancient`, `paleography-translation`, `dna-analysis`.
- `muse-prompt`: linted, site-specific prompts for the Muse browser agent that run parallel agents and tabs, return one zip with an answer report, and unpack it safely with `ingest_zip.py`.
- `second-opinion`: privacy-gated second readers through the agy CLI (Gemini) for review, handwriting, and triage.
- `research-publish` and `repo-maintenance`: publication readiness, exports (GEDCOM 7, CSV, CSL-JSON), and a repository audit for public-facing standards, with standard issue and pull request comments.
- `research-repo-init`, `repo-schema-validate`, and `knowledge-capture`; `install.sh` for user-level installation; `CONVENTIONS.md` and `GATES.md`.
- Self-tests for every script, run in CI, and community files (license, contributing, code of conduct, security, support, citation, issue and pull request templates).

### Changed
- Moved the earlier prompts, platform installers, and project-specific skills to `legacy/`; they are not installed and are superseded.
- Rewrote the README and added `docs/` organized by the Diátaxis framework.

## [0.1.0] - 2026-11-27

### Added
- Initial one-line prompts, platform installer guides (Antigravity, Claude, Codex, Muse), and four early skills (`claude-browser`, `research-issue`, `code-review`, `pr-create-and-review`).

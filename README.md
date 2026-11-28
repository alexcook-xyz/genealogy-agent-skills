# Genealogy Agent Skills

Agents, skills, and checking scripts for rigorous, citable genealogical research with [Claude Code](https://claude.com/claude-code), built on the
[Genealogical Proof Standard](https://www.bcgcertification.org/) (GPS). They plan a research question, search records in parallel, log every search
(including the empty ones), analyze the evidence, have an independent reviewer try to break the conclusion, validate the result, and prepare it for publication.

**Status:** pre-release (`[Unreleased]` in [CHANGELOG.md](CHANGELOG.md)). Every script has a self-test, and CI runs them on every pull request.

## Who this is for
- Family historians and researchers who want a repeatable, auditable method.
- Academics and archivists who want to check, reuse, or extend the method.
- Developers who maintain the skills.

## Quick start
```bash
git clone https://github.com/alexcook-xyz/genealogy-agent-skills.git
cd genealogy-agent-skills
./install.sh --dry-run     # preview the links
./install.sh               # link skills and agents into ~/.claude (start a new Claude Code session afterwards)
```

In your research repository (created with `/research-repo-init`), work an issue with:

```text
/research-pipeline 12      # GitHub issue 12
```

[The first-question tutorial](docs/tutorials/first-question.md) walks through one question from start to finish.

## What is in the box
| Part | Where | What it does |
|---|---|---|
| Agents | [`agents/`](agents/) | Five specialists, each with a model and effort chosen for its work |
| Pipeline | [`skills/research-pipeline/`](skills/research-pipeline/) | Runs a question through stages with enforced gates; see [GATES.md](skills/research-pipeline/GATES.md) |
| Process | `skills/gps-*`, `research-log`, `source-citation`, `evidence-classification`, `conflict-resolution`, `proof-argument`, `person-dedupe`, `confidence-grading` | The GPS steps as skills |
| Domain | `skills/era-*`, `paleography-translation`, `dna-analysis` | Record types, evidence limits, and privacy by era and kind of evidence |
| Browser retrieval | [`skills/muse-prompt/`](skills/muse-prompt/) | Linted prompts for a browser agent to fetch records, returned as one zip and unpacked safely |
| Second readers | [`skills/second-opinion/`](skills/second-opinion/) | An independent model (Gemini, via agy) on a privacy-checked set of files |
| Repositories | `skills/research-repo-init`, `repo-schema-validate`, `repo-maintenance` | Set up a research repository, validate its data, and keep it public-ready |
| Publication | [`skills/research-publish/`](skills/research-publish/) | Citable release: exports (GEDCOM 7, CSV, CSL-JSON), finding aid, DOI |

## Documentation
- **Tutorials:** [first research question](docs/tutorials/first-question.md)
- **How-to:** [add or change a skill](docs/how-to/add-or-change-a-skill.md) · [publish a research repository](docs/how-to/publish-a-research-repository.md)
- **Reference:** [data conventions](CONVENTIONS.md) · [gates](skills/research-pipeline/GATES.md) · [methods and grades](docs/reference/confidence-grades.md) · [skill index](docs/reference/skills.md)
- **Explanation:** [design and safety](docs/explanation/design.md) · [evidence ceilings by era](docs/explanation/evidence-by-era.md)

## Cite this work
Use GitHub's "Cite this repository" button, or [CITATION.cff](CITATION.cff). A release DOI will be added when the first release is made.

## Contributing, support, and conduct
[CONTRIBUTING.md](CONTRIBUTING.md) · [SUPPORT.md](SUPPORT.md) · [SECURITY.md](SECURITY.md) (report privacy and security problems privately) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)

## Legacy material
Earlier prompts, platform installers, and project-specific skills are kept in [`legacy/`](legacy/README.md). They are superseded and not installed.

## License
MIT. See [LICENSE](LICENSE). Research content produced with these tools is governed by the license of its own repository.

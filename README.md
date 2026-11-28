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

## Install prompt

Paste this into Claude Code in any folder. It installs the skills from this repository for every session and reports what it did.

```text
Install the genealogy agent skills from https://github.com/alexcook-xyz/genealogy-agent-skills.
1. If ~/genealogy-agent-skills does not exist, clone it there. If it exists, run git -C ~/genealogy-agent-skills pull --ff-only.
2. Run ~/genealogy-agent-skills/install.sh --dry-run and show me the output.
3. If the dry run looks right, run ~/genealogy-agent-skills/install.sh.
4. Run python3 ~/genealogy-agent-skills/.github/scripts/check_skills.py and confirm 0 problems.
5. Tell me to start a new Claude Code session, and list the skills now available.
Do not change any file outside ~/.claude and ~/genealogy-agent-skills.
```

Or install by hand:

```bash
git clone https://github.com/alexcook-xyz/genealogy-agent-skills.git ~/genealogy-agent-skills
cd ~/genealogy-agent-skills && ./install.sh
```

## How to use the skills

Start Claude Code in the folder of the repository you are working in, then type the command. Skills named below run in any session after `./install.sh`.

### Start here: work one GitHub issue
| Command | What it does |
|---|---|
| `/research-pipeline 12` | Runs research issue 12 through every stage, with gates. Use `/research-pipeline 12 resume` to continue after a pause. |

Read [the first-question tutorial](docs/tutorials/first-question.md) before your first run.

### Set up
| Skill | Use it to |
|---|---|
| `research-repo-init` | Create a new research repository with the standard folders, templates, validator and CI. Run once per repository. |
| `repo-maintenance` | Audit a repository for public readiness, fill in community files and labels, and draft issue and PR comments. |

### Research steps (used by the pipeline; you can also call them directly)
| Skill | Use it to |
|---|---|
| `gps-research-question` | Run one question end to end with the right agent and model at each step (the lead's routing table). |
| `gps-research-plan` | Write the plan: objective, hypotheses, jurisdictions, record groups, search order. |
| `research-log` | Log every search you make, including the ones that found nothing. |
| `source-citation` | Create a source file with an Evidence Explained citation and transcription. |
| `paleography-translation` | Transcribe and translate handwriting and foreign-language records, marking uncertainty. |
| `evidence-classification` | Classify each source and item of evidence (original or derivative; primary or secondary; direct, indirect or negative). |
| `conflict-resolution` | Write a reasoned resolution when two sources disagree. |
| `person-dedupe` | Decide whether records refer to the same person, and separate people who share a name. |
| `proof-argument` | Write the proof statement, summary or argument for a conclusion. |
| `confidence-grading` | Assign or change grades: proven, probable, possible, tradition, disproven. |
| `dna-analysis` | Interpret DNA matches and haplogroups without exposing any match's identity. |
| `era-modern`, `era-early-modern`, `era-medieval`, `era-ancient` | Look up record types and evidence limits for the period you are researching. |

### Browser and second-reader tools
| Skill | Use it to |
|---|---|
| `muse-prompt` | Write a linted prompt for the Muse browser agent to fetch records (Ancestry, FamilySearch, Find a Grave and others). Muse returns one zip, which you give back with "ingest M-1". |
| `second-opinion` | Send selected files to a Gemini model (through agy) for an independent review, second reading of handwriting, or triage. You approve the file list first. |

### Check and publish
| Skill | Use it to |
|---|---|
| `repo-schema-validate` | Check research data: frontmatter, IDs, citations, grades, links and privacy. Run before every commit. |
| `research-pipeline` | Check the gates for one question, with `--record` to log them. |
| `research-publish` | Prepare a research repository for release: exports (GEDCOM 7, CSV, CSL-JSON), finding aid, citation file, DOI. |
| `knowledge-capture` | Turn reusable lessons from a question into a reviewed pull request to this skills repository. |

Every gate, and who enforces it, is listed in [GATES.md](skills/research-pipeline/GATES.md). Full skill index: [docs/reference/skills.md](docs/reference/skills.md).

## What is in the box
| Part | Where | What it does |
|---|---|---|
| Agents | [`agents/`](agents/) | Five specialists, each with a model and effort chosen for its work |
| Pipeline | [`skills/research-pipeline/`](skills/research-pipeline/) | Runs a question through stages with enforced gates; see [GATES.md](skills/research-pipeline/GATES.md) |
| Process | `skills/gps-*`, `research-log`, `source-citation`, `evidence-classification`, `conflict-resolution`, `proof-argument`, `person-dedupe`, `confidence-grading` | The GPS steps as skills |
| Domain | `skills/era-*`, `paleography-translation`, `dna-analysis` | Record types, evidence limits, and privacy by era and kind of evidence |
| Browser retrieval | [`skills/muse-prompt/`](skills/muse-prompt/) | Linted prompts for a browser agent to fetch records, returned as one zip and unpacked safely |
| Browser retrieval (built-in pane) | [`skills/browser-retrieval/`](skills/browser-retrieval/) | Reads record pages in Claude's browser pane and downloads needed images or PDFs, with sign-in and paid-order stops |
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

---
name: research-publish
description: Bring the current research repository up to a publishable scholarly standard so other researchers and academics can find, cite, reuse, and verify it - README, CITATION.cff, methods, ethics, license, finding aid, GEDCOM/CSV/CSL exports, privacy redaction, and a versioned DOI release. Use when asked to publish, release, prepare for sharing, or "make the repo academic standard".
argument-hint: [--check | release]
---

# Research Publish

Makes the research repo of the **current folder** useful to outsiders. The standard it follows:

- **FAIR data:** Findable (README, finding aid, topics, DOI), Accessible (open license, plain-text formats),
  Interoperable (GEDCOM 7, CSV, CSL-JSON), Reusable (license, provenance, documented methods).
- **Citable:** `CITATION.cff` plus a Zenodo DOI per release, so the work can be cited like a dataset.
- **Verifiable:** methods stated, every claim linked to a citation and a confidence grade, review status visible.
- **Ethical:** living people withheld, DNA matches protected, rights to images stated.

## Step 0: find the repo
```bash
eval "$(bash <skill-dir>/../research-repo-init/scripts/where.sh)"
```
Stop unless `RESEARCH_REPO_STATE=initialized` (`skills-repo`: this is the wrong repo; `uninitialized`: run `research-repo-init` first).
Work in `$RESEARCH_REPO`. Use `$GH_REPO` for `gh`. Make the scripts available there once:
`cp <skill-dir>/scripts/build_publication.py "$RESEARCH_REPO/tools/"` (it imports `tools/validate.py`).

## Model and effort
Run at **opus / high**. The mechanical work is done by the script and needs no model. The privacy audit (step 2) is the
step that cannot be undone once the repo is public, so do not delegate it to a smaller model.

## Procedure

### 1. Preflight
`python3 "$VALIDATOR" "$RESEARCH_REPO"` must report 0 errors. Read the warnings. Run
`python3 tools/build_publication.py --check` to see what is missing.

### 2. Privacy and rights audit (blocks everything else)
Report each item to the user and wait for decisions. Never change repo visibility yourself.
1. **Living people.** List the withheld count from the build output. Confirm none appear in free text (`## Notes`, logs, proofs, issue
   threads linked from files). The script withholds from exports, but prose can still name them: grep names of living people.
2. **DNA.** No kit numbers, match names, or match lists anywhere, including `git log` for earlier commits. If history holds
   them, tell the user: history rewrite or a fresh public repo is needed. Do not rewrite history yourself.
3. **Images and transcriptions.** `media/` may hold only items you may redistribute (public domain, own photos, explicit permission).
   Database images (Ancestry, FamilySearch, etc.) are not yours to redistribute: remove them, keep the citation. Write
   `media/RIGHTS.md` listing every file with its rights basis. Facts are not copyrightable, but images and compiled databases carry terms.
4. **Sensitive content.** Adoptions, non-parental events, illegitimacy, mental illness, crimes, and enslaved persons: ask the user per case
   whether to publish, summarize, or withhold. Record enslaved people by the names in the records with the source, and say so in `ETHICS.md`.
5. **Visibility.** `gh repo view "$GH_REPO" --json visibility -q .visibility`. If private and the user wants public, tell them the
   audit result and let them flip it.

### 3. Collect metadata (ask; never invent)
Ask the user for: author names (as they want to be cited), ORCID (optional), affiliation (optional), contact method,
license choice, repository URL, and a one-sentence scope of the research.

Licenses (recommend, user decides): **CC BY 4.0** for the research content and data; **MIT** for `tools/` if you wish.
Put the official license text in `LICENSE` (obtain it from creativecommons.org; **ask the user before downloading** and say the
file and source). If you cannot get the official text, stop; do not paraphrase a license.

### 4. Fill the templates
Copy from `<skill-dir>/templates/` into the repo root and resolve every `{{PLACEHOLDER}}` from the metadata and the repo's real
state (counts from `INDEX.md`, question list, eras covered). Never leave a placeholder, and never write claims the repo
cannot back (for instance "exhaustively researched" for a `stalled` question).

| Template | Becomes | Purpose |
|---|---|---|
| `README.md.tmpl` | `README.md` | Abstract, scope, status, navigation, how to cite, limitations |
| `CITATION.cff.tmpl` | `CITATION.cff` | GitHub's "Cite this repository" and Zenodo metadata |
| `METHODS.md.tmpl` | `METHODS.md` | GPS, grading scale, evidence classification, tools and models used |
| `ETHICS.md.tmpl` | `ETHICS.md` | Privacy, DNA, rights, sensitive content, corrections policy |
| `CONTRIBUTING.md.tmpl` | `CONTRIBUTING.md` | How others submit corrections and new evidence |
| `CHANGELOG.md.tmpl` | `CHANGELOG.md` | Per-release record of what changed, by question |
| `RIGHTS.md.tmpl` | `media/RIGHTS.md` | Rights basis for each file in `media/` (only if `media/` has files) |
| `release.yml` | `.github/workflows/release.yml` | On a version tag: validate, build exports, attach them to the release |

State honestly in `METHODS.md` that AI agents assisted, which roles they played (searching, analysis, adversarial review), and
that every `proven` conclusion passed an independent adversarial review by a separate agent and was available for human review.
Academic readers expect AI use to be disclosed.

### 5. Build
```bash
python3 tools/build_publication.py          # exports/*.csv, sources.csl.json, pedigree.ged, INDEX.md
python3 tools/build_publication.py --check  # must report: Ready to publish.
```
Open `exports/pedigree.ged` and spot-check: no living people, dates parse, notes carry confidence.

### 6. Make it discoverable
- Repo description and topics (ask first; this edits the GitHub repo):
  `gh repo edit "$GH_REPO" --description "<scope sentence>" --add-topic genealogy --add-topic family-history --add-topic genealogical-proof-standard`
  plus a surname, place, or period topic.
- Optional: GitHub Pages serving `INDEX.md` (Settings → Pages); optional deposit in Zenodo.

### 7. Release (only on the user's go-ahead)
Use calendar versions: `v2026.11.0` (year.month.n). Per release:
1. Add a `CHANGELOG.md` entry: questions resolved or stalled, grade changes, corrections.
2. Release only what is reviewed: every `proven` fact has `review.md` `verdict: pass` (validator enforces it). Unreviewed `probable`
   facts may ship but are labeled in the grade column.
3. Commit on a branch, open a PR, merge after review. Then, with the user's explicit OK:
   ```bash
   git tag v2026.11.0 && git push origin v2026.11.0     # release.yml builds and attaches exports
   ```
4. **DOI:** the user enables the repo at zenodo.org (GitHub integration, one time). Each GitHub release then gets a DOI; add the DOI badge
   and `doi:` in `CITATION.cff` after the first release.
5. Share where researchers look (suggest, never post for the user): a genealogical society or journal, WikiTree or FamilySearch Family
   Tree with the citations, regional mailing lists, and Wikidata for notable people.

## Quality bar (what a reviewing academic checks)
- The question, scope, and period are clear in the first screen of the README.
- Methods are reproducible: someone can see what was searched, including negative searches, and why.
- Every claim has a citation, a grade, and a visible review status.
- Limits are stated (where evidence ends; the era ceiling; which lines are `tradition`).
- Data are in open formats with a stated license; the repo says how to cite it and how to report corrections.
- Nothing in the repo harms a living person.

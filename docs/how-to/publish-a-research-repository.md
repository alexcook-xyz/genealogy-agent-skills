# How to publish a research repository

**Audience:** a researcher preparing a private research repository to become public, so that other researchers and academics can find, check, and cite it.

## Before anything becomes public
1. **Living people.** Any person who may be living must be removed or made private. The audit reports this with `--github`.
2. **DNA.** No kit numbers, match names, or match lists anywhere in the repository, including its history.
3. **Images.** Keep only images you may redistribute. Licensed images stay out of the repository.
4. **Decide visibility yourself.** The tools never change it.

## Steps
1. Run the audit and fix every error:
   ```bash
   python3 tools/repo_audit.py . --github
   ```
2. Run `/research-publish` for the citable release: community files, exports (GEDCOM 7, CSV, CSL-JSON), the finding aid, and the release checklist.
3. Enable the GitHub settings the audit lists: a description and topics, branch protection on `main` requiring the validation check, private vulnerability reporting,
   and Discussions.
4. Enable the Zenodo integration once, so each release receives a DOI. Add the DOI to `CITATION.cff` and the README after the first release.
5. Tag a release (`vYYYY.MM.n`) when the user approves. The release workflow attaches the exports.

## After it is public
Run the audit monthly; it can run on a schedule. Answer issues and pull requests in plain language, and update the changelog with each change.

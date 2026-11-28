# Tools

Copies of the checking scripts, so that CI and a research repository can run them without the skills being installed. The skills' own copies are the source; keep these in step with them
(a CI check in a later release will enforce it).

| Script | Checks |
|---|---|
| `validate.py` | Research data: frontmatter, IDs, citations, grades, links, privacy |
| `build_publication.py` | Exports and release readiness |
| `pipeline_check.py` | Pipeline gates for one question |
| `repo_audit.py` | Public-facing repository hygiene |

# Agents

The specialist agent definitions used by the research pipeline. Each file sets its model, effort, and tools in its frontmatter.

| Agent | Model / effort | Job |
|---|---|---|
| `records-searcher` | sonnet / medium | Search one record group; create source files; log every search |
| `evidence-analyst` | opus / high | Classify evidence; resolve conflicts; write proofs |
| `adversarial-reviewer` | opus / xhigh, fresh context | Try to break a `proven` claim; writes pass or fail |
| `dna-analyst` | sonnet / medium | Interpret DNA results without exposing matches |
| `repo-clerk` | haiku / low | Mechanical fixes only |

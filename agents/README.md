# Agents

The specialist agent definitions used by the research pipeline. Each file sets its effort and tools in its frontmatter. Agents use the session's model; none chooses one.

| Agent | Effort | Job |
|---|---|---|
| `records-searcher` | medium | Search one record group; create source files; log every search |
| `evidence-analyst` | high | Classify evidence; resolve conflicts; write proofs |
| `adversarial-reviewer` | xhigh, fresh context | Try to break a `proven` claim; writes pass or fail |
| `dna-analyst` | medium | Interpret DNA results without exposing matches |
| `repo-clerk` | low | Mechanical fixes only |

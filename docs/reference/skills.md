# Skill index

| Skill | Purpose | Model (subtask) |
|---|---|---|
| `research-pipeline` | Run one question through gated stages; resume | opus (lead) |
| `gps-research-question` | Orchestrate one question and route agents | opus (lead) |
| `gps-research-plan` | Write the research plan | opus |
| `research-log` | Log every search, including negative results | sonnet |
| `source-citation` | Create a source file with an Evidence Explained citation | sonnet |
| `evidence-classification` | Classify sources, information, and evidence | opus |
| `conflict-resolution` | Resolve conflicting evidence | opus |
| `person-dedupe` | Decide identity and separate same-name people | opus |
| `confidence-grading` | Assign and change grades | opus |
| `proof-argument` | Write the proof statement or argument | opus |
| `paleography-translation` | Transcribe and translate with uncertainty marked | opus |
| `dna-analysis` | Interpret DNA evidence without exposing matches | sonnet |
| `era-modern`, `era-early-modern`, `era-medieval`, `era-ancient` | Record types and evidence limits by era | (reference) |
| `muse-prompt` | Linted browser prompts; safe zip ingest | sonnet (write), opus (ingest) |
| `second-opinion` | Gemini second readers through agy | per kind |
| `knowledge-capture` | Reusable lessons to a reviewed skills PR | sonnet |
| `research-repo-init` | Set up a research repository | sonnet |
| `repo-schema-validate` | Validate research data | (script) |
| `research-publish` | Citable release and exports | opus |
| `repo-maintenance` | Public-facing repository audit and comments | sonnet (haiku for mechanical work) |

Agents: `records-searcher` (sonnet, medium), `evidence-analyst` (opus, high), `adversarial-reviewer` (opus, xhigh, fresh context), `dna-analyst` (sonnet, medium), `repo-clerk` (haiku, low).

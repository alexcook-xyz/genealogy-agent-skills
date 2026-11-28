# Confidence grades

| Grade | Meaning | What it requires |
|---|---|---|
| `proven` | Meets all five GPS elements | Reasonably exhaustive search logged; sources cited; evidence classified; conflicts resolved; a written proof; an independent review with verdict `pass` |
| `probable` | Evidence points one way; no unresolved conflict | Credible evidence; search not yet exhaustive or not yet reviewed |
| `possible` | Some evidence; alternatives open | At least one source |
| `tradition` | Family story, unsourced pedigree, or legend | Nothing required; always labeled |
| `disproven` | Contradicted by evidence | Kept, with the contradicting source, so it is not re-added |

Evidence values: `direct`, `indirect`, `negative`. A line is only as strong as its weakest link. Unverified text from a browser agent or a model cannot support `proven`.
Enforced by `validate.py` and `pipeline_check.py`; see [GATES.md](../../skills/research-pipeline/GATES.md).

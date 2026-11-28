---
name: confidence-grading
description: Assign or change confidence grades (proven, probable, possible, tradition, disproven) on genealogical facts and person identities. Use whenever a fact is added to a person file or a conclusion changes.
---

# Confidence Grading

Grades are defined in CONVENTIONS.md. This skill decides which one applies.

| Grade | All of these must be true |
|---|---|
| `proven` | Reasonably exhaustive search logged; sources cited; evidence classified; conflicts resolved; `proof.md` written; `review.md` verdict `pass`. |
| `probable` | Credible evidence supports it; no unresolved conflict that bears on it; may lack exhaustive search or review. |
| `possible` | Some evidence; reasonable alternatives remain open. |
| `tradition` | Only family story, unsourced published pedigree, online tree, heraldic visitation for early generations, or mythic/legendary genealogy. |
| `disproven` | Evidence contradicts it. Keep the row and cite the contradicting source. |

## Rules
- Grade each fact separately. A person can have a proven birth and a possible father.
- A relationship (parent, spouse) is graded on the link, not the people.
- Downgrades take effect immediately. Upgrades to `proven` only through the orchestrator after review.
- Inherited confidence: nothing derived from a `possible` link can be above `possible`. A line is as strong
  as its weakest link. When you report a pedigree, report the weakest link.
- Era ceiling: see the era skill. Some claims cannot be above `tradition` regardless of how often they are repeated.

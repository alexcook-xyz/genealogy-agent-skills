---
name: proof-argument
description: Write a GPS proof statement, proof summary, or proof argument for a genealogical conclusion. Use when a question's evidence is analyzed and conflicts are resolved, before adversarial review.
---

# Proof Argument

Write `questions/Q-<n>/proof.md`. Choose the form the evidence needs:

| Form | Use when | Length |
|---|---|---|
| Proof statement | Direct evidence, no conflicts | A sentence or two with citations |
| Proof summary | Several items of evidence, no significant conflicts | A list with citations |
| Proof argument | Indirect evidence, conflicts, or same-name problems | A narrative essay with footnote-style citations |

## Template

```markdown
---
question: Q-<n>
status: in-progress
conclusion_confidence: proven | probable | possible
---
# Proof: <conclusion as a single sentence>

## Question
## Conclusion
## Research scope
<What was searched (summary of log.md) and why the search is reasonably exhaustive. List the gaps that cannot be closed and why they do not change the answer.>
## Evidence
<Statement / summary / argument. Every assertion carries [[S-...]].>
## Conflicts and how they were resolved
<Point to analysis.md C<k> entries.>
## Alternatives rejected
<Each hypothesis from plan.md that was rejected, with the evidence against it.>
## Limits
<What would overturn this conclusion.>
```

## Rules
- Write for a skeptical reader who has none of your context.
- Give full reasoning, not a summary. For each conclusion, state the evidence it rests on, the inference drawn, and why the alternatives were rejected. Do not shorten this for brevity; the output style does not apply to proof text.
- Distinguish evidence from inference in every paragraph ("The deed names... From this it follows that...").
- If you cannot write "Research scope" honestly, the search is not exhaustive. Grade `probable` at most.
- After writing, the orchestrator sends it to `adversarial-reviewer`. Do not review your own proof.

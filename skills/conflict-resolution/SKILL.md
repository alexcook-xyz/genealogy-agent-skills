---
name: conflict-resolution
description: Resolve conflicting genealogical evidence (different dates, names, parents, places) with a written, reasoned argument. Use when two or more sources disagree on a fact relevant to the research question.
---

# Conflict Resolution

Add a `## Conflicts` section to `questions/Q-<n>/analysis.md`, one subsection per conflict.

## For each conflict

```markdown
### C<k>: <short description, e.g., "Birth year: 1790 vs 1794">
| Claim | Source | Source class | Info class | Informant | Recorded when |
|---|---|---|---|---|---|

**Are these the same person?** <yes, with reasons / no → this is an identity problem, use person-dedupe>
**Explanations considered:** <clerk error, informant error, age rounding, calendar change, name change,
remarriage, two people of the same name, deliberate falsification (age to enlist, marry, or claim a pension)>
**Resolution:** <which claim is preferred and why> | unresolved
**Effect on the conclusion:** <none / lowers confidence to X / blocks proof>
```

## Rules
- Give full reasoning for each resolution: the competing sources, why one is preferred, and what would change the decision. Do not shorten this for brevity.
- Never ignore a conflict. An unresolved conflict that bears on the question blocks `proven`.
- Prefer by reasoning, not by counting. Five derivatives of one wrong record are one wrong record.
- Check calendar issues before calling a date wrong: Julian/Gregorian change, the old English year
  starting 25 March (double dating such as 10 Feb 1731/2), regnal years, Quaker month numbering.
- Check for two people of the same name before deciding one source is wrong.
- Say what new record would settle an unresolved conflict, and add it to the plan.

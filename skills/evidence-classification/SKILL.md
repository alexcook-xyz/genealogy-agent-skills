---
name: evidence-classification
description: Classify each source, piece of information, and item of evidence for a genealogical question (original/derivative/authored, primary/secondary/undetermined, direct/indirect/negative) and correlate them. Use when writing questions/Q-n/analysis.md.
---

# Evidence Classification and Correlation

Write `questions/Q-<n>/analysis.md`. Classify against the **research question**, not in the abstract:
the same record can give direct evidence for one question and indirect for another.

## Three axes

| Axis | Values | Test |
|---|---|---|
| Source | original / derivative / authored | Is this the first recording of the information? |
| Information | primary / secondary / undetermined | Did the informant witness the event, close to the time? Undetermined if the informant is unknown (common in census). |
| Evidence | direct / indirect / negative | Direct answers the question by itself. Indirect answers only when combined with other evidence. Negative is meaningful absence where presence was expected (e.g., not on a tax list he should be on). |

A death certificate is an original source with primary information for death and usually secondary
information for birth and parents.

## Analysis table

```markdown
| Source | Source class | Item of information | Informant | Info class | Evidence for Q | Weight & reasons |
|---|---|---|---|---|---|---|
```

## Correlation
After the table:
1. **Timeline.** Every dated item for the subject in order. Look for impossible ages, places, and overlaps.
2. **Agreements.** Independent sources that agree. Check that they are really independent (two indexes of
   one register are one source).
3. **Conflicts.** List each one and hand it to skill `conflict-resolution`.
4. **Identity.** Confirm every record is the same person (skill `person-dedupe`) before you combine it.
5. **What the evidence supports.** One paragraph, with the confidence grade you propose.

## Weighting heuristics
- Original + primary + made near the event beats everything else, but can still be wrong.
- Indexes and transcriptions are pointers. Check the image.
- Authored works (published genealogies, online trees) are hypotheses, never evidence. Use their citations, not their conclusions.
- Ages in censuses drift; birth years from them are ranges (±2 years or more).

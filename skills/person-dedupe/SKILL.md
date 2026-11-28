---
name: person-dedupe
description: Decide whether records or person files refer to the same individual, separate same-name people, and merge person files safely. Use before combining records about a person, when two people share a name in one area, or when merging duplicate P- files.
---

# Identity and Same-Name Separation

Most genealogical errors are identity errors: two people merged into one, or one split into two.

## Identity test
Records refer to the same person only when enough *independent* identifiers agree and none conflict:
- Name (allow spelling variation), age/birth range, place, and timeline continuity.
- Spouse, children, parents, and siblings.
- Occupation, status (Jr./Sr., militia rank, "planter", "esquire"), and land (same tract, same neighbors, same watercourse).
- FAN: witnesses, sureties, neighbors, appraisers, chain carriers, and godparents who recur.
- Signature or mark.

A name and an area are never enough.

## Same-name separation
When several people share a name:
1. Build a table: every record with that name in the area and period, one row each.
2. Cluster rows by land, spouse, associates, and age. Tax lists year by year are the best tool
   (when two men are taxed in the same year, there are at least two).
3. Name the clusters ("John Cook of Sandy Creek", "John Cook the elder") and create one `P-` file per cluster.
4. Watch for Sr./Jr. meaning "older/younger of the same name in the community", not father and son.

## Merging person files
1. Write the identity argument in the question's `analysis.md`.
2. Keep the older ID. Move every fact and source to it.
3. In the other file set `merged_into: P-...` and leave a one-line body pointing to the argument. Do not delete it.
4. Update every `[[P-...]]` link (the `repo-clerk` agent can do this).

## Splitting
If a person file turns out to hold two people, create the new `P-` file, move the facts that belong to it, and
record the evidence in `analysis.md`. Re-check parents and children links on both.

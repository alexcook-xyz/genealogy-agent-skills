---
name: research-log
description: Append structured entries to a genealogy research log, including searches that found nothing. Use every time a record set, index, database, or archive is searched.
---

# Research Log

Append to `questions/Q-<n>/log.md`. Never edit or delete earlier entries; add a
correction entry instead. A search that is not logged did not happen.

## Entry format

```markdown
### <YYYY-MM-DD> — <repository>: <collection>
- **Searcher:** <agent or person>
- **Goal:** <what this search was meant to find; plan row #>
- **Search terms:** <names, spelling variants, date range, place, wildcards>
- **Coverage:** <years/volumes/pages actually covered; gaps in the collection>
- **Result:** found | nothing found | partial | inaccessible
- **Findings:** <one line per hit, with [[S-...]] for each source file created>
- **Index or original:** <did you see the image of the original?>
- **Leads (not evidence):** <hints, member trees, or suggested records seen, with what each claims; or "none">. Never cite a lead; find the underlying record.
- **Next:** <follow-up searches this suggests>
```

## Rules
- Log negative results with the same detail as positive ones. "Nothing found" means nothing
  in the coverage you list, not nothing anywhere.
- List every spelling variant tried. Old records spell phonetically (Cook, Cooke, Koch, Cocke).
- If you saw only an index or transcription, say so; the plan must then include viewing the original.
- Create a `sources/S-*.md` file for every hit you might cite (skill `source-citation`).
- Write coverage gaps precisely ("Deed Book 12 missing on FamilySearch film 32,xxx").

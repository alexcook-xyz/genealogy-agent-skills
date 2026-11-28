---
name: source-citation
description: Create a source file with a full Evidence Explained style citation, classification, and transcription. Use whenever a record is found that may be cited.
---

# Source Citation

Create `sources/S-<slug>.md` per CONVENTIONS.md. One file per distinct item (one page,
one record, one image). A slug is lowercase words with hyphens: what, where, when, page.

## Citation layers (Evidence Explained)

Cite what you **used**, not the original you did not see. Online images get layered citations:

1. **Layer 1 — the record itself:** jurisdiction, record title, volume/page, entry, date.
2. **Layer 2 — the image or database:** website or film, collection title, URL, accessed date.
3. **Layer 3 — the source of the source:** the original repository, film number, or archival series.

Patterns:

- **Census (image):** 1850 U.S. census, Pittsylvania County, Virginia, population schedule, Southern District,
  p. 123 (stamped), dwelling 45, family 47, John Cook; image, *FamilySearch* (https://...: accessed 27 Nov 2026);
  citing NARA microfilm publication M432, roll 970.
- **Deed:** Pittsylvania County, Virginia, Deed Book 33: 101, William Cook to John Cook, 4 March 1831;
  County Court Clerk's Office, Chatham; image, *FamilySearch*, film ..., image 64.
- **Will/probate:** <County>, <State>, Will Book <vol>: <page>, will of <name>, written <date>, proved <date>; ...
- **Parish register:** <Parish>, <County>, <Country>, Parish Register <years>, baptism of <name>, <date>; <archive>, <ref>.
- **Newspaper:** "<headline>," *<Paper>* (<City>), <date>, p. <n>, col. <n>; <database> (URL: accessed date).
- **Book / compiled genealogy:** Author, *Title* (Place: Publisher, year), page. Mark `source_class: authored`.
- **Oral:** <Informant> (<relationship>, born <year>), interview by <name>, <date>; notes held by <who>.
- **DNA:** summarize only. No match name or kit ID. "AncestryDNA match, 212 cM across 9 segments, tester descends
  from <ancestor> (tree verified by researcher), viewed <date>."

## Classification fields
- `source_class`: `original` (first recording, e.g., the clerk's deed book), `derivative` (copy, abstract,
  index, transcription, database), `authored` (a writer's synthesis: books, articles, online trees).
- Note the informant for each piece of information in the body: who supplied it, and were they in a position to know.

## Body sections
```markdown
## Citation
<full citation>

## Transcription
<verbatim; keep original spelling; [illegible], [?] for uncertain readings; [sic] sparingly>

## Notes
<informant, date the record was made vs. event date, condition, abstractor if derivative>
```

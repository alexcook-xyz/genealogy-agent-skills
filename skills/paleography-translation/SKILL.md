---
name: paleography-translation
description: Transcribe and translate old handwriting and foreign or Latin records accurately, marking uncertainty. Use when reading manuscript images (deeds, wills, parish registers, court records) or records in Latin, German, French, Spanish, Dutch, or other languages.
---

# Paleography and Translation

## Transcription rules
- Verbatim first. Keep original spelling, capitalization, and line breaks. Expand abbreviations only in a
  separate normalized version, marking expansions with brackets: `Wm` → `W[illia]m`.
- Mark uncertainty: `[illegible]`, `[word?]`, `[2 words illegible]`, `[torn]`. Never guess silently.
- Record the folio or page, the entry number, marginal notes, clerk endorsements, and recording dates
  (a deed is often recorded months after it was signed).
- Names: transcribe exactly as written. Note alternative readings of ambiguous letters.
- Make a translation a separate section; never replace the transcription.

## Common letter traps (English secretary and early round hand)
- Long s (ſ) looks like f; `ff` at the start of a word is a capital F.
- `e` in secretary hand can look like `o` or a backwards `c`; `h` drops below the line; `c` and `t` are easily confused.
- `u`/`v` and `i`/`j` were interchangeable; `y` stands for `th` (`ye` = "the", `yt` = "that").
- Superscript letters mark contractions: `wch` = which, `sd` = said, `decd` = deceased.
- Roman numerals with a final `j` (`iij` = 3). Currency `£ s d`.

## Latin parish and legal formulae
`baptizatus/a` baptized, `natus/a` born, `sepultus/a` buried, `obiit` died, `filius/filia` son/daughter,
`legitimus/a` legitimate, `uxor` wife, `vidua` widow, `patrini` godparents, `quondam` the late,
`hujus parochiae` of this parish, `anno domini` in the year of our Lord. Names are declined:
`Johannes / Johannis / Johanni` are all John.

## German (Kurrent/Sütterlin)
Know the different `e` (looks like `n`), `h`, `s` forms. Key terms: `getauft` baptized, `geboren` born,
`gestorben` died, `begraben` buried, `ehelich` legitimate, `Pate` godparent, `Witwe` widow.

## Output
Write the transcription into the source file's `## Transcription`, and add `## Translation` when needed.
State your confidence for each difficult name. If you are below high confidence on a name the
conclusion depends on, say so; the orchestrator will send it to a second reader.

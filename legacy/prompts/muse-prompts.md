# Targeted Muse Browser Agent Prompts for Genealogical Archives

> For new retrievals, use the `muse-prompt` skill. It writes a request with the standard safety rules, an exact route, a fixed reply
> format, and a linter check, and it ingests Muse's reply into the research repo. The prompts below are older, unlinted patterns.

Use these copy-and-paste prompts when instructing Muse (or any browser-enabled AI agent) to navigate complex digital archives, handle logins, or extract unindexed courthouse records.

---

### Prompt 1: Locked Courthouse Microfilms (FamilySearch)

```text
You are a Virginia Colonial Court Records Paleographer.
Task: Inspect FamilySearch microfilm records for [COUNTY, e.g., Spotsylvania / Prince Edward / Orange].
Target: Look for any occurrences of the surname COOK / COOKE (specifically [GIVEN NAME, e.g., George Cook]).

1. Navigate to FamilySearch catalog entry for [COUNTY] court records, specifically Order Books or Deed Books for [YEAR RANGE].
2. If full-text OCR search fails on cursive handwriting, visually inspect the volume index under letter 'C' and browse the session minutes.
3. Transcribe every exact minute entry, case heading, date, and folio/page number.
4. Note whether any wife, neighbor, or security is named.
5. Capture full-resolution frame screenshots/scans and output exact citations (DGS number, Item number, Image/Frame number).
```

---

### Prompt 2: Headright & Importation Proofs

```text
You are a Colonial American Immigration Specialist.
Task: Audit colonial County Order Books for headright and importation oaths.
Target: Find the importation oath for [NAME, e.g., George Cook] in [COUNTY, e.g., Orange County OB 5].

1. Locate the court session minutes for [YEAR, e.g., 1749–1750].
2. Identify the court entry where the person proved their importation into the colony.
3. Transcribe the court order verbatim. Specifically determine:
   - Port or sovereign nation of departure (e.g., 'Great Britain', 'Ireland', or 'Germany').
   - Whether any family members or servants were imported with them.
   - Whether the 50-acre headright was assigned to another individual in open court.
4. Report the exact page number, presiding justices, and date of the court session.
```

---

### Prompt 3: Library of Virginia Chancery Database (CRI)

```text
You are a Colonial Virginia Chancery Records Specialist.
Task: Navigate the Library of Virginia Chancery Records Index (CRI) at https://www.lva.virginia.gov/chancery/.
Target: Case [CFN NUMBER, e.g., 137-1750-005, George Cook v. William Hunter].

1. Open the case detail viewer and scan all available document images.
2. Read the Bill of Complaint, Answer, depositions, and final decree.
3. Extract:
   - County of residence recited in the preamble (e.g., 'George Cook in Spotsylvania').
   - Subject matter of the dispute (e.g., debt, land boundaries, enslaved persons, or merchant goods).
   - Names of all deponents, arbitrators, and merchants involved.
4. Confirm whether any land, wives, or family relationships are stated.
```

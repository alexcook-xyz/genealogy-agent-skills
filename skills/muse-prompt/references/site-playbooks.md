# Site Playbooks for Muse Requests

Use the section for the site named in the request. Routes and labels change and some details below may be out of date; the prompt always
tells Muse to use the nearest equivalent control and to say which it used. Treat each playbook as guidance, verify it on first use, and record what
you learn with `knowledge-capture`.

Every playbook ends with a **Do not touch** list. Copy it into the request as one extra rule 14: `14. Do not use, open, or click any of these: <list>.`

Common to every site:
- Read-only, user already signed in, no purchases, no tree changes (RULES 1 to 13 cover this; every request also runs 2 or 3 agents in parallel tabs and returns one zip).
- Ask for the **image**, not only the index entry. Indexes are derivative and often wrong.
- Ask Muse to copy the site's own citation block where the site has one.
- Ask for the search terms and number of results of every search, including empty ones, for the research log.
- Ask Muse to hide its account name, avatar, and tree names in screenshots (the template does).
- Images and screenshots from licensed sites stay in `inbox/` and are never committed to any repo, private ones included. Muse returns them in one zip, unpacked by `ingest_zip.py`.

---

## FamilySearch (familysearch.org)
**Holds:** indexed records, full-text search of handwritten records (many US deed, probate, and court books), the Catalog of
microfilmed and digitized collections, and images.

**Routes**
- *Indexed record search:* Search → Records. Use the collection filter and exact-match toggles.
- *Full-text search:* Search → Full-Text. Good for surnames inside cursive books. Results show a text snippet produced by handwriting
  recognition, which is often wrong; open the image and read the actual page.
- *Catalog browse (best for a known volume and page):* Search → Catalog → Place. Place names are hierarchical from the country down
  (for example "United States, Virginia, Pittsylvania"); type the county name and choose the right entry. Then pick the topic (Land and
  property, Probate records, Court records, Vital records), pick the item by title and date range, and open its digital film
  ("view images online" or a camera icon, sometimes labelled with the film or DGS number). Page by image number.
- *Direct record:* URLs of the form `https://www.familysearch.org/ark:/61903/...` identify one record or image. Record the ark in the citation.

**Capture:** collection title; ark URL; film or DGS number and item number; image number; the index fields; the page number printed on the
book page versus the image number (they differ); the citation text the site offers for the record.

**Gotchas**
- Some images are restricted (a lock icon, or "view at a family history center or affiliate library"). Report restricted; do not work around it.
- Indexes show interpretations; the image is the evidence. Ask for both and for the differences.
- Family Tree person pages (familysearch.org/tree/..., and the public copies at ancestors.familysearch.org) are user-edited. Never cite them as evidence and never change them.
- Whether an image can be downloaded or printed is set per collection. Do not assume it; keep `Download images: no` (screenshots only, still returned in the zip) unless the user wants the images saved and the viewer offers it.

**Do not touch:** Family Tree pages; Attach, Add to Source Box, or Add to tree on any record; Print, Share, or Memories.

---

## Ancestry (ancestry.com)
**Holds:** indexed collections (census, vital, immigration, military, directories), many with images; member trees; hints; DNA.

**Routes**
- *Collection search:* Search → All Collections, then narrow with the collection filter or the search URL for one collection
  (`https://www.ancestry.com/search/collections/<database ID>/`). Use Exact match and Restrict to filters for place and year.
- *Record page:* shows an index table, a "Source Information" block, and a link to view the image. Always open the image.
- *Card catalog:* Search → Card Catalog finds a collection's title, coverage, and database ID.

**Capture:** collection title and database ID; record ID from the URL; the entire index table; the Source Information text word for word;
the image page number and the printed page number; the enumerator's or clerk's name if shown.

**Gotchas**
- Member trees and hints are leads. Report them only under LEADS.
- A paywall prompt for another collection: stop and report. Do not upgrade.
- **Terms.** Ancestry's terms restrict automated access (check the current wording). Muse is an automated agent working in the user's account, so
  this carries a risk to the account that the user must accept (`terms_risk_accepted: true`). A page-view cap, human pacing, and named records
  reduce the footprint but do not make the access compliant. Every request runs two or three agents in parallel tabs, which raises the risk; the user accepts it knowingly.
- Image use is subject to Ancestry's terms. Keep images in `inbox/`.

**Do not touch:** Save to tree, Attach, Add to tree, Accept or Ignore on hints; Messages; any DNA, match, or shared-match page;
Save to Shoebox or any save feature; any setting or subscription page.

---

## Find a Grave (findagrave.com)
**Holds:** memorial pages with contributor-entered dates, family links, bios, and photographs of markers; cemetery pages.

**Routes**
- *Known memorial:* `https://www.findagrave.com/memorial/<memorial ID>/<name>`. The numeric memorial ID is the stable identifier.
- *Search:* Search → Find a Grave Memorials; filter by name (use "Include maiden names" and "Include nicknames" where shown), birth and death years,
  and location (cemetery, county, state). Cemetery pages are `findagrave.com/cemetery/<cemetery ID>`.

**Capture:** memorial ID and URL; name as shown; birth and death dates and places as shown; burial place and plot; the inscription if transcribed on
the page; the bio text; linked family members (names and memorial IDs, only for people who are deceased); the contributor lines shown; and for each marker
photograph, who added it, when, and the inscription as read from the photograph itself. Find a Grave pages have no citation block; ask for the
contributor lines instead.

**Gotchas**
- A memorial page is **authored, contributor-entered** content: secondary information at best. The marker photograph can be an original source for the
  inscription; the page's family links and bio are not evidence of relationships.
- Photos belong to their contributors. Screenshots stay in `inbox/`.
- Multiple memorials for one person (duplicates) are common; report all that match.
- The inscription typed on the page can differ from the stone; copy the stone-photo text separately.
- Bios and links can name living people ("survived by"). Do not copy them.

**Do not touch:** Suggest edit, Add flowers, Add photo, Add a memorial, Request photo, comments, Follow, Share, and any message function.

---

## Newspapers (Chronicling America, Newspapers.com, NewspaperArchive, GenealogyBank, state digital newspapers)
**Routes**
- *Chronicling America (Library of Congress, free):* search by name, date range, and state, and open the page image; the LCCN, date, edition,
  and sequence number identify the page.
- *Commercial sites:* search by name with date and location filters; open the page image, not just the OCR snippet.

**Capture:** newspaper title, place, date, edition, page, column; the LCCN for Chronicling America; the URL; the article text from the **image**
(OCR snippets contain errors), with `[illegible]` marks; the page image or clipping ID.

**Gotchas**
- OCR search misses names. Give Muse variant spellings and wildcard forms and ask for result counts per variant.
- Report the neighbours in the column when the item is a legal notice or a list (they may be relatives).
- **On subscription sites, Clip, Save, and Print can write to the user's account** (a clipping may be saved and even made public). Muse must not use them.
  Screenshots only.
- Commercial sites' terms restrict automated access; this needs `terms_risk_accepted: true` (see Ancestry).
- Do not copy whole articles from commercial sites; copy the passage that bears on the question.

**Do not touch:** Clip, Save, Print, Download, Share, Email, Add to collection, Add to scrapbook, comments, and any account or subscription page.

---

## NARA, Fold3, and military or pension files
Use `site: nara` for the National Archives Catalog and `site: fold3` for Fold3 (a subscription site: needs `terms_risk_accepted: true`).
**Routes:** the National Archives Catalog (catalog.archives.gov) for descriptions, series, and digitized items; Fold3 for digitized military
collections (login, subscription). For pension files, find the series (for example, the Revolutionary War Pension and Bounty-Land Warrant
Application Files) and the file number.

**Capture:** NARA ID, record group, series title, file number, the digitized-image count and page numbers; every document's date and what it states
about family (marriage date, widow, children, birthplace); witness and affiant names.

**Gotchas:** a pension file has many documents; request a page-by-page list before asking for transcriptions. Fold3 images are not redistributable and
Fold3 is a subscription site (see Ancestry on terms). The 1973 National Personnel Records Center fire destroyed a large share of 20th-century Army
(about 1912 to 1960) and Air Force (about 1947 to 1964) personnel files; it did not affect Revolutionary War pension files. Report "not found" with the
series searched.

**Do not touch:** Save, Add to collection, Download all, Print, comments, and any account or subscription page.

---

## State and county archives, recorders, and court indexes (e.g., Library of Virginia chancery index)
**Routes:** use the archive's own index first (for Virginia chancery, the Chancery Records Index at lva.virginia.gov), open the case record, and view
each document image.

**Capture:** the archive's case or file ID, county or court, date, parties, subject, and each document's type and date; names of deponents and others;
any land, enslaved persons, wives, or heirs named; the archive's preferred citation if shown.

**Gotchas:** index descriptions are summaries (derivative). Ask for the documents themselves. Jurisdictions change: a record may be filed under a parent county.

**Do not touch:** any order, request, or account function (record orders, copy requests, accounts).

---

## Books and compiled works (Internet Archive, HathiTrust, Google Books, local libraries)
**Routes:** search the title or phrase, open **full view** items only, and go to the page.

**Capture:** title, author, publisher, place, year, volume, page numbers; the exact passage; the **footnote or source the author cites** for that passage
(this is what you need); the permanent URL or identifier (for example, the archive.org identifier).

**Gotchas:** a compiled genealogy or local history is an authored source. A published abstract, transcription, or inscription volume is derivative.
Use a compiled work's citations to find the underlying records, not its conclusions. Do not retrieve snippet-view or search-only items beyond what the
site shows to any reader.

**Do not touch:** Borrow, Add to library, account sign-ups, downloads of whole volumes.

---

## Other trees and aggregators (MyHeritage, Geneanet, WikiTree, WeRelate, Ancestry member trees)
Leads only. If requested, have Muse report **what a tree claims and which sources it cites**, under LEADS; never as findings. Skip any profile of a living person.

**Do not touch:** Smart Matches, Record Matches, Confirm, Add to tree, Contact, Message, Follow, Edit, and any DNA page.

---

## DNA sites
**Do not use Muse.** Match lists and kit pages contain other people's names and are private. The user exports their own data manually; the `dna-analyst`
works from the export (skill `dna-analysis`).

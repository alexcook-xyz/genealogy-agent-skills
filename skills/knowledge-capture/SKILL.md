---
name: knowledge-capture
description: After a research question, extract reusable lessons (archive quirks, record coverage, jurisdiction changes, search methods, traps) into the genealogy skills repo through a reviewed pull request. Use at the end of every research question and whenever a new region or record type is learned.
---

# Knowledge Capture

Turns what one question taught into knowledge every later question can use.

## Where things go

| Kind of knowledge | Goes to | Visibility |
|---|---|---|
| Facts about specific people, their sources, proofs | The **research repo** | Private if any living person is in it |
| Reusable method, record, or archive knowledge, with no personal data | The **skills repo** (`genealogy-agent-skills`) | Public is fine |

Test before you capture: *"Would this help someone researching a different family?"* If not, it stays in the research repo.
Never put in the skills repo: names of living people, DNA match identities or kit numbers, private family stories,
or anything copied from a paywalled or copyrighted source beyond a short fact and a pointer to it.

## Where it lives in the skills repo

Keep `SKILL.md` files short. Put captured detail in a reference file next to the skill, and link to it from the skill:

- `skills/era-*/references/<topic>.md`: era-wide knowledge.
- `skills/region-<country-or-state>/SKILL.md` and `references/<county-or-topic>.md`: jurisdiction knowledge.
  Create a region skill from `templates/region-skill.md` when a region has no skill yet.
- `skills/<process-skill>/references/`: improvements to a method (a better search tactic, a new citation pattern).

## Procedure

1. **Review the question.** Read `questions/Q-<n>/log.md`, `analysis.md`, and `review.md`. List candidate lessons:
   - A record set's real coverage, gaps, losses, indexing errors, or access route
   - A jurisdiction or boundary change that changed where records sit
   - A naming, calendar, handwriting, or terminology pattern
   - A trap (fabricated pedigree, misleading index, common same-name pair) — in general form
   - A search tactic that worked or wasted time
   - A reviewer finding that revealed a skill gap (a step a skill should have forced)
2. **Filter.** Drop anything person-specific, unverified, or already in the skills repo. Search first:
   `grep -ri "<keyword>" <skills-repo>/skills`. Update an existing entry rather than adding a duplicate.
3. **Write each entry** in this form, appended to the right reference file:

   ```markdown
   ### <short title>
   - **Applies to:** <place, period, record type>
   - **Lesson:** <one to three sentences>
   - **Evidence:** <how it was learned, in general terms; citation or URL of a published source if one exists>
   - **Confidence:** verified | likely | unverified
   - **Added:** <YYYY-MM-DD> from <research repo>#<issue>
   ```
   Entries with `Confidence: unverified` are allowed but must be labeled; agents treat them as leads.
4. **Skill-gap fixes.** If a reviewer finding shows that a process skill missed a step, propose the edit to that
   `SKILL.md`. Never silently change core rules; describe the change in the PR body and let the user decide.
5. **Open a PR to the skills repo.** Get its location from `SKILLS_REPO` in
   `bash <skill-dir>/../research-repo-init/scripts/where.sh` (override with env `GENEALOGY_SKILLS_REPO`).
   If it is empty, ask the user to clone `genealogy-agent-skills` and stop; do not write lessons into the research repo instead.
   Make sure the skills clone has no uncommitted work first (`git status`); if it does, ask. Then:
   ```bash
   cd "$SKILLS_REPO"
   git switch -c knowledge/<region-or-topic>-<yyyymmdd>
   # edit files
   git add -A && git commit -m "knowledge: <what> (from <research repo>#<n>)"
   git push -u origin HEAD
   gh pr create --title "knowledge: <what>" --body "<entries added, source question, any skill-gap edits>"
   ```
   Do not push to `main` and do not merge. The user reviews.
6. **Link back.** Add the PR link to the research PR's "Reusable knowledge captured" section.

## Quality bar
- Short, concrete, and checkable. "Pittsylvania County deed books before 1767 are in Halifax County" beats "records can be hard to find."
- State what you verified yourself versus what you read elsewhere.
- If you are unsure it is true, label it `unverified` or leave it out. Wrong reusable knowledge spreads to every future question.
- Re-run `python3 skills/repo-schema-validate/scripts/validate.py --self-test` if you touched the validator.

## When there is nothing to capture
Say so in one line in the PR body ("Reusable knowledge: none"). Do not invent lessons.

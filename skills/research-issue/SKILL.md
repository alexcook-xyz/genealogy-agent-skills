---
name: research-issue
description: Work on a specific GitHub research issue by automatically launching a /swarm to research, analyze, verify, update repo documentation/citations, and close the issue.
---

# Research Issue Workflow (Swarm-Driven)

Use this skill whenever the user invokes `/research-issue <issue-link-or-number>` (or asks to work on a specific research issue). This skill automates ingesting the GitHub issue, designing a specialized `/swarm`, executing and verifying the deliverables, committing all files, and closing the issue.

---

## Standard Procedure

### 1. Ingest & Parse the GitHub Issue
Given the issue link or number (e.g., `#13` or `https://github.com/alexcook-xyz/helene-rural-displacement-research/issues/13`), extract the issue details using `gh`:

```powershell
gh issue view <issue-number-or-url> --repo alexcook-xyz/helene-rural-displacement-research --json number,title,body,labels,milestone
```

Extract:
- **Issue Number & Title**
- **Type & Area:** Check labels (`type:task`, `type:feature`, `area:lit-review`, `area:data`, `area:policy`, `area:writing`)
- **Acceptance Criteria & Definition of Done**

---

### 2. Automatically Initialize and Brief the Swarm (`/swarm`)
Never do single-agent long work when executing research tasks. Automatically launch a specialized swarm:

1. **Title the Swarm:**
   ```
   swarm{action:"title", title:"Issue #<n>: <issue-title>"}
   ```

2. **Structure the Workers based on the Issue Area:**
   - **For `area:lit-review`:**
     - `finder`: Finds verified primary/peer-reviewed sources, extracts exact quotes, dates, and URLs.
     - `verifier`: Checks URL accessibility, ensures APA 7th metadata completeness, and formats BibTeX entries.
   - **For `area:data`:**
     - `analyst`: Downloads/queries public data (OpenFEMA, HUD, DPI), writes reproducible cleaning/analysis scripts.
     - `verifier`: Verifies calculations, cross-checks denominators/county definitions, and checks data dictionaries.
   - **For `area:policy`:**
     - `policy-coder`: Extracts statutory/regulatory text (e.g., FEMA IAPPG vs. HUD CDBG-DR rules vs. NC-PRB).
     - `verifier`: Validates citations, legal interpretations, and real-world applicability to heirs' property/private infrastructure.
   - **For `area:writing`:**
     - `writer`: Drafts manuscript section incorporating APA 7th in-text citations.
     - `verifier`: Conducts peer-review check against academic standards and citation integrity.

3. **Always Add the Monitor:**
   ```
   swarm{action:"add", name:"monitor", brief:"You are this swarm's stall monitor. Load the swarm_monitor skill and follow it. Post only to break a stall."}
   ```

4. **Write the Swarm Plan:**
   Write `<appData>/brain/<conversation-id>/.system_generated/swarm/plan.json` documenting the goal, tasks, and threads.

---

### 3. Swarm Execution & Quality Gates
Follow the swarm loop:
- Direct workers via `@<name>` on the message board.
- Ensure all empirical claims and citations adhere to:
  - **Citation standard:** APA 7th Edition in `references/bibliography.bib` (citekey format: `author_year_keyword`).
  - **Literature tracking:** Summary notes added to `docs/literature-notes.md`.
  - **Data governance:** Only public aggregates and reproducible scripts committed to `data/` (no PII).

---

### 4. Commit Deliverables & Update Repository
Once the verifier confirms `[done]`:
1. Stage and commit changes to git:
   ```powershell
   git -C C:\Users\alx93781\helene-rural-displacement-research add .
   git -C C:\Users\alx93781\helene-rural-displacement-research commit -m "feat(issue-<n>): <concise description of changes>"
   git -C C:\Users\alx93781\helene-rural-displacement-research push origin main
   ```

---

### 5. Document & Close the GitHub Issue
Post a clear completion summary comment on the GitHub issue, linking the commit and findings, and close the issue:

```powershell
gh issue comment <n> --repo alexcook-xyz/helene-rural-displacement-research --body @"
### Completion Summary for Issue #<n>

**Deliverables Completed:**
- <Bullet points summarizing findings or datasets>

**Repository Updates:**
- Committed to ``main`` in commit \`<commit-hash>\`
- Citations documented in ``references/bibliography.bib``
- Documentation updated in \`docs/\` or \`data/\`

**Verdict:** Complete and Verified
"@

gh issue close <n> --repo alexcook-xyz/helene-rural-displacement-research --comment "Resolved via swarm workflow."
```

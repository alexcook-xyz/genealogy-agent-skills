---
name: pr-create-and-review
description: Open, review, and merge one small pull request per issue with the fixed template, ASD-STE100 review comment, and CI verification.
---

# PR Create and Review

Use this skill to create pull requests, run verification, post ASD-STE100 review comments, verify CI gates, and merge pull requests.

## Procedure

1. Verify local tests and changelog:
```powershell
python -m pytest -q
python tools/changelog_guard.py --base origin/main
```

2. Push the branch to origin:
```powershell
git push -u origin <branch-name>
```

3. Open the pull request with the fixed template:
```powershell
gh pr create --title "<title>" --body "Closes #<issue-number>

## What and why
<one or two sentences>

## Changes
- <bulleted list>

## How tested
- <bulleted list of tests and checks>

## Risks
- Low. <risk explanation>"
```

4. Verify CI status:
```powershell
gh pr checks <pr-number>
```

5. Post ASD-STE100 review comment to the GitHub issue or pull request:
```powershell
gh issue comment <issue-number> --body "### Review Summary for Issue #<issue-number>

**Verdict**: Approve

- <STE100 bullet items under 20 words each>"
```

6. Merge the pull request and clean up:
```powershell
gh pr merge <pr-number> --merge --delete-branch
```

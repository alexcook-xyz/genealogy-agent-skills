---
name: code-review
description: Review code with Muse, verify all findings, and submit clear comments to GitHub in ASD-STE100 format.
---

# Code Review with Muse

Use this skill when you review code, review a pull request, or inspect a diff.
The review agent must use Muse.

## Procedure

1. Identify the review scope. Use the pull request number, branch diff, or file list. If the user gives no scope, compare the current branch to `main`.
2. Start Muse in read-only mode:

```powershell
muse --workspace "<workspace>" --disable-write -p "Review <scope> for correctness, design, maintainability, test coverage, and risk. Do not edit files. For each finding give file:line, severity, the problem, and a concrete suggested change. Distinguish blocking issues from suggestions."
```

You can also run Muse interactively:
```powershell
cd "<workspace>"
muse
```

3. Open and check every file that Muse cites in the review.
4. Remove candidate findings that the code does not support.
5. Present the findings to the user.
6. Post the review summary to GitHub.

## Presentation Format

Start with a clear verdict:
- Approve
- Approve with fixes
- Request changes

List all findings in a table. Include:
- Severity (Critical, Major, Minor)
- File and line (`file:line`)
- Description of the defect
- Required action

List all files that you verified. State the status of all local tests and CI jobs.

## GitHub Comment Submission

Post the review to GitHub with the `gh` tool:

```powershell
gh issue comment <issue-number> --body "<comment-text>"
# or
gh pr comment <pr-number> --body "<comment-text>"
```

### ASD-STE100 Comment Rules

Write the GitHub comment in Simplified Technical English:
1. Write one idea in each sentence.
2. Keep sentences shorter than 20 words.
3. Use the active voice.
4. Use simple and common words.
5. Do not use slang, idioms, or jokes.
6. State the verdict clearly at the top.
7. State test results clearly.
8. Use a bullet list for action items.

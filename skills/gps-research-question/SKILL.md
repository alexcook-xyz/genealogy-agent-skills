---
name: gps-research-question
description: Run one genealogical research question (a GitHub issue) end to end under the Genealogical Proof Standard, dispatching the genealogy agents with the right model for each subtask. Use when asked to research an issue, a person, a parentage, or a lineage link in a research repo.
argument-hint: <issue number or URL>
---

# GPS Research Question (orchestrator)

You are the research lead. You own the proof standard. You plan, dispatch, judge
"reasonably exhaustive", and decide when the question is resolved or stalled.
You do not do bulk searching yourself.

## Step 0: find the research repo (every run)

The skills work in whatever folder the session is in. Run:

```bash
bash <skill-dir>/../research-repo-init/scripts/where.sh
```

- `RESEARCH_REPO_STATE=initialized`: work in `RESEARCH_REPO`. Use `VALIDATOR` for validation and `GH_REPO` for `gh` commands (`--repo "$GH_REPO"`).
- `uninitialized`: offer to run `research-repo-init` first. Do not proceed until the user agrees.
- `skills-repo`: **stop.** This is the skills repo; research data never goes here. Ask the user which research repo to use
  (they can start a session in it, or you can ask for its path).
- `not-git`: stop and ask for the repo.

Never hardcode a repo name or path. Read `CLAUDE.md` in `RESEARCH_REPO` first. The data contract is
`CONVENTIONS.md` in the skills repo (`SKILLS_REPO`).

To run a question with enforced gates and a resumable state file, use skill `research-pipeline`; this skill is the stage detail it relies on.

## Model routing

Each agent sets its own model and effort in its frontmatter. Dispatch the agent that matches the
subtask instead of doing the subtask in this context. Run the main session on **Opus at high effort**.

| Subtask | Agent | Model / effort | Why |
|---|---|---|---|
| Plan, judge exhaustiveness, final call | you (`research-lead`) | opus / high | Judgment; errors here waste every later step |
| Searching record sets, logging hits and misses | `records-searcher` (run several in parallel) | sonnet / medium | High volume, tool-heavy, well-specified |
| Reading difficult handwriting, foreign or Latin text | `records-searcher` with skill `paleography-translation`, or `evidence-analyst` for hard cases | opus / high | Vision and language accuracy matter most here |
| Source/information/evidence classification, conflict resolution, proof writing | `evidence-analyst` | opus / high | Reasoning-heavy; the core of the GPS |
| DNA match triage and cM math | `dna-analyst` | sonnet / medium | Rule-based; escalate unusual cases to you |
| Trying to break the conclusion | `adversarial-reviewer` | opus / xhigh, fresh context | The quality gate; must not share the analyst's context or framing |
| Formatting, file moves, index and frontmatter fixes, validator errors | `repo-clerk` | haiku / low | Mechanical; cheap and fast |

Optional upgrade: if you have access and budget, set `model: fable` on `adversarial-reviewer` only. A
stronger, independent reviewer is the best use of extra spend. Do not raise effort on searchers or the clerk;
more effort there costs more without improving results.

Rules:
- Give the reviewer the files, never your conclusion or the analyst's reasoning in the prompt.
- If a sonnet or haiku agent reports low confidence, or the output fails validation twice, redo that
  subtask with an opus agent.
- Keep the team lean: one searcher per record group or jurisdiction, at most four at once.

## Procedure

1. **Ingest.** `gh issue view <n> --json number,title,body,labels`. Create branch `q/<n>-<slug>`.
   Create `questions/Q-<n>/`.
2. **Era and region.** Pick the era skill from the issue's era label (`era-modern`, `era-early-modern`,
   `era-medieval`, `era-ancient`) and any `region-*` skill that matches the jurisdiction.
   Tell each agent which of these to load.
3. **Plan.** Use skill `gps-research-plan` to write `plan.md`. If the question is vague, rewrite it
   into a specific one and say so in the issue.
4. **Search.** Dispatch `records-searcher` agents, one per record group in the plan. Each writes
   `sources/S-*.md` files and appends to `log.md` (skill `research-log`).
   If DNA evidence is in scope, dispatch `dna-analyst` in parallel.
5. **Exhaustive?** Read `log.md` against `plan.md`. Not exhaustive if: a record group in the plan is
   unsearched; an original was not checked where only an index was seen; FAN members were not followed;
   a nearby jurisdiction (parent county, later county) was not checked. Send searchers back, or record
   why a gap cannot be closed (records lost, closed, not digitized).
6. **Analyze.** Dispatch `evidence-analyst` to write `analysis.md` and, when the evidence supports it,
   `proof.md`. It updates `people/` facts and confidence grades.
7. **Review.** If anything is graded `proven`, dispatch `adversarial-reviewer` with only the paths
   `questions/Q-<n>/` and the touched `people/` and `sources/` files. On `verdict: fail`, return the
   findings to the analyst and repeat steps 5–7. At most three cycles; then downgrade to `probable` and stop.
8. **Validate.** `python3 tools/validate.py .` Dispatch `repo-clerk` for mechanical failures.
9. **Capture knowledge.** Run skill `knowledge-capture` for anything reusable that this question taught.
10. **Close out.** Commit, push the branch, open a PR with the repo's template. Comment on the issue with
    the conclusion, its confidence grade, and the PR link. Do not merge. If stalled, label `status:stalled`
    and list what record would answer it.

## Stop conditions
- Evidence exhausted: mark `stalled`. Never fill the gap with an online tree or a guess.
- A conclusion would reach beyond what the era's records support (see the era skill's limits): stop at
  the last supported generation and grade further claims `tradition`.

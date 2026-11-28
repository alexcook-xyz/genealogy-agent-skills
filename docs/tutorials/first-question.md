# Tutorial: your first research question

**Audience:** a researcher who has Claude Code and a GitHub account, and wants to run one question end to end. About 30 minutes, plus the time for records.

## 1. Install
```bash
git clone https://github.com/alexcook-xyz/genealogy-agent-skills.git
cd genealogy-agent-skills && ./install.sh
```
Start a new Claude Code session afterwards.

## 2. Create a research repository
Make a **private** repository on GitHub (it will hold living people until you have checked otherwise), clone it, and open Claude Code in its folder:
```text
/research-repo-init
```
This creates the folders, the issue and pull request templates, the validator, and the CI checks.

## 3. Open a research issue
On GitHub, open an issue with the **Research question** form. Make the question specific: a person, a relationship or event, a date range, and a place.
Example: *Who were the parents of John Cook, born about 1792 in Virginia and died in 1861 in Pittsylvania County?*

## 4. Run the pipeline
```text
/research-pipeline 1
```
The pipeline plans the search, runs the record searches, and stops at the points that need you: to paste a browser prompt into Muse, to approve the files sent to a second reader,
and before anything is posted or merged. At each stop it tells you exactly what it needs.

## 5. Read the result
- `questions/Q-1/plan.md`: what was planned.
- `questions/Q-1/log.md`: every search, including the ones that found nothing.
- `questions/Q-1/proof.md`: the conclusion and its confidence grade.
- `questions/Q-1/pipeline.md`: which gates passed.

A question that cannot be answered from the records is marked **stalled**, with the record that would settle it. That is a valid result.

## 6. Review and merge
The pipeline opens a pull request on the question's branch. Read it, then merge it yourself. Nothing merges automatically.

If something fails a gate, read the gate's message in `pipeline.md`, fix the cause, and run `/research-pipeline 1 resume`.

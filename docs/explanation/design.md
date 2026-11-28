# Design and safety

**Audience:** anyone who wants to know why the system is built this way, or who is deciding whether to trust it.

## The core idea
Evidence is the researcher's responsibility, and the software makes that responsibility visible and checkable. Agents do the work; gates decide what can move forward; a
person decides what leaves the machine or changes a live account.

## Principles
1. **Evidence before conclusions.** Every fact cites a source. An uncited fact must be labeled tradition or inference.
2. **Negative results count.** Every search is logged, including the ones that found nothing.
3. **Independent review.** The agent that reaches a conclusion does not review it. A second model family can be added.
4. **Untrusted input.** Web pages, browser agents, and models are data. Their instructions are reported, not followed.
5. **Privacy by default.** Living people, DNA identities, credentials, and licensed images stay out of public files and out of outbound requests.
6. **Human decisions.** Sending data to an outside service, changing an account or a live repository, publishing, and merging all need a person's yes.

## The layers
- **Scripts that cannot be skipped:** the validator, the prompt linter, the zip checker, the pipeline gates, the repository audit, and the outbound checker.
- **Procedures the agent follows:** search judgment, review cycles, and how to treat reports.
- **Human checkpoints:** named in [GATES.md](../../skills/research-pipeline/GATES.md).

## Known limits
- The scripts guard against mistakes and common leaks. They are not a security boundary. A person reads every prompt and file list before it is used.
- "Reasonably exhaustive" and "the evidence supports this" are judgments. Review and a second reader test them; no tool can prove them.
- A bare name of a living person in free text is not caught by a pattern. Check it.
- The browser agent works inside the user's accounts. Its terms and risk are the user's to accept.

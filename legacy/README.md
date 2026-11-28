# Legacy material

Early prompts, platform installers, and skills from before the Genealogical Proof Standard (GPS) team. They are kept for reference and history.
**They are not installed by `install.sh`, are not maintained, and are superseded by the skills in [`../skills/`](../skills/).**

| Folder | What it was | Use instead |
|---|---|---|
| [`skills/research-issue/`](skills/research-issue/) | Swarm coordinator written for one project's repository, with absolute Windows paths | [`research-pipeline`](../skills/research-pipeline/) |
| [`skills/pr-create-and-review/`](skills/pr-create-and-review/) | Pull request template and merge pipeline for a different codebase | [`repo-maintenance`](../skills/repo-maintenance/) |
| [`skills/code-review/`](skills/code-review/) | Code review through the Muse CLI | The built-in `/code-review`; [`second-opinion`](../skills/second-opinion/) for research review |
| [`skills/claude-browser/`](skills/claude-browser/) | Browser bridge using a PowerShell script | [`muse-prompt`](../skills/muse-prompt/) |
| [`platforms/`](platforms/) | One-paste installer prompts for Antigravity, Claude, Codex, and Muse personas | [`../install.sh`](../install.sh) and [`agents/`](../agents/) |
| [`prompts/`](prompts/) | Hand-written Muse prompts, with no standard safety rules or reply format | `muse-prompt` (linted, parallel, zipped) |

Anything here may refer to paths, accounts, or repositories that no longer apply. Do not copy it into a new project without reading it first.

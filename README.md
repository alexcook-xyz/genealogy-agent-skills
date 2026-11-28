# Multi-Machine Quick-Start Guide for Genealogy AI Agents

This repository provides everything needed to bootstrap your multi-agent genealogical research environment on a new computer or across different agent platforms (**Antigravity**, **Claude Code**, **OpenAI Codex**, and **Muse**).

---

## 1. Quick Bootstrap on a New Machine

Clone this repository and the primary research repository to your user directory:

```bash
# Clone the skills and agent prompts
git clone https://github.com/alexcook-xyz/genealogy-agent-skills.git

# Clone the Cook lineage research repository
git clone https://github.com/alexcook-xyz/cook-lineage-research.git
```

### Install Global Agent Skills (Antigravity & Claude Code)

Copy the included agent skills into your local agent skills directory:

**Windows PowerShell:**
```powershell
New-Item -ItemType Directory -Force -Path "$HOME\.agents\skills"
Copy-Item -Recurse -Force "$HOME\genealogy-agent-skills\skills\*" "$HOME\.agents\skills\"
```

**macOS / Linux:**
```bash
mkdir -p ~/.agents/skills
cp -r ~/genealogy-agent-skills/skills/* ~/.agents/skills/
```

---

## 2. Included Production Skills

- **[`skills/claude-browser/`](skills/claude-browser/)**: Browser automation and web retrieval bridge delegating headless web inspection, screenshots, and DOM navigation to Chrome DevTools.
- **[`skills/research-issue/`](skills/research-issue/)**: Autonomous `/swarm` coordinator skill designed to claim a GitHub issue, dispatch specialized subagents to primary archives, extract and synthesize evidence, update repo documentation, and close the issue.
- **[`skills/code-review/`](skills/code-review/)**: Verifies findings, cross-checks against the Genealogical Proof Standard (GPS), and outputs reviews in ASD-STE100 technical English.
- **[`skills/pr-create-and-review/`](skills/pr-create-and-review/)**: Pull request creation, validation, and merge pipeline with fixed templates and CI verification.

---

## 3. Platform Prompts & Personas

- **[Antigravity Guide (`platforms/antigravity.md`)](platforms/antigravity.md)**: Native swarm coordination, tool schemas, and local workflow scripts.
- **[Claude Code Guide (`platforms/claude.md`)](platforms/claude.md)**: 5-tier GPS multi-agent personas and `.claude/skills` integration.
- **[OpenAI Codex / ChatGPT Guide (`platforms/codex.md`)](platforms/codex.md)**: Codex Python research pipeline setup.
- **[Muse Guide (`platforms/muse.md`)](platforms/muse.md)**: Muse browser agent setup for FamilySearch, Library of Virginia Chancery, and locked microfilm collections.

---

## 4. Re-usable Prompt Packs for Muse Browser Agents

When dispatching web-capable browser agents (like Muse or Claude Browser) to search locked or JavaScript-heavy record repositories, copy and paste the targeted prompts from [`prompts/muse-prompts.md`](prompts/muse-prompts.md).

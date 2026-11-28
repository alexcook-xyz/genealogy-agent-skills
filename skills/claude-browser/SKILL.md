---
name: claude-browser
description: Delegate web browsing, UI inspection, web testing, and screenshot capture to Claude using Chrome DevTools, returning structured summaries and images back to Antigravity.
---

# Claude Browser Automation

Use this skill when the user asks to browse the web, test a web page, inspect a live UI, or capture screenshots via Claude.

## Overview

This skill delegates browser tasks to Claude Code running headlessly with the `chrome-devtools` MCP server connected to Google Chrome. Claude performs the navigation, DOM interactions, or visual verification, and returns the results and saved images back to Antigravity.

## Procedure

1. **Identify the Task Requirements**:
   - Target URL or web task.
   - Specific interactions needed (clicking, filling forms, reading text, verifying layout).
   - Whether a screenshot is required. If so, define an absolute output path (e.g., in the workspace or `<cwd>\browser_screenshot_<timestamp>.png`).

2. **Execute Claude Headless**:
   Run the task using `claude -p` with permissions skipped:

   ```powershell
   claude -p --dangerously-skip-permissions "Use the chrome-devtools MCP tools to perform the following browser task: <task_description>. If taking a screenshot, save it to '<absolute_screenshot_path>'. Provide a structured summary of what was observed, key information extracted, and confirm any actions taken."
   ```

   *Alternatively, use the helper script:*
   ```powershell
   powershell -ExecutionPolicy Bypass -File "C:\Users\alx93781\.agents\skills\claude-browser\scripts\browse.ps1" -Task "<task_description>" -ScreenshotPath "<absolute_screenshot_path>"
   ```

3. **Verify and Display Artifacts**:
   - Parse Claude's output summary.
   - If a screenshot was requested, verify the file exists on disk.
   - Present the response to the user with a concise summary and embed the image using markdown:
     `![Screenshot](file:///C:/path/to/screenshot.png)`

## Notes & Troubleshooting

- **Chrome Authorization**: The active Chrome instance must have remote debugging enabled (`chrome://inspect/#remote-debugging`). If Chrome displays a confirmation popup, the user must click **Allow**.
- **MCP Server Connection**: Claude Code must have `chrome-devtools` configured in `~/.claude.json`. (Verify with `claude mcp list`).

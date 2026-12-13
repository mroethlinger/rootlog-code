**English** · [Deutsch](README.de.md)

# Claude Code Desktop tips: better graphics

Published: 2026-12-10

📖 **Read the article on the blog:** [Claude Code Desktop tips: better graphics](https://www.xabasul.de/en/2026/ai/claude-code-desktop-tipps-grafiken-erstellen/) ([in German](https://www.xabasul.de/2026/ai/claude-code-desktop-tipps-grafiken-erstellen/))

Mermaid source, render script and a minimal draw.io file for diagrams that Claude Code can generate and check.

## Files

| File | Purpose |
|---|---|
| [flow.en.mmd](flow.en.mmd) | Mermaid flowchart |
| [render.sh](render.sh) | Render to PNG with mermaid-cli |
| [puppeteer.json.example](puppeteer.json.example) | Use an installed browser (Windows) |
| [backup.drawio](backup.drawio) | Minimal draw.io diagram |

## Requirements

- Node.js
- Optional: draw.io

## Adjust before use

The browser path in `puppeteer.json`, then run with `PUPPETEER_CONFIG=puppeteer.json`.

---

⬅️ **Back to the article:** [Claude Code Desktop tips: better graphics](https://www.xabasul.de/en/2026/ai/claude-code-desktop-tipps-grafiken-erstellen/)

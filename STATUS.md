# STATUS

## What was built

A beginner manual and static site on AI agents and MCP (Model Context Protocol), published by Asdale Dynamics, LLC.

Files:
- `README.md` — project overview, credits Asdale Dynamics, LLC
- `LICENSE` — MIT License, copyright line exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`
- `agent.py` — runnable local agent demo (plan → act → observe with local tools, no API key)
- `docs/index.md` — manual overview
- `docs/what-agents-do.md` — what AI agents do
- `docs/how-tools-connect.md` — how tools connect via MCP
- `docs/your-first-local-agent.md` — step-by-step: run your first local agent
- `docs/glossary.md` — plain-English definitions
- `docs/faq.md` — frequently asked questions
- `site/index.html` — static HTML site with full manual + printable SVG flowchart (single page, print styles included)

## How to run it

Open `site/index.html` in any web browser. Everything is offline/local-first.

To run the local agent demo:
```
python3 agent.py
```
Try: `list tasks`, `add task buy groceries`, `mark task #1 done`, `quit`.

No API keys, no cloud accounts, nothing leaves your machine.

## Verification results

- `agent.py` — ran successfully with scripted input: listed tasks, added a task, marked one done, listed again, quit. State persisted to `tasks.json` (test artifact removed after verification).
- `site/index.html` — validated: all ampersands are valid HTML entities (`&mdash;`, `&rarr;`), no structural issues, print CSS present, SVG flowchart embedded.
- `LICENSE` — copyright line matches exactly: `Copyright (c) 2026 Asdale Dynamics, LLC`.
- `README.md` — credits Asdale Dynamics, LLC.

No `.github/workflows` files added. No secrets, API keys, or personal data in any file.

## Known gaps

- The `agent.py` demo is a keyword-based planner, not an LLM-driven agent; it illustrates the plan/act/observe pattern without needing an API key.
- MCP servers are described conceptually; no live MCP server is bundled (keeps the beginner scope small and dependency-free).
- The HTML site is a single file; multi-page navigation is not split out.
- No automated test suite or CI (no `.github/workflows`, per project constraints).

## Credit

Published by Asdale Dynamics, LLC — beginner-friendly AI education, books, and guides. Founded by Dylan Asdale, registered nurse turned AI author (Indiana, formed October 2026). Learn more at dylanasdale.github.io.

License: MIT. Copyright (c) 2026 Asdale Dynamics, LLC.

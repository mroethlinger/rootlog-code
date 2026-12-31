**English** · [Deutsch](README.de.md)

# Build an LLM router: rating models (agentic coding, part 2)

Published: 2026-12-31

📖 **Read the article on the blog:** [Build an LLM router: rating models (agentic coding, part 2)](https://www.xabasul.de/en/2026/ai/agentic-coding-multi-llm-router/) ([in German](https://www.xabasul.de/2026/ai/agentic-coding-multi-llm-router/))

Thirteen prompts to rebuild a small LLM router that picks a model per role and learns from feedback. They also cover the benchmark for rating models, the separation of private and company data, the coding loop and the blog checks. The router itself is not included, only the prompts.

## Files

| File | Purpose |
|---|---|
| [prompts.en.md.example](prompts.en.md.example) | Prompts in English |
| [prompts.de.md.example](prompts.de.md.example) | Prompts in German |

## Requirements

- Claude Code (or a similar coding agent), Python 3
- At least one backend: local Ollama, Gemini or OpenRouter
- For the coding loop: a disposable VM reachable over SSH

## Adjust before use

Everything in `<...>`: project, role, model ID, backend, files, test command. Keep API keys in environment variables, never in prompts.

---

⬅️ **Back to the article:** [Build an LLM router: rating models (agentic coding, part 2)](https://www.xabasul.de/en/2026/ai/agentic-coding-multi-llm-router/)

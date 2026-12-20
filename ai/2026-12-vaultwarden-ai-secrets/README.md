[English](README.md) · [Deutsch](README.de.md)

# Never give the AI your passwords – and still let it work (2026-12-18)

📖 Article: [EN](https://www.xabasul.de/en/2026/ai/ki-keine-passwoerter-geben-vaultwarden/) · [DE](https://www.xabasul.de/2026/ai/ki-keine-passwoerter-geben-vaultwarden/)

`vw.py` is a small Python wrapper around the Bitwarden CLI (works with Vaultwarden). It hands secrets to a command as environment variables, so an AI assistant can use them without ever seeing them. Only you unlock the vault.

## Files
- `vw.py` – the wrapper (`unlock`, `lock`, `list`, `put`, `put-ssh`, `put-files`, `run`).
- `test_token.py` – test script showing that the output is masked.
- `CLAUDE-secrets-rules.md.example` / `.de.md.example` – rules block for your `CLAUDE.md`.

## Requirements
Python 3, the Bitwarden CLI (`winget install Bitwarden.CLI` or `brew install bitwarden-cli`), a Vaultwarden/Bitwarden server.

## Placeholders
- `SERVERS` in `vw.py`: your own vault URLs, one profile per vault.
- `MAX_HOURS`: session lifetime.

⬅️ Back to the article: [EN](https://www.xabasul.de/en/2026/ai/ki-keine-passwoerter-geben-vaultwarden/) · [DE](https://www.xabasul.de/2026/ai/ki-keine-passwoerter-geben-vaultwarden/)

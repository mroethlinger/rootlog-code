[English](README.md) · [Deutsch](README.de.md)

# Der KI keine Passwörter geben – und sie trotzdem arbeiten lassen (18.12.2026)

📖 Artikel: [DE](https://www.xabasul.de/2026/ai/ki-keine-passwoerter-geben-vaultwarden/) · [EN](https://www.xabasul.de/en/2026/ai/ki-keine-passwoerter-geben-vaultwarden/)

`vw.py` ist ein kleiner Python-Wrapper um die Bitwarden-CLI (funktioniert mit Vaultwarden). Er reicht Geheimnisse als Umgebungsvariablen an einen Befehl weiter, sodass ein KI-Assistent sie nutzen kann, ohne sie je zu sehen. Nur du entsperrst den Tresor.

## Dateien
- `vw.py` – der Wrapper (`unlock`, `lock`, `list`, `put`, `put-ssh`, `put-files`, `run`).
- `test_token.py` – Testskript, das die Maskierung der Ausgabe zeigt.
- `CLAUDE-secrets-rules.md.example` / `.de.md.example` – Regelblock für deine `CLAUDE.md`.

## Voraussetzungen
Python 3, Bitwarden-CLI (`winget install Bitwarden.CLI` oder `brew install bitwarden-cli`), ein Vaultwarden-/Bitwarden-Server.

## Platzhalter
- `SERVERS` in `vw.py`: deine eigenen Tresor-URLs, ein Profil je Tresor.
- `MAX_HOURS`: Lebensdauer der Sitzung.

⬅️ Zurück zum Artikel: [DE](https://www.xabasul.de/2026/ai/ki-keine-passwoerter-geben-vaultwarden/) · [EN](https://www.xabasul.de/en/2026/ai/ki-keine-passwoerter-geben-vaultwarden/)

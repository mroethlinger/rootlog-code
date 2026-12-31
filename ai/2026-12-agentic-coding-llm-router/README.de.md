[English](README.md) · **Deutsch**

# LLM-Router bauen: Modelle bewerten (Agentic Coding, Teil 2)

Veröffentlicht: 2026-12-31

📖 **Den Artikel im Blog lesen:** [LLM-Router bauen: Modelle bewerten (Agentic Coding, Teil 2)](https://www.xabasul.de/2026/ai/agentic-coding-multi-llm-router/) ([auf Englisch](https://www.xabasul.de/en/2026/ai/agentic-coding-multi-llm-router/))

Dreizehn Prompts zum Nachbau eines kleinen LLM-Routers, der je Rolle ein Modell auswählt und aus Rückmeldungen lernt. Dazu kommen der Bench zum Bewerten der Modelle, die Trennung von privaten und Firmendaten, die Coding-Schleife und die Blog-Prüfungen. Der Router selbst ist nicht enthalten, nur die Prompts.

## Dateien

| Datei | Zweck |
|---|---|
| [prompts.en.md.example](prompts.en.md.example) | Prompts auf Englisch |
| [prompts.de.md.example](prompts.de.md.example) | Prompts auf Deutsch |

## Voraussetzungen

- Claude Code (oder ein ähnlicher Coding-Agent), Python 3
- Mindestens ein Backend: lokales Ollama, Gemini oder OpenRouter
- Für die Coding-Schleife: eine Wegwerf-VM, per SSH erreichbar

## Vor der Nutzung anpassen

Alles in `<...>`: Projekt, Rolle, Modellkennung, Backend, Dateien, Testbefehl. API-Schlüssel gehören in Umgebungsvariablen, nie in Prompts.

---

⬅️ **Zurück zum Artikel:** [LLM-Router bauen: Modelle bewerten (Agentic Coding, Teil 2)](https://www.xabasul.de/2026/ai/agentic-coding-multi-llm-router/)

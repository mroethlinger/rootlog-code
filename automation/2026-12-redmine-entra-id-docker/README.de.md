[English](README.md) · **Deutsch**

# TIL: Redmine 6 und Entra ID Login per Docker

Erschienen: 2026-12-17

📖 **Zum Artikel im Blog:** [TIL: Redmine 6 und Entra ID Login per Docker](https://www.xabasul.de/2026/automation/redmine-6-entra-id-docker-konfiguration/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/redmine-6-entra-id-docker-konfiguration/))

Das Plugin redmine_entra_id liest Client-ID, Tenant-ID und Secret nur aus Umgebungsvariablen, nicht aus den Plugin-Einstellungen. Diese Dateien reichen sie in den Container durch und prüfen, ob sie angekommen sind.

## Dateien

| Datei | Zweck |
|---|---|
| [compose.override.yaml.example](compose.override.yaml.example) | Compose-Ausschnitt mit den Variablen |
| [env.example](env.example) | Vorlage für die `.env`-Datei |
| [check-env.sh](check-env.sh) | Anwenden und Variablen im Container prüfen |

## Voraussetzungen

- Redmine 6 in Docker Compose mit dem Plugin redmine_entra_id
- Eine Entra-ID-App-Registrierung

## Vor der Nutzung anpassen

Platzhalter in `env.example` ausfüllen und als `.env` speichern. Den Compose-Ausschnitt in die eigene Datei übernehmen (Dienstname `redmine`).

---

⬅️ **Zurück zum Artikel:** [TIL: Redmine 6 und Entra ID Login per Docker](https://www.xabasul.de/2026/automation/redmine-6-entra-id-docker-konfiguration/)

[English](README.md) · **Deutsch**

# Vom Papierstapel zur Volltextsuche (Paperless-ngx, Teil 1)

Erschienen: 2026-12-21

📖 **Zum Artikel im Blog:** [Vom Papierstapel zur Volltextsuche (Paperless-ngx, Teil 1)](https://www.xabasul.de/2026/homelab/paperless-ngx-grundlagen-installation/) ([auf Englisch](https://www.xabasul.de/en/2026/homelab/paperless-ngx-grundlagen-installation/))

Paperless-ngx per Docker Compose installieren (PostgreSQL und Tika), Version festnageln und die wichtigsten Optionen setzen. Das Skript lädt die offiziellen Dateien und startet den Stack.

## Dateien

| Datei | Zweck |
|---|---|
| [install.sh](install.sh) | Compose-Dateien laden, Version festnageln, starten |
| [env.example](env.example) | Optionen für `docker-compose.env` |

## Voraussetzungen

- Linux-Host mit Docker und Compose-Plugin
- Python 3 (nur für den Schlüssel)

## Vor der Nutzung anpassen

Schlüssel erzeugen, zusammen mit der eigenen URL in `docker-compose.env` eintragen und die Image-Version auf das aktuelle Release setzen.

---

⬅️ **Zurück zum Artikel:** [Vom Papierstapel zur Volltextsuche (Paperless-ngx, Teil 1)](https://www.xabasul.de/2026/homelab/paperless-ngx-grundlagen-installation/)

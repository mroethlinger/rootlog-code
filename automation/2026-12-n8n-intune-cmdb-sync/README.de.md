[English](README.md) · **Deutsch**

# n8n im KI-Zeitalter: Die KI denkt, der Workflow liefert

Veröffentlicht: 2026-12-22

📖 **Den Artikel im Blog lesen:** [n8n im KI-Zeitalter: Die KI denkt, der Workflow liefert](https://www.xabasul.de/2026/automation/n8n-und-ki-intune-cmdb-abgleich/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/n8n-und-ki-intune-cmdb-abgleich/))

Ein n8n-Workflow gleicht Intune-Geräte per Seriennummer mit einer CMDB ab und liefert Aktionen zum Anlegen, Aktualisieren und Prüfen. Nichts wird automatisch gelöscht.

## Dateien

| Datei | Zweck |
|---|---|
| [intune-request.txt](intune-request.txt) | Graph-Abfrage der verwalteten Geräte |
| [compare.js](compare.js) | n8n-Code-Node: der Abgleich |

## Voraussetzungen

- n8n, eine App-Registrierung mit Lesezugriff auf Intune-Geräte, eine CMDB mit API

## Vor der Nutzung anpassen

Die Node-Namen `Intune` und `CMDB` in `compare.js` und die CMDB-Feldnamen (`serial`, `name`, `model`, `osVersion`, `user`, `id`).

---

⬅️ **Zurück zum Artikel:** [n8n im KI-Zeitalter: Die KI denkt, der Workflow liefert](https://www.xabasul.de/2026/automation/n8n-und-ki-intune-cmdb-abgleich/)

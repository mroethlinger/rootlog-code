[English](README.md) · **Deutsch**

# Automatisch scannen per Einzug (Paperless-ngx, Teil 2)

Erschienen: 2026-12-28

📖 **Zum Artikel im Blog:** [Automatisch scannen per Einzug (Paperless-ngx, Teil 2)](https://www.xabasul.de/2026/automation/paperless-ngx-automatisch-scannen/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/paperless-ngx-automatisch-scannen/))

Überwacht einen Netzwerkscanner per eSCL (AirScan) und scannt in den Consume-Ordner von Paperless-ngx, sobald Papier im Einzug liegt. Scannt beidseitig, verwirft leere Seiten und läuft als systemd-Dienst.

## Dateien

| Datei | Zweck |
|---|---|
| [autoscan.py](autoscan.py) | Einzug überwachen, scannen, PDF erzeugen |
| [autoscan.service.example](autoscan.service.example) | systemd-Unit |
| [setup.sh.example](setup.sh.example) | Drucker prüfen, Pakete, Benutzer, Installation |

## Voraussetzungen

- Scanner mit eSCL und Dokumenteneinzug (getestet mit HP OfficeJet Pro 8710)
- Laufendes Paperless-ngx mit Consume-Ordner
- Debian oder Ubuntu mit Python 3, `img2pdf` und Pillow

## Vor der Nutzung anpassen

`SCANNER_URL` (`192.0.2.50` ist eine Dokumentationsadresse), Zeitzone und UID des Dienstbenutzers. Optionale Umgebungsvariablen: `CONSUME_DIR` (Standard `/opt/paperless/consume`), `PREFIX`, `DPI`, `DELAY`, `POLL`, `BLANK`. Kann der Einzug nicht beidseitig scannen, `scan:Duplex` im Skript auf `false` setzen.

---

⬅️ **Zurück zum Artikel:** [Automatisch scannen per Einzug (Paperless-ngx, Teil 2)](https://www.xabasul.de/2026/automation/paperless-ngx-automatisch-scannen/)

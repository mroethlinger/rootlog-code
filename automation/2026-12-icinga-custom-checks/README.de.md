[English](README.md) · **Deutsch**

# Icinga: eigene Checks und die command_endpoint-Falle

Erschienen: 2026-12-12

📖 **Zum Artikel im Blog:** [Icinga: eigene Checks und die command_endpoint-Falle](https://www.xabasul.de/2026/automation/icinga-eigene-checks-command-endpoint/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/icinga-eigene-checks-command-endpoint/))

Ein Bash-Plugin, das das Alter der neuesten Datei in einem Verzeichnis prüft, samt den Icinga-2-Objekten für Master oder Agent.

## Dateien

| Datei | Zweck |
|---|---|
| [check_newest_file](check_newest_file) | Das Plugin |
| [commands.conf](commands.conf) | CheckCommand |
| [services-local.conf.example](services-local.conf.example) | Lokaler Check |
| [hosts-agent.conf.example](hosts-agent.conf.example) | Remote-Check mit Agent |
| [sudoers-icinga-newest-file.example](sudoers-icinga-newest-file.example) | sudo-Regel (nur wenn nötig) |

## Voraussetzungen

- Icinga 2 mit Monitoring-Plugins
- Bash und GNU `find`

## Vor der Nutzung anpassen

Hostnamen, Adressen und Pfade. Plugin installieren mit `sudo install -o root -g root -m 0755 check_newest_file /usr/lib/nagios/plugins/`, danach mit `sudo icinga2 daemon -C` prüfen.

---

⬅️ **Zurück zum Artikel:** [Icinga: eigene Checks und die command_endpoint-Falle](https://www.xabasul.de/2026/automation/icinga-eigene-checks-command-endpoint/)

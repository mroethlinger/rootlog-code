[English](README.md) · **Deutsch**

# DFS-Replikation mit Icinga überwachen (gMSA)

Erschienen: 2026-12-25

📖 **Zum Artikel im Blog:** [DFS-Replikation mit Icinga überwachen](https://www.xabasul.de/2026/automation/dfs-replikation-ueberwachen-icinga/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/dfs-replikation-ueberwachen-icinga/))

Drei PowerShell-Plugins für Icinga 2, die DFSR-Status, Backlog und echte Replikationszeit prüfen, samt gMSA-Einrichtung und den Icinga-Objekten zum Ausführen.

## Dateien

| Datei | Zweck |
|---|---|
| [Check-DfsrState.ps1](Check-DfsrState.ps1) | Zustand des Replikationsordners (Dienst und DFSR-Status) |
| [Check-DfsrBacklog.ps1](Check-DfsrBacklog.ps1) | Backlog je Richtung, inklusive Erkennung von "hängt" |
| [Check-DfsrReplicationTime.ps1](Check-DfsrReplicationTime.ps1) | Testdatei: wie lange die Replikation dauert |
| [gmsa-setup.ps1.example](gmsa-setup.ps1.example) | gMSA einrichten und den Agent unter diesem Konto laufen lassen |
| [powershell-plugin.conf](powershell-plugin.conf) | Icinga-2-Vorlage zum Ausführen von PowerShell-Plugins |
| [dfsr-replication-time.conf](dfsr-replication-time.conf) | CheckCommand für die Replikationszeit |

## Voraussetzungen

- Windows Server mit DFSR, Icinga-2-Agent
- DFSR-PowerShell-Modul (RSAT-DFS-Mgmt-Con) für den Backlog-Check
- Ein KDS-Root-Key in der Gesamtstruktur für das gMSA

## Vor der Nutzung anpassen

Namen von Replikationsgruppe, Ordner und Servern, Pfade, Schwellwerte und die Domäne (`example.com`, `EXAMPLE`). Plugins nach `C:\Program Files\IcingaPlugins` auf dem überwachten Host kopieren.

---

⬅️ **Zurück zum Artikel:** [DFS-Replikation mit Icinga überwachen](https://www.xabasul.de/2026/automation/dfs-replikation-ueberwachen-icinga/)

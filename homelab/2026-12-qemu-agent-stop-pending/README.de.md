[English](README.md) · **Deutsch**

# TIL: QEMU Guest Agent hängt, Backup scheitert

Veröffentlicht: 2026-12-17

📖 **Den Artikel im Blog lesen:** [TIL: QEMU Guest Agent hängt, Backup scheitert](https://www.xabasul.de/2026/homelab/til-qemu-guest-agent-stop-pending-backup/) ([auf Englisch](https://www.xabasul.de/en/2026/homelab/til-qemu-guest-agent-stop-pending-backup/))

Antwortet der Guest Agent nicht mehr, scheitern Backups. Ein sauberes Herunterfahren und ein HA-Start holen die VM zurück.

## Dateien

| Datei | Zweck |
|---|---|
| [recover-agent.sh.example](recover-agent.sh.example) | Agent anpingen, herunterfahren, per HA starten |

## Voraussetzungen

- Ein Proxmox-VE-Host mit HA

## Vor der Nutzung anpassen

Die VM-ID.

---

⬅️ **Zurück zum Artikel:** [TIL: QEMU Guest Agent hängt, Backup scheitert](https://www.xabasul.de/2026/homelab/til-qemu-guest-agent-stop-pending-backup/)

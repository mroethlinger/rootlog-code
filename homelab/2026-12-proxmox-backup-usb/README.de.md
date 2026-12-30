[English](README.md) · **Deutsch**

# Ein Backup, das wirklich läuft (Homelab, Teil 2)

Veröffentlicht: 2026-12-30

📖 **Den Artikel im Blog lesen:** [Ein Backup, das wirklich läuft (Homelab, Teil 2)](https://www.xabasul.de/2026/homelab/mein-homelab-backup-proxmox-usb/) ([auf Englisch](https://www.xabasul.de/en/2026/homelab/mein-homelab-backup-proxmox-usb/))

Ein nächtliches Skript sichert alle Proxmox-Gäste in einen Datastore des Proxmox Backup Server auf einer USB-Platte und legt die Platte danach schlafen. Ein zweites Skript führt durch einen Restore-Test unter neuer Container-ID.

## Dateien

| Datei | Zweck |
|---|---|
| [nightly-backup.sh.example](nightly-backup.sh.example) | Platte einbinden, sichern, aufräumen, prüfen, aushängen, Standby |
| [nightly-backup.cron](nightly-backup.cron) | Eintrag für `/etc/cron.d/`, täglich um 1 Uhr |
| [restore-test.sh.example](restore-test.sh.example) | Container als Kopie zurückholen, prüfen, entfernen |
| [fix-extra-folder-permissions.sh.example](fix-extra-folder-permissions.sh.example) | Nur falls zusätzliche Dateien im Datastore liegen |

## Voraussetzungen

- Ein Proxmox-VE-Host, auf dem auch der Proxmox Backup Server installiert ist
- Eine USB-Platte, als wechselbarer Datastore eingerichtet und in Proxmox VE als Storage eingebunden
- `hdparm`

## Vor der Nutzung anpassen

- `nightly-backup.sh.example`: Name des Datastores, UUID der Partition, Storage-Name `pbs-local`, Aufbewahrung
- `restore-test.sh.example`: Container-IDs, `TIMESTAMP`, Storage-Namen. Das Skript löscht den Test-Container am Ende, die ID muss also frei sein.

---

⬅️ **Zurück zum Artikel:** [Ein Backup, das wirklich läuft (Homelab, Teil 2)](https://www.xabasul.de/2026/homelab/mein-homelab-backup-proxmox-usb/)

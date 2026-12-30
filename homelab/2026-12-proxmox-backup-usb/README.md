**English** · [Deutsch](README.de.md)

# A backup that actually runs (Homelab, part 2)

Published: 2026-12-30

📖 **Read the article on the blog:** [A backup that actually runs (Homelab, part 2)](https://www.xabasul.de/en/2026/homelab/mein-homelab-backup-proxmox-usb/) ([in German](https://www.xabasul.de/2026/homelab/mein-homelab-backup-proxmox-usb/))

A nightly script backs up all Proxmox guests to a Proxmox Backup Server datastore on a USB disk and then puts the disk to sleep. A second script walks through a restore test under a new container ID.

## Files

| File | Purpose |
|---|---|
| [nightly-backup.sh.example](nightly-backup.sh.example) | Mount the disk, back up, prune, verify, unmount, standby |
| [nightly-backup.cron](nightly-backup.cron) | Entry for `/etc/cron.d/`, daily at 1 am |
| [restore-test.sh.example](restore-test.sh.example) | Restore a container as a copy, check it, remove it |
| [fix-extra-folder-permissions.sh.example](fix-extra-folder-permissions.sh.example) | Only if extra files live inside the datastore |

## Requirements

- A Proxmox VE host with Proxmox Backup Server installed on it
- A USB disk set up as a removable datastore and added to Proxmox VE as storage
- `hdparm`

## Adjust before use

- `nightly-backup.sh.example`: datastore name, partition UUID, storage name `pbs-local`, retention
- `restore-test.sh.example`: container IDs, `TIMESTAMP`, storage names. The script destroys the test container at the end, so make sure the ID is unused.

---

⬅️ **Back to the article:** [A backup that actually runs (Homelab, part 2)](https://www.xabasul.de/en/2026/homelab/mein-homelab-backup-proxmox-usb/)

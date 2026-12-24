**English** · [Deutsch](README.de.md)

# TIL: QEMU guest agent hangs, backup fails

Published: 2026-12-17

📖 **Read the article on the blog:** [TIL: QEMU guest agent hangs, backup fails](https://www.xabasul.de/en/2026/homelab/til-qemu-guest-agent-stop-pending-backup/) ([in German](https://www.xabasul.de/2026/homelab/til-qemu-guest-agent-stop-pending-backup/))

When the guest agent stops answering, backups fail. A clean shutdown and an HA start brings the VM back.

## Files

| File | Purpose |
|---|---|
| [recover-agent.sh.example](recover-agent.sh.example) | Ping the agent, shut down, start via HA |

## Requirements

- A Proxmox VE host with HA

## Adjust before use

The VM ID.

---

⬅️ **Back to the article:** [TIL: QEMU guest agent hangs, backup fails](https://www.xabasul.de/en/2026/homelab/til-qemu-guest-agent-stop-pending-backup/)

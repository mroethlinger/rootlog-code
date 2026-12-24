**English** · [Deutsch](README.de.md)

# TIL: QEMU guest agent only answers after a restart

Published: 2026-12-17

📖 **Read the article on the blog:** [TIL: QEMU guest agent only answers after a restart](https://www.xabasul.de/en/2026/homelab/til-qemu-guest-agent-erst-nach-neustart/) ([in German](https://www.xabasul.de/2026/homelab/til-qemu-guest-agent-erst-nach-neustart/))

If the guest agent was enabled while the VM was running, it only starts answering after a full stop and start of the VM.

## Files

| File | Purpose |
|---|---|
| [check-agent.sh.example](check-agent.sh.example) | Check the agent, restart the VM |

## Requirements

- A Proxmox VE host

## Adjust before use

The VM ID.

---

⬅️ **Back to the article:** [TIL: QEMU guest agent only answers after a restart](https://www.xabasul.de/en/2026/homelab/til-qemu-guest-agent-erst-nach-neustart/)

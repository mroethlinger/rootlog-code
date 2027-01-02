**English** · [Deutsch](README.de.md)

# TIL: Wake-on-LAN only worked after two BIOS switches

Published: 2027-01-02

📖 **Read the article on the blog:** [TIL: Wake-on-LAN only worked after two BIOS switches](https://www.xabasul.de/en/2027/homelab/til-wake-on-lan-bios-deep-sleep/) ([in German](https://www.xabasul.de/2027/homelab/til-wake-on-lan-bios-deep-sleep/))

A small Python script sends a magic packet from an always-on host and wakes a PC that is switched off. It only works if Wake-on-LAN is enabled and "Deep Sleep Control" is disabled in the target's BIOS.

## Files

| File | Purpose |
|---|---|
| [wake.py](wake.py) | Send the magic packet three times as a UDP broadcast |

## Requirements

- Python 3 on a host that is always on, in the same layer-2 network as the target
- Target BIOS: Wake on LAN enabled, Deep Sleep Control disabled
- Target network card shows `Wake-on: g` (check on Linux: `ethtool eth0 | grep -i wake`)

## Adjust before use

Nothing in the file. Pass the target's MAC address as an argument: `python3 wake.py aa:bb:cc:dd:ee:ff`

---

⬅️ **Back to the article:** [TIL: Wake-on-LAN only worked after two BIOS switches](https://www.xabasul.de/en/2027/homelab/til-wake-on-lan-bios-deep-sleep/)

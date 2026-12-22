**English** · [Deutsch](README.de.md)

# TIL: fail2ban locks out my own changing home IP

Published: 2026-12-21

📖 **Read the article on the blog:** [TIL: fail2ban locks out my own changing home IP](https://www.xabasul.de/en/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/) ([in German](https://www.xabasul.de/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/))

fail2ban with the ufw action blocks an address on all ports, which can lock out a home connection with a changing IP. A small cron job reports the current IP to the VPS over a restricted SSH key, and a forced-command script whitelists it in all jails.

## Files

| File | Purpose |
|---|---|
| [diagnose.sh](diagnose.sh) | Show bans and ufw rules, unban an address |
| [set-home-ip.sh](set-home-ip.sh) | VPS side: validate the IP, update fail2ban `ignoreip` in all jails |
| [authorized_keys.example](authorized_keys.example) | Restricted key with forced command |
| [report-home-ip.sh.example](report-home-ip.sh.example) | Home side: report the public IP |
| [report-home-ip.cron](report-home-ip.cron) | Cron entry (every 5 minutes) |

## Requirements

- VPS with fail2ban and SSH access as root (via a restricted key)
- A host at home with cron, curl and ssh

## Adjust before use

Your own SSH key and key path, the VPS host name, and the install paths (`/usr/local/sbin/`). Install `set-home-ip.sh` on the VPS as `set-home-ip`, the report script at home as `report-home-ip`, both executable.

---

⬅️ **Back to the article:** [TIL: fail2ban locks out my own changing home IP](https://www.xabasul.de/en/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/)

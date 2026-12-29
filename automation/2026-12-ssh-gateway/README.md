**English** · [Deutsch](README.de.md)

# One SSH gateway for everything: servers, APIs and AI without the access jungle

Published: 2026-12-29

📖 **Read the article on the blog:** [One SSH gateway for everything: servers, APIs and AI without the access jungle](https://www.xabasul.de/en/2026/automation/ssh-gateway-automatisierung-ki/) ([in German](https://www.xabasul.de/2026/automation/ssh-gateway-automatisierung-ki/))

One hardened SSH gateway as the way in to servers and APIs. Includes the client configuration, the sshd hardening, a read-only Sophos Firewall API call and an allow list that limits an AI assistant's key to predefined commands.

## Files

| File | Purpose |
|---|---|
| [ssh_config.example](ssh_config.example) | Client configuration with `ProxyJump` |
| [10-gateway.conf.example](10-gateway.conf.example) | sshd hardening for the gateway |
| [fw-hosts](fw-hosts) | List the IP hosts of a Sophos Firewall (read only) |
| [fw-api.env.example](fw-api.env.example) | Credentials file for `fw-hosts` |
| [ai-tools](ai-tools) | Allow list for the AI key |
| [authorized_keys.example](authorized_keys.example) | Forced command for the AI key |

## Requirements

- Linux host with OpenSSH as the gateway, Bash and `curl`
- For `fw-hosts`: Sophos Firewall with API access enabled for the gateway's IP, a read-only API user and the matching CA certificate

## Adjust before use

Host names (`example.com`), users, key files, the group `ssh-users`, the public key and the commands in `ai-tools`. Copy both scripts to `/usr/local/bin` and make them executable. Test the sshd configuration with `sshd -t` and keep a second session open. The AI account must not be able to change the scripts, the credentials or `authorized_keys`.

---

⬅️ **Back to the article:** [One SSH gateway for everything: servers, APIs and AI without the access jungle](https://www.xabasul.de/en/2026/automation/ssh-gateway-automatisierung-ki/)

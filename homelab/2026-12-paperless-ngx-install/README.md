**English** · [Deutsch](README.de.md)

# From a pile of paper to full-text search (Paperless-ngx, part 1)

Published: 2026-12-21

📖 **Read the article on the blog:** [From a pile of paper to full-text search (Paperless-ngx, part 1)](https://www.xabasul.de/en/2026/homelab/paperless-ngx-grundlagen-installation/) ([in German](https://www.xabasul.de/2026/homelab/paperless-ngx-grundlagen-installation/))

Install Paperless-ngx with Docker Compose (PostgreSQL and Tika), pin the version and set the key options. The script fetches the official files and starts the stack.

## Files

| File | Purpose |
|---|---|
| [install.sh](install.sh) | Fetch Compose files, pin version, start |
| [env.example](env.example) | Options to add to `docker-compose.env` |

## Requirements

- Linux host with Docker and the Compose plugin
- Python 3 (only to generate the key)

## Adjust before use

Generate a secret key, enter it and your own URL in `docker-compose.env`, and set the image version to the current release.

---

⬅️ **Back to the article:** [From a pile of paper to full-text search (Paperless-ngx, part 1)](https://www.xabasul.de/en/2026/homelab/paperless-ngx-grundlagen-installation/)

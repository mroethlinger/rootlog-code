**English** · [Deutsch](README.de.md)

# TIL: Redmine 6 and Entra ID login with Docker

Published: 2026-12-17

📖 **Read the article on the blog:** [TIL: Redmine 6 and Entra ID login with Docker](https://www.xabasul.de/en/2026/automation/redmine-6-entra-id-docker-konfiguration/) ([in German](https://www.xabasul.de/2026/automation/redmine-6-entra-id-docker-konfiguration/))

The redmine_entra_id plugin reads client ID, tenant ID and secret only from environment variables, not from the plugin settings. These files pass them into the container and check that they arrived.

## Files

| File | Purpose |
|---|---|
| [compose.override.yaml.example](compose.override.yaml.example) | Compose excerpt passing the variables |
| [env.example](env.example) | Template for the `.env` file |
| [check-env.sh](check-env.sh) | Apply and verify the variables in the container |

## Requirements

- Redmine 6 in Docker Compose with the redmine_entra_id plugin
- An Entra ID app registration

## Adjust before use

Fill in the placeholders in `env.example` and save it as `.env`. Merge the Compose excerpt into your own file (service name `redmine`).

---

⬅️ **Back to the article:** [TIL: Redmine 6 and Entra ID login with Docker](https://www.xabasul.de/en/2026/automation/redmine-6-entra-id-docker-konfiguration/)

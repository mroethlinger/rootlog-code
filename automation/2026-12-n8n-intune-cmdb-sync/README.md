**English** · [Deutsch](README.de.md)

# n8n in the age of AI: the AI thinks, the workflow delivers

Published: 2026-12-22

📖 **Read the article on the blog:** [n8n in the age of AI: the AI thinks, the workflow delivers](https://www.xabasul.de/en/2026/automation/n8n-und-ki-intune-cmdb-abgleich/) ([in German](https://www.xabasul.de/2026/automation/n8n-und-ki-intune-cmdb-abgleich/))

An n8n workflow compares Intune devices with a CMDB by serial number and outputs create, update and review actions. Nothing is deleted automatically.

## Files

| File | Purpose |
|---|---|
| [intune-request.txt](intune-request.txt) | Graph request for managed devices |
| [compare.js](compare.js) | n8n Code node: the comparison |

## Requirements

- n8n, an app registration with read access to Intune devices, a CMDB with an API

## Adjust before use

Node names `Intune` and `CMDB` in `compare.js`, and the CMDB field names (`serial`, `name`, `model`, `osVersion`, `user`, `id`).

---

⬅️ **Back to the article:** [n8n in the age of AI: the AI thinks, the workflow delivers](https://www.xabasul.de/en/2026/automation/n8n-und-ki-intune-cmdb-abgleich/)

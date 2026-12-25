**English** · [Deutsch](README.de.md)

# Monitoring DFS Replication with Icinga (gMSA)

Published: 2026-12-25

📖 **Read the article on the blog:** [Monitoring DFS Replication with Icinga](https://www.xabasul.de/en/2026/automation/dfs-replikation-ueberwachen-icinga/) ([in German](https://www.xabasul.de/2026/automation/dfs-replikation-ueberwachen-icinga/))

Three PowerShell plugins for Icinga 2 that check DFSR state, backlog and real replication time, plus the gMSA setup and the Icinga objects to run them.

## Files

| File | Purpose |
|---|---|
| [Check-DfsrState.ps1](Check-DfsrState.ps1) | State of the replicated folder (service and DFSR state) |
| [Check-DfsrBacklog.ps1](Check-DfsrBacklog.ps1) | Backlog per direction, including a "stuck" detection |
| [Check-DfsrReplicationTime.ps1](Check-DfsrReplicationTime.ps1) | Probe file: how long replication takes |
| [gmsa-setup.ps1.example](gmsa-setup.ps1.example) | gMSA setup and running the agent as that account |
| [powershell-plugin.conf](powershell-plugin.conf) | Icinga 2 template to run PowerShell plugins |
| [dfsr-replication-time.conf](dfsr-replication-time.conf) | CheckCommand for the replication time check |

## Requirements

- Windows Server with DFSR, Icinga 2 agent
- DFSR PowerShell module (RSAT-DFS-Mgmt-Con) for the backlog check
- A KDS root key in the forest for the gMSA

## Adjust before use

Replication group, folder and server names, paths, thresholds and the domain (`example.com`, `EXAMPLE`). Copy the plugins to `C:\Program Files\IcingaPlugins` on the monitoring host.

---

⬅️ **Back to the article:** [Monitoring DFS Replication with Icinga](https://www.xabasul.de/en/2026/automation/dfs-replikation-ueberwachen-icinga/)

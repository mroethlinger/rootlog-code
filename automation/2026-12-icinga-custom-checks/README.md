**English** · [Deutsch](README.de.md)

# Icinga: your own checks and the command_endpoint trap

Published: 2026-12-12

📖 **Read the article on the blog:** [Icinga: your own checks and the command_endpoint trap](https://www.xabasul.de/en/2026/automation/icinga-eigene-checks-command-endpoint/) ([in German](https://www.xabasul.de/2026/automation/icinga-eigene-checks-command-endpoint/))

A Bash plugin that checks the age of the newest file in a directory, plus the Icinga 2 objects to run it on the master or an agent.

## Files

| File | Purpose |
|---|---|
| [check_newest_file](check_newest_file) | The plugin |
| [commands.conf](commands.conf) | CheckCommand |
| [services-local.conf.example](services-local.conf.example) | Local check |
| [hosts-agent.conf.example](hosts-agent.conf.example) | Remote check with agent |
| [sudoers-icinga-newest-file.example](sudoers-icinga-newest-file.example) | sudo rule (only if needed) |

## Requirements

- Icinga 2 with monitoring plugins
- Bash and GNU `find`

## Adjust before use

Host names, addresses and paths. Install the plugin with `sudo install -o root -g root -m 0755 check_newest_file /usr/lib/nagios/plugins/`, then validate with `sudo icinga2 daemon -C`.

---

⬅️ **Back to the article:** [Icinga: your own checks and the command_endpoint trap](https://www.xabasul.de/en/2026/automation/icinga-eigene-checks-command-endpoint/)

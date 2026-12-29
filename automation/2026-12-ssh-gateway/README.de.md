[English](README.md) · **Deutsch**

# Ein SSH-Gateway für alles: Server, APIs und KI ohne Zugangs-Dschungel

Erschienen: 2026-12-29

📖 **Zum Artikel im Blog:** [Ein SSH-Gateway für alles: Server, APIs und KI ohne Zugangs-Dschungel](https://www.xabasul.de/2026/automation/ssh-gateway-automatisierung-ki/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/ssh-gateway-automatisierung-ki/))

Ein abgesichertes SSH-Gateway als Zugang zu Servern und APIs. Enthalten sind die Client-Konfiguration, die sshd-Härtung, eine nur lesende Abfrage der Sophos-Firewall-API und eine Positivliste, die den Schlüssel eines KI-Assistenten auf feste Befehle begrenzt.

## Dateien

| Datei | Zweck |
|---|---|
| [ssh_config.example](ssh_config.example) | Client-Konfiguration mit `ProxyJump` |
| [10-gateway.conf.example](10-gateway.conf.example) | sshd-Härtung für das Gateway |
| [fw-hosts](fw-hosts) | IP-Hosts einer Sophos Firewall auflisten (nur lesend) |
| [fw-api.env.example](fw-api.env.example) | Zugangsdaten-Datei für `fw-hosts` |
| [ai-tools](ai-tools) | Positivliste für den KI-Schlüssel |
| [authorized_keys.example](authorized_keys.example) | Erzwungener Befehl für den KI-Schlüssel |

## Voraussetzungen

- Linux-Host mit OpenSSH als Gateway, Bash und `curl`
- Für `fw-hosts`: Sophos Firewall mit freigeschaltetem API-Zugriff für die IP des Gateways, ein API-Benutzer mit Leserechten und das passende CA-Zertifikat

## Vor der Nutzung anpassen

Hostnamen (`example.com`), Benutzer, Schlüsseldateien, die Gruppe `ssh-users`, den öffentlichen Schlüssel und die Befehle in `ai-tools`. Beide Skripte nach `/usr/local/bin` kopieren und ausführbar machen. Die sshd-Konfiguration mit `sshd -t` prüfen und eine zweite Sitzung offen halten. Das KI-Konto darf weder die Skripte noch die Zugangsdaten oder `authorized_keys` ändern können.

---

⬅️ **Zurück zum Artikel:** [Ein SSH-Gateway für alles: Server, APIs und KI ohne Zugangs-Dschungel](https://www.xabasul.de/2026/automation/ssh-gateway-automatisierung-ki/)

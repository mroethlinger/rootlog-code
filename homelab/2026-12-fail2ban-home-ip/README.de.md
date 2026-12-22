[English](README.md) · **Deutsch**

# TIL: fail2ban sperrt die eigene wechselnde Heim-IP

Erschienen: 2026-12-21

📖 **Artikel im Blog lesen:** [TIL: fail2ban sperrt die eigene wechselnde Heim-IP](https://www.xabasul.de/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/) ([auf Englisch](https://www.xabasul.de/en/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/))

fail2ban mit der ufw-Aktion sperrt eine Adresse auf allen Ports und kann so einen Heimanschluss mit wechselnder IP aussperren. Ein kleiner Cronjob meldet die aktuelle IP über einen eingeschränkten SSH-Schlüssel an den VPS, ein Forced-Command-Skript trägt sie in allen Jails als Ausnahme ein.

## Dateien

| Datei | Zweck |
|---|---|
| [diagnose.sh](diagnose.sh) | Sperren und ufw-Regeln anzeigen, Adresse entsperren |
| [set-home-ip.sh](set-home-ip.sh) | VPS-Seite: IP prüfen, fail2ban-`ignoreip` in allen Jails setzen |
| [authorized_keys.example](authorized_keys.example) | Eingeschränkter Schlüssel mit Forced Command |
| [report-home-ip.sh.example](report-home-ip.sh.example) | Heim-Seite: öffentliche IP melden |
| [report-home-ip.cron](report-home-ip.cron) | Cron-Eintrag (alle 5 Minuten) |

## Voraussetzungen

- VPS mit fail2ban und SSH-Zugang als root (über einen eingeschränkten Schlüssel)
- Ein Rechner zu Hause mit cron, curl und ssh

## Vor der Nutzung anpassen

Eigener SSH-Schlüssel und Schlüsselpfad, VPS-Hostname und Installationspfade (`/usr/local/sbin/`). `set-home-ip.sh` auf dem VPS als `set-home-ip`, das Meldeskript zu Hause als `report-home-ip` ablegen, beide ausführbar.

---

⬅️ **Zurück zum Artikel:** [TIL: fail2ban sperrt die eigene wechselnde Heim-IP](https://www.xabasul.de/2026/homelab/til-fail2ban-sperrt-eigene-heim-ip/)

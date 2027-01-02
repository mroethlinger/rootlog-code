[English](README.md) · **Deutsch**

# TIL: Wake-on-LAN geht erst nach zwei BIOS-Schaltern

Veröffentlicht: 2027-01-02

📖 **Den Artikel im Blog lesen:** [TIL: Wake-on-LAN geht erst nach zwei BIOS-Schaltern](https://www.xabasul.de/2027/homelab/til-wake-on-lan-bios-deep-sleep/) ([auf Englisch](https://www.xabasul.de/en/2027/homelab/til-wake-on-lan-bios-deep-sleep/))

Ein kleines Python-Skript sendet von einem dauerhaft laufenden Host ein Magic Packet und weckt einen ausgeschalteten PC. Das klappt nur, wenn im BIOS des Zielrechners Wake-on-LAN an und »Deep Sleep Control« aus ist.

## Dateien

| Datei | Zweck |
|---|---|
| [wake.py](wake.py) | Magic Packet dreimal als UDP-Broadcast senden |

## Voraussetzungen

- Python 3 auf einem dauerhaft laufenden Host, im selben Layer-2-Netz wie der Zielrechner
- BIOS des Zielrechners: Wake on LAN an, Deep Sleep Control aus
- Die Netzwerkkarte des Zielrechners zeigt `Wake-on: g` (Prüfung unter Linux: `ethtool eth0 | grep -i wake`)

## Vor der Nutzung anpassen

In der Datei nichts. Die MAC-Adresse des Zielrechners als Argument übergeben: `python3 wake.py aa:bb:cc:dd:ee:ff`

---

⬅️ **Zurück zum Artikel:** [TIL: Wake-on-LAN geht erst nach zwei BIOS-Schaltern](https://www.xabasul.de/2027/homelab/til-wake-on-lan-bios-deep-sleep/)

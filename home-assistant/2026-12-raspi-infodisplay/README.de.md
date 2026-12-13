[English](README.md) · **Deutsch**

# Ein Info-Display für Home Assistant mit einem Raspberry Pi 3

Erschienen: 2026-12-09

📖 **Zum Artikel im Blog:** [Ein Info-Display für Home Assistant mit einem Raspberry Pi 3](https://www.xabasul.de/2026/home-assistant/info-display-home-assistant-raspberry-pi/) ([auf Englisch](https://www.xabasul.de/en/2026/home-assistant/info-display-home-assistant-raspberry-pi/))

Macht aus einem alten Raspberry Pi 3 und einem Monitor ein Info-Display für Home Assistant mit Kiosk-Browser, MQTT-Displayschalter und Bewegungssteuerung.

## Dateien

| Datei | Zweck |
|---|---|
| [kiosk.service.example](kiosk.service.example) | systemd-Dienst für die Kiosk-Sitzung |
| [labwc-autostart.example](labwc-autostart.example) | Startet Chromium im Kioskmodus |
| [configuration.yaml.example](configuration.yaml.example) | Anmeldung ohne Passwort nur für den Pi |
| [dashboard-login-excerpt.py](dashboard-login-excerpt.py) | Anmeldung des Dashboards (Auszug) |
| [display](display) | Display ein-/ausschalten |
| [infodisplay-mqtt.py.example](infodisplay-mqtt.py.example) | Display-Schalter in Home Assistant per MQTT |
| [automation-motion.yaml.example](automation-motion.yaml.example) | Display an, wenn jemand vorbeigeht |

## Voraussetzungen

- Raspberry Pi 3 mit Raspberry Pi OS (labwc, `wlr-randr`)
- Home Assistant mit MQTT-Broker
- Python 3 mit `paho-mqtt` 2.x

## Vor der Nutzung anpassen

IP-Adressen (`192.0.2.x` sind Dokumentationsadressen), `USER_ID`, Benutzer `pi`, Name des HDMI-Ausgangs, Entitäts-IDs.

---

⬅️ **Zurück zum Artikel:** [Ein Info-Display für Home Assistant mit einem Raspberry Pi 3](https://www.xabasul.de/2026/home-assistant/info-display-home-assistant-raspberry-pi/)

**English** · [Deutsch](README.de.md)

# An info display for Home Assistant on a Raspberry Pi 3

Published: 2026-12-09

📖 **Read the article on the blog:** [An info display for Home Assistant on a Raspberry Pi 3](https://www.xabasul.de/en/2026/home-assistant/info-display-home-assistant-raspberry-pi/) ([in German](https://www.xabasul.de/2026/home-assistant/info-display-home-assistant-raspberry-pi/))

Turns an old Raspberry Pi 3 and a monitor into a Home Assistant info display with kiosk browser, MQTT display switch and motion control.

## Files

| File | Purpose |
|---|---|
| [kiosk.service.example](kiosk.service.example) | systemd unit for the kiosk session |
| [labwc-autostart.example](labwc-autostart.example) | Starts Chromium in kiosk mode |
| [configuration.yaml.example](configuration.yaml.example) | Password-less login for the Pi only |
| [dashboard-login-excerpt.py](dashboard-login-excerpt.py) | Dashboard login (excerpt) |
| [display](display) | Switch the display on/off |
| [infodisplay-mqtt.py.example](infodisplay-mqtt.py.example) | Display switch in Home Assistant via MQTT |
| [automation-motion.yaml.example](automation-motion.yaml.example) | Display on when someone walks by |

## Requirements

- Raspberry Pi 3 with Raspberry Pi OS (labwc, `wlr-randr`)
- Home Assistant with an MQTT broker
- Python 3 with `paho-mqtt` 2.x

## Adjust before use

IP addresses (`192.0.2.x` are documentation addresses), `USER_ID`, user `pi`, HDMI output name, entity IDs.

---

⬅️ **Back to the article:** [An info display for Home Assistant on a Raspberry Pi 3](https://www.xabasul.de/en/2026/home-assistant/info-display-home-assistant-raspberry-pi/)

**English** · [Deutsch](README.de.md)

# Making a washing machine and dryer smart

Published: 2026-12-08

📖 **Read the article on the blog:** [Making a washing machine and dryer smart](https://www.xabasul.de/en/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/) ([in German](https://www.xabasul.de/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/))

Home Assistant YAML that detects from a power-monitoring plug when the washing machine is done, then sends a push message or an Alexa announcement.

## Files

| File | Purpose |
|---|---|
| [automation-washer-finished.yaml.example](automation-washer-finished.yaml.example) | Start/end detection from power draw, push message |
| [template-announcement-sensor.yaml.example](template-announcement-sensor.yaml.example) | Template sensor as Alexa trigger |
| [automation-announcement-trigger.yaml.example](automation-announcement-trigger.yaml.example) | Pulses the announcement helper |
| [automation-plug-unreachable.yaml.example](automation-plug-unreachable.yaml.example) | Warns when a plug goes offline |

## Requirements

- Home Assistant 2024.10 or newer (`triggers:`/`actions:` syntax)
- Power-monitoring smart plug
- Helpers `input_boolean.waschmaschine_laeuft` and `input_boolean.waschmaschine_ansage`

## Adjust before use

Entity IDs, `notify.mobile_app_my_phone` and the power thresholds. Watch your own consumption curve first.

---

⬅️ **Back to the article:** [Making a washing machine and dryer smart](https://www.xabasul.de/en/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/)

[English](README.md) · **Deutsch**

# Waschmaschine und Trockner smart machen

Erschienen: 2026-12-08

📖 **Zum Artikel im Blog:** [Waschmaschine und Trockner smart machen](https://www.xabasul.de/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/) ([auf Englisch](https://www.xabasul.de/en/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/))

Home-Assistant-YAML, das über eine Messsteckdose erkennt, wann die Waschmaschine fertig ist, und dann eine Push-Nachricht oder Alexa-Ansage auslöst.

## Dateien

| Datei | Zweck |
|---|---|
| [automation-washer-finished.de.yaml.example](automation-washer-finished.de.yaml.example) | Start/Ende am Stromverbrauch erkennen, Push-Nachricht |
| [template-announcement-sensor.de.yaml.example](template-announcement-sensor.de.yaml.example) | Template-Sensor als Alexa-Auslöser |
| [automation-announcement-trigger.de.yaml.example](automation-announcement-trigger.de.yaml.example) | Setzt den Ansage-Helfer kurz |
| [automation-plug-unreachable.de.yaml.example](automation-plug-unreachable.de.yaml.example) | Warnt, wenn eine Steckdose ausfällt |

## Voraussetzungen

- Home Assistant ab 2024.10 (Syntax `triggers:`/`actions:`)
- Messsteckdose
- Helfer `input_boolean.waschmaschine_laeuft` und `input_boolean.waschmaschine_ansage`

## Vor der Nutzung anpassen

Entitäts-IDs, `notify.mobile_app_mein_handy` und die Schwellwerte. Zuerst die eigene Verbrauchskurve ansehen.

---

⬅️ **Zurück zum Artikel:** [Waschmaschine und Trockner smart machen](https://www.xabasul.de/2026/home-assistant/waschmaschine-trockner-smart-machen-home-assistant/)

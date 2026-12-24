[English](README.md) · **Deutsch**

# TIL: OTOBO-Menüeintrag fehlt, XML nicht in Custom

Veröffentlicht: 2026-12-21

📖 **Den Artikel im Blog lesen:** [TIL: OTOBO-Menüeintrag fehlt, XML nicht in Custom](https://www.xabasul.de/2026/automation/til-otobo-menueintrag-xml-nicht-custom/) ([auf Englisch](https://www.xabasul.de/en/2026/automation/til-otobo-menueintrag-xml-nicht-custom/))

Ein eigener OTOBO-Ticket-Menüeintrag braucht seine SysConfig-XML am richtigen Ort und danach Config-Rebuild und Cache-Leerung.

## Dateien

| Datei | Zweck |
|---|---|
| [MyAction.xml.example](MyAction.xml.example) | SysConfig-XML: Modulregistrierung und Menüeintrag |
| [rebuild.sh.example](rebuild.sh.example) | Config neu bauen und Cache leeren |

## Voraussetzungen

- Eine OTOBO-Installation mit Shell-Zugriff als OTOBO-Benutzer

## Vor der Nutzung anpassen

Aktions- und Menünamen, die Gruppe und den Installationspfad in `rebuild.sh.example`.

---

⬅️ **Zurück zum Artikel:** [TIL: OTOBO-Menüeintrag fehlt, XML nicht in Custom](https://www.xabasul.de/2026/automation/til-otobo-menueintrag-xml-nicht-custom/)

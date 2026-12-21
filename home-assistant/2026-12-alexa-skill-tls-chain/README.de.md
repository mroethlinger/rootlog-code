[English](README.md) · **Deutsch**

# TIL: Alexa-Skill TLS-Handshake-Fehler und Zertifikatskette

Erschienen: 2026-12-17

📖 **Zum Artikel im Blog:** [TIL: Alexa-Skill TLS-Handshake-Fehler und Zertifikatskette](https://www.xabasul.de/2026/home-assistant/til-alexa-skill-tls-kette/) ([auf Englisch](https://www.xabasul.de/en/2026/home-assistant/til-alexa-skill-tls-kette/))

Ein eigener Alexa-Skill scheiterte am TLS-Handshake, weil in der ausgelieferten Kette ein cross-signiertes Zwischenzertifikat fehlte. Die Snippets zeigen die Kette, hängen das fehlende Zertifikat an und erneuern per ACME.

## Dateien

| Datei | Zweck |
|---|---|
| [check-chain.sh](check-chain.sh) | Zeigt die vom Server gesendete Kette |
| [append-cross-cert.sh.example](append-cross-cert.sh.example) | Cross-signiertes Zwischenzertifikat anhängen |
| [lego-ionos.sh.example](lego-ionos.sh.example) | Erneuern per ACME mit IONOS-DNS-Challenge |

## Voraussetzungen

- OpenSSL; lego für die Erneuerung
- Ein Webserver mit eigenem Zertifikat

## Vor der Nutzung anpassen

`example.com`, Dateinamen, E-Mail und ACME-Zugangsdaten (`IONOS_API_KEY`, `EAB_KID`, `EAB_HMAC`) durch eigene Werte ersetzen.

---

⬅️ **Zurück zum Artikel:** [TIL: Alexa-Skill TLS-Handshake-Fehler und Zertifikatskette](https://www.xabasul.de/2026/home-assistant/til-alexa-skill-tls-kette/)

**English** · [Deutsch](README.de.md)

# Scan automatically from the feeder (Paperless-ngx, part 2)

Published: 2026-12-28

📖 **Read the article on the blog:** [Scan automatically from the feeder (Paperless-ngx, part 2)](https://www.xabasul.de/en/2026/automation/paperless-ngx-automatisch-scannen/) ([in German](https://www.xabasul.de/2026/automation/paperless-ngx-automatisch-scannen/))

Watches a network scanner via eSCL (AirScan) and scans into the Paperless-ngx consume folder as soon as paper is put into the feeder. Scans duplex, drops blank pages and runs as a systemd service.

## Files

| File | Purpose |
|---|---|
| [autoscan.py](autoscan.py) | Watch the feeder, scan, build the PDF |
| [autoscan.service.example](autoscan.service.example) | systemd unit |
| [setup.sh.example](setup.sh.example) | Check the printer, packages, user, installation |

## Requirements

- Scanner with eSCL and a document feeder (tested with an HP OfficeJet Pro 8710)
- Running Paperless-ngx with a consume folder
- Debian or Ubuntu with Python 3, `img2pdf` and Pillow

## Adjust before use

`SCANNER_URL` (`192.0.2.50` is a documentation address), time zone and the UID of the service user. Optional environment variables: `CONSUME_DIR` (default `/opt/paperless/consume`), `PREFIX`, `DPI`, `DELAY`, `POLL`, `BLANK`. If the feeder cannot scan both sides, set `scan:Duplex` to `false` in the script.

---

⬅️ **Back to the article:** [Scan automatically from the feeder (Paperless-ngx, part 2)](https://www.xabasul.de/en/2026/automation/paperless-ngx-automatisch-scannen/)

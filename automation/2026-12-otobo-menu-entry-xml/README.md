**English** · [Deutsch](README.de.md)

# TIL: OTOBO menu entry missing, XML not in Custom

Published: 2026-12-21

📖 **Read the article on the blog:** [TIL: OTOBO menu entry missing, XML not in Custom](https://www.xabasul.de/en/2026/automation/til-otobo-menueintrag-xml-nicht-custom/) ([in German](https://www.xabasul.de/2026/automation/til-otobo-menueintrag-xml-nicht-custom/))

A custom OTOBO ticket menu entry needs its SysConfig XML in the right place and a config rebuild plus cache clear afterwards.

## Files

| File | Purpose |
|---|---|
| [MyAction.xml.example](MyAction.xml.example) | SysConfig XML: module registration and menu entry |
| [rebuild.sh.example](rebuild.sh.example) | Rebuild config and clear the cache |

## Requirements

- An OTOBO installation with shell access as the OTOBO user

## Adjust before use

Action and menu names, the group, and the install path in `rebuild.sh.example`.

---

⬅️ **Back to the article:** [TIL: OTOBO menu entry missing, XML not in Custom](https://www.xabasul.de/en/2026/automation/til-otobo-menueintrag-xml-nicht-custom/)

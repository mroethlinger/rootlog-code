# Arbeitsregeln: Code-Repository zu Xabasul's Rootlog (www.xabasul.de)

Snippets, Skripte, YAML und Prompts zu den Blogartikeln. Diese Regeln sind deutsch, der Repo-Inhalt ist zweisprachig.

## Zweisprachigkeit (ein Repo, Englisch zuerst)
- `README.md` = Englisch, `README.de.md` = Deutsch (Root und jeder Artikel-Ordner), oben je eine Umschaltzeile.
- Code, Skripte, YAML: nur einmal, Kommentare und Ordnernamen englisch.
- Prompts mit Fließtext: `name.en.md` und `name.de.md`. Vorlagen: `X.md.example` (EN) und `X.de.md.example`.
- `INDEX.md` nur englisch, Blog-Spalte `EN · DE`.
- Änderungen immer in beiden Sprachen nachziehen.

## Struktur (fest, keine weiteren Ebenen oder Kategorien ohne Rückfrage)
`ai/`, `homelab/`, `home-assistant/`, `automation/`
Ein Ordner je Artikel: `<kategorie>/<JJJJ-MM>-<kurzer-slug>/` (Monat der Veröffentlichung; Slug klein, mit Bindestrichen).

## Pflicht in jedem Artikel-Ordner
- `README.md` und `README.de.md`: Titel + Erscheinungsdatum, sichtbarer Backlink zum Artikel oben (📖, mit Link zur anderen Sprache) und unten (⬅️), Beschreibung (max. 3 Sätze), Voraussetzungen, anzupassende Platzhalter.
- Die Dateien selbst, kommentiert. Muss der Leser Werte eintragen oder die Datei anpassen: Endung `.example`.

## Bei jedem neuen Artikel
1. Ordner anlegen.
2. `INDEX.md`: eine Tabellenzeile, neueste oben (`Datum | Kategorie | Titel & Ordner-Link | Tags/Tools | Blog-Link`).
3. `README.md` und `README.de.md` (Root): nur die 5 neuesten Einträge, Link auf `INDEX.md` bleibt oben.

## Sicherheit und Hygiene (vor jedem Commit prüfen)
- Keine echten IP-Adressen, privaten Domains, Hostnamen, Benutzernamen, API-Keys, Passwörter, Tokens. Nichts aus dem Firmenumfeld.
- Platzhalter: `<DEIN_API_TOKEN>`; IPs nur `192.0.2.0/24` (RFC 5737); Domains `example.com`.
- Prüfbefehl, Treffer einzeln ansehen:
  `git grep --untracked -nIiE '([0-9]{1,3}\.){3}[0-9]{1,3}|passw|token|secret|api[_-]?key|BEGIN .*KEY|\.(local|lan|internal)\b'`
- Keine Binärdateien (Bilder, PDFs, Archive). Diagramme gehören in den Blog.

## Technik
So standardnah wie möglich: POSIX-sh/Bash, Python-Standardbibliothek, sauberes YAML. Keine exotischen Abhängigkeiten.

## Git
Commit und Push nur auf Anweisung.

## Erst bei Veröffentlichung
Das Repo ist öffentlich (seit 2026-12-13). Ein Artikel-Ordner wird erst gepusht, wenn der Artikel erschienen ist.

## Hinweis im Blog
Jeder Artikel mit Ordner bekommt in DE und EN je zwei Absätze (CSS-Klasse `repo-hint`): nach dem ersten Absatz und vor dem KI-Hinweis, mit Link auf den Ordner.

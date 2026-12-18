# Beispiel-Prompts (die guten Versionen)

## Code-Prompt mit Umgebung und Sicherheitsnetz

```text
Windows 11, PowerShell 7. Ich bin Anfänger.
Eingabe: der Ordner C:\Test\Fotos mit JPG-Dateien.
Ausgabe: Jede Datei wird in einen Unterordner Jahr-Monat verschoben,
nach dem Änderungsdatum der Datei.
Vorhandene Dateien dürfen nie überschrieben werden.
Baue einen Testlauf ein, der nur anzeigt, was passieren würde.
Erkläre jeden Abschnitt in einem Satz.
```

## Einen Fehler melden

```text
Ich habe das Skript mit dem Testordner gestartet.
Erwartet: eine Liste der geplanten Verschiebungen.
Passiert: diese Fehlermeldung: [vollständige Meldung einfügen]
Hier die betroffenen Zeilen: [Zeilen einfügen]
Erkläre die Ursache und zeige nur die geänderten Zeilen.
```

## Auftrag an ein Agenten-Werkzeug

```text
In der Datei import.py bricht das Einlesen bei leeren Zeilen ab.
Ändere nur diese Datei. Leere Zeilen sollen übersprungen werden.
Führe danach die vorhandenen Tests aus und nenne mir das Ergebnis.
```

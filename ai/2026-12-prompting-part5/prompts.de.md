# Beispiel-Prompts (die guten Versionen)

## Verkäufe je Produkt zählen (Skript statt Rechnen im Chat)

```text
Ich habe eine Verkaufsliste mit den Spalten 'Datum', 'Produkt', 'Anzahl', 'Preis pro Stück'.
Schreibe mir ein Skript in Python, das die Anzahl der Verkäufe für jedes Produkt zählt und die Ergebnisse in absteigender Reihenfolge ausgibt.
Das Skript soll ich lokal ausführen können.
```

## Vollständiges Beispiel mit Kontrollwerten

```text
Ich will wissen, welche drei Produkte 2026 den meisten Umsatz gebracht haben.
Datei verkauf.csv, Trennzeichen Semikolon, Spalten:
Datum (TT.MM.JJJJ); Produkt (Text); Anzahl (Stück); Preis (Euro, Komma als Dezimalzeichen)
Rückgaben stehen mit negativer Anzahl in der Liste.
Beispielzeilen (erfunden):
03.02.2026;Lampe;2;19,90
05.02.2026;Stuhl;-1;49,00
Schreibe ein Python-Skript, das ich lokal ausführe. Es soll zusätzlich die
Gesamtzahl der gelesenen Zeilen und die Gesamtsumme ausgeben, damit ich prüfen kann.
```

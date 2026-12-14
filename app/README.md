# Olympia-App (Prototyp)

Grafische Auswertung der Daten in `data/`, gebaut mit Streamlit und Plotly.

## Starten
Doppelklick auf `start-app.bat`. Oder im Ordner `olympia-wiki`:

```
python -m streamlit run app/app.py --theme.base light
```

Die App öffnet sich im Browser unter http://localhost:8501. Beenden mit Ctrl+C im Konsolenfenster.

Einmalig nötig: `python -m pip install --user streamlit plotly pandas`

## Ansichten
- **Medaillenspiegel**: gestapelte Balken Gold/Silber/Bronze, plus Tabelle
- **Weltkarte**: Medaillen pro Land
- **Sportarten**: Heatmap Nation × Sportart (alle Medaillen oder nur Gold)
- **Athleten**: erfolgreichste Personen (Teammedaillen zählen pro Mitglied)
- **Resultate**: durchsuchbare Tabelle aller Medaillen
- **Vergleich**: Verlauf ausgewählter Nationen über alle erfassten Spiele (Total oder Gold) und
  Veränderung aller Nationen zwischen den letzten beiden Spielen

Filter links (Spiele, Sportart, Kategorie) wirken auf alle Ansichten; der Vergleich nutzt
Sportart und Kategorie, aber immer alle Jahrgänge.

## Prinzip
Die App liest nur `data/<jahr>_medaillen.csv` und den Überblick aus `wiki/spiele/`. Sie schreibt nichts.
Neue Spiele erscheinen automatisch in der Auswahl, sobald ihre CSV im gleichen Format in `data/` liegt.

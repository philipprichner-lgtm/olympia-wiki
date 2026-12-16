# Olympia-Wiki – Regeln für Claude

Dieses Verzeichnis ist ein LLM-gepflegtes Wiki über die Resultate der Olympischen Winterspiele
(Chamonix 1924 bis Milano Cortina 2026). Claude schreibt und pflegt die Seiten, der Mensch liest
sie in Obsidian (Ordner `olympia-wiki/` als Vault öffnen).

## Ordner

| Ordner      | Inhalt                                             | Wer schreibt?          |
|-------------|----------------------------------------------------|------------------------|
| `raw/`      | Originalquellen (CSV, HTML, PDF), unverändert      | nur hinzufügen, nie ändern |
| `data/`     | bereinigte Daten (CSV / `results.sqlite`)          | Claude, per Skript     |
| `vorlagen/` | Seitenvorlagen                                     | Mensch + Claude        |
| `scripts/`  | Import- und Generierungsskripte (Python)           | Claude                 |
| `wiki/`     | die eigentlichen Wiki-Seiten                       | Claude                 |
| `app/`      | Streamlit-App, liest `data/` (nur lesend)          | Claude                 |

## Oberste Regel: keine Zahl ohne Quelle

- Resultate (Platzierungen, Zeiten, Punkte, Medaillen) **nie aus dem Gedächtnis** schreiben.
  Nur aus Dateien in `raw/` bzw. `data/`.
- Jede Seite mit Resultaten hat einen Abschnitt `## Quellen` mit Datei- und/oder URL-Angabe.
- Fehlt eine Angabe in den Quellen, steht `?` bzw. `unbekannt` – nicht raten.
- Widersprechen sich zwei Quellen: beide Werte nennen, Widerspruch in `wiki/log.md` vermerken.
- Nachträgliche Änderungen (Dopingfälle, Medaillen-Umverteilungen) mit Datum festhalten.

## Namenskonventionen

- Dateinamen: Kleinbuchstaben, Bindestriche, keine Umlaute (`ae`, `oe`, `ue`).
- Spiele: `wiki/spiele/<jahr>-<ort>.md`, z. B. `2026-milano-cortina.md`
- Sportarten: `wiki/sportarten/<sportart>.md`, z. B. `ski-alpin.md`, `biathlon.md`
- Nationen: `wiki/nationen/<land>.md` (deutscher Name), im Frontmatter der IOC-Code
- Athleten: `wiki/athleten/<vorname>-<nachname>.md`
- Links immer als Obsidian-Wikilinks: `[[2026-milano-cortina]]`, `[[schweiz|Schweiz]]`

## Seitenaufbau

Jede Seite beginnt mit YAML-Frontmatter gemäss der passenden Vorlage in `vorlagen/`.
Feld `status`: `stub` (leer) → `entwurf` (gefüllt, ungeprüft) → `geprueft` (mit Quellen abgeglichen).

## Generierte Seiten

Die Spiele-Seiten erzeugt `scripts/build_spiele.py <jahr>` aus `data/` und `scripts/texte/<jahr>-*.md`.
Nie von Hand ändern: Text in `scripts/texte/` anpassen und das Skript neu ausführen.
Neue Spiele: Eintrag in `scripts/spiele_config.py`, dann `import_spiele.py <jahr>` und `build_spiele.py <jahr>`.
Die Nationenseiten (`wiki/nationen/`) und die Nationen-Tabelle in `wiki/index.md` erzeugt
`scripts/build_nationen.py` aus allen `data/`-Dateien; nach jedem Import neu ausführen, nie von Hand ändern.

## Arbeitsabläufe

### Ingest (neue Quelle)
1. Datei nach `raw/` legen (Name: `<quelle>-<inhalt>-<datum>.<ext>`).
2. Daten bereinigen und nach `data/` übernehmen (Ländercodes, Namen vereinheitlichen).
3. Betroffene Wiki-Seiten erstellen oder aktualisieren, Querverweise setzen.
4. Eintrag in `wiki/log.md`.

### Query (Frage an das Wiki)
Antworten zuerst aus `wiki/` und `data/` beantworten, mit Link auf die Seiten.
Lohnende Antworten (z. B. Ranglisten, Vergleiche) als neue Seite ablegen.

### Lint (Qualitätsdurchgang)
Tote Links, Seiten ohne eingehende Links, Seiten ohne Quellen, Widersprüche zwischen
Seiten und `data/`, Medaillenspiegel-Summen prüfen. Ergebnis in `wiki/log.md`.

## Besonderheiten

- Historische Nationen sauber trennen: URS, EUN (1992), GDR/FRG, TCH, YUG, ROC/OAR, AIN (2026).
- 1924 bis 1936 gab es Disziplinen, die heute nicht mehr olympisch sind (Militärpatrouille u. a.).
- Eiskunstlauf 1908/1920 und Eishockey 1920 fanden an Sommerspielen statt – nur erwähnen, nicht zählen.

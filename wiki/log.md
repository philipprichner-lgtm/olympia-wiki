# Änderungsprotokoll

## 2026-12-14
- Grundgerüst angelegt: Ordner, Regeln (`CLAUDE.md`), Vorlagen, Index, Stubs für alle 25 Winterspiele.
- Noch keine Resultate erfasst – alle Seiten `status: stub`.

## 2026-12-14 – Ingest Milano Cortina 2026
- Quellen nach `raw/` (siehe `raw/QUELLEN.md`): Wikipedia-Medaillenspiegel und Medaillengewinner-Liste.
- `scripts/import_2026.py` → `data/2026_medaillen.csv` (349 Einträge, 116 Wettbewerbe) und
  `data/2026_medaillenspiegel.csv` (30 Einträge inkl. AIN).
- Prüfung bestanden: Medaillen pro Nation aus der Gewinnerliste = Medaillenspiegel; Totale 116 / 118 / 115 = 349.
- `scripts/build_2026.py` → `wiki/spiele/2026-milano-cortina.md`, Status `entwurf`.
- Offen: Ränge ab Platz 4, Zeiten und Punkte; Nationen- und Sportartseiten (Links ins Leere);
  Abgleich mit offiziellen IOC-Resultaten (dann Status `geprueft`).

## 2026-12-14 – App-Prototyp
- `app/app.py` (Streamlit + Plotly): Medaillenspiegel, Weltkarte, Heatmap Sportarten, Athleten, Resultate-Suche.
- Liest nur `data/*_medaillen.csv`; Start mit `app/start-app.bat`. Geprüft im Browser mit den Daten 2026.

## 2026-12-14 – Ingest Peking 2022
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2022 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 328 Einträge, 109 Wettbewerbe, Medaillen pro Nation = Medaillenspiegel; Totale 109 / 109 / 110 = 328.
- Nachträgliche Änderung berücksichtigt: Eiskunstlauf-Teamwettbewerb, Neuverteilung durch die ISU am 2024-01-30 (USA Gold, JPN Silber, ROC Bronze).
- **Widerspruch zwischen Quellen:** Der Artikel zum Medaillenspiegel nennt 31.1.–20.2.2022 und 2871 Athleten,
  der Hauptartikel nennt Eröffnung 4.2., Schluss 20.2. und 2880 Athleten. Übernommen: Hauptartikel, beide auf der Seite genannt.
- Skripte verallgemeinert: `import_spiele.py` / `build_spiele.py` + `spiele_config.py` + `scripts/texte/`.
  2026 neu erzeugt: Daten identisch, Seite bis auf die Quellenzeile identisch. Alte Skripte `*_2026.py` entfernt.
- App: neue Länder (HUN, SVK, BLR, UKR, ROC→RUS auf der Karte), Kategorie «Open».

## 2026-12-14 – App: Vergleich über die Jahre
- Neuer Tab «Vergleich»: Verlauf pro Nation (max. 8, Total oder Gold) und Veränderung zwischen den letzten beiden Spielen.
- Respektiert die Filter Sportart/Kategorie; Jahre, in denen eine Sportart fehlt, werden ausgelassen. ROC und AIN werden nicht zusammengezählt.
- Im Browser geprüft mit 2022/2026 (z. B. Schweiz 15 → 23, Italien +13).

## 2026-12-14 – Ingest Pyeongchang 2018
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2018 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 307 Einträge, 102 Wettbewerbe, 30 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 103 / 102 / 102 = 307.
- Nachträgliche Änderung berücksichtigt: Curling Mixed Doubles, Bronze am 2018-02-22 von OAR an NOR.
- **Widerspruch zwischen Quellen:** Der Artikel zum Medaillenspiegel nennt 2833 Athleten aus 92 Nationen,
  der Hauptartikel (Infobox) 2899 Athleten aus 93 Nationen. Übernommen: Hauptartikel, beide auf der Seite genannt.
- Einordnung: Rodeln «Doubles» als Kategorie «Open» geführt (wie 2022), auf der Seite vermerkt.
- Konfiguration: neue Nationen OAR und LIE, Schreibweisen 2018 (z. B. «Ladies' singles», «Pairs skating»).
- App: OAR→RUS und LIE auf der Karte.

## 2026-12-14 – Ingest Sotschi 2014
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2014 (Gewinnerliste per SHA-256 geprüft),
  dazu die Biathlon-Staffeln aus den Einzelartikeln.
- **Widerspruch zwischen Quellen:** Die Gewinnerliste zeigt die Biathlon-Staffeln im alten Stand (Männer: RUS Gold;
  Frauen: Silber leer, NOR Bronze). Medaillenspiegel und Einzelartikel zeigen die Neuverteilungen vom 2022-05-19
  (Frauen: NOR Silber, CZE Bronze) und 2025-09-19 (Männer: GER, AUT, NOR). Übernommen: offizieller Stand.
  Neu in `import_spiele.py`: Korrekturdatei ersetzt ganze Wettbewerbe (Eintrag `korrekturen` in `spiele_config.py`).
- Prüfung bestanden: 295 Einträge, 98 Wettbewerbe, 26 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 99 / 97 / 99 = 295.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 2873 Athleten, Hauptartikel 2865. Übernommen: Hauptartikel.
- Import: Paare «A / B» im Eiskunstlauf-Teamwettbewerb werden als Einzelnamen geführt; Übersetzungen ohne Gross-/Kleinschreibung.
  2018, 2022, 2026 danach neu importiert: Daten byte-genau unverändert.
- App: RUS und CRO auf der Karte.

## 2026-12-14 – Ingest Vancouver 2010
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2010 (Gewinnerliste per SHA-256 geprüft),
  dazu die Biathlon-Staffel der Männer aus dem Einzelartikel.
- **Widerspruch zwischen Quellen:** Die Gewinnerliste zeigt in der Biathlon-Staffel der Männer noch RUS Bronze;
  Medaillenspiegel und Einzelartikel zeigen die Neuverteilung an SWE (IOC, 2025-09-19). Übernommen: offizieller Stand.
  Der Massenstart (Fourcade, Hurajt, Sumann) war in der Liste bereits nachgeführt.
- Prüfung bestanden: 258 Einträge, 86 Wettbewerbe, 26 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 86 / 87 / 85 = 258.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 2632 Athleten, Hauptartikel 2619. Übernommen: Hauptartikel.
- Konfiguration: Schreibweisen 2010 (Distanzen im Namen) auf dieselben deutschen Namen wie in den anderen Jahren abgebildet.
  2014–2026 danach neu importiert: Daten byte-genau unverändert.

## 2026-12-14 – Ingest Turin 2006
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2006 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 252 Einträge, 84 Wettbewerbe, 26 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 84 / 84 / 84 = 252.
- Nachträgliche Änderungen: nur Disqualifikation Pyleva (Biathlon Einzel Frauen, während der Spiele), in beiden Quellen nachgeführt.
  IOC-Nachtests (gemeldet Dezember 2017) ohne positive Fälle; österreichischer Dopingskandal ohne Medaillenänderung.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 2508 Athleten, Hauptartikel 2563. Übernommen: Hauptartikel.
- Rodeln Doppelsitzer: Quelle nennt «Men's doubles», deshalb Kategorie Männer (2010–2018 «Open»).
- Konfiguration: Schreibweisen 2006 ergänzt; 2010–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Salt Lake City 2002
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 2002 (Gewinnerliste per SHA-256 geprüft).
  Extraktion angepasst: Bob-Zellen nennen die Nation mit Schlittennummer («Germany (GER-1)»), Wettbewerbsnamen tragen Fussnoten.
- Prüfung bestanden: 234 Einträge, 78 Wettbewerbe, 24 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 80 / 76 / 78 = 234.
- Nachträgliche Änderungen (Mühlegg, Lazutina, Danilova, Baxter; doppeltes Gold Paarlauf und Verfolgung Männer)
  sind in beiden Quellen nachgeführt; keine Korrekturdatei nötig.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 2399 Athleten / 77 Nationen, Hauptartikel 2409 / 78. Übernommen: Hauptartikel.
- Konfiguration: Skispringen ohne Geschlechtsangabe → Männer; Schreibweisen 2002 ergänzt.
  2006–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Nagano 1998
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1998 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 205 Einträge, 68 Wettbewerbe, 24 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 69 / 68 / 68 = 205.
- Keine nachträglichen Medaillenänderungen (Rebagliati: Disqualifikation aufgehoben).
- **Abweichende Eckdaten:** Hauptartikel 2180 Athleten, IOC-Website laut Medaillenspiegel-Artikel 2176. Übernommen: 2180.
- Konfiguration: Schreibweisen 1998 ergänzt (Biathlon nur mit Distanz, Tausendertrennzeichen im Eisschnelllauf).
  2002–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Lillehammer 1994
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1994 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 183 Einträge, 61 Wettbewerbe, 22 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 61 / 61 / 61 = 183.
- Keine nachträglichen Medaillenänderungen, keine Gleichstände.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1737 Athleten, Hauptartikel 1738. Übernommen: Hauptartikel.
- Konfiguration: Nation Usbekistan (UZB) ergänzt, auch in der App-Weltkarte; Schreibweisen 1994 ergänzt.
  1998–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Albertville 1992
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1992 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 171 Einträge, 57 Wettbewerbe, 20 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 57 / 58 / 56 = 171.
- Gleichstand Riesenslalom Frauen (Wachter / Roffe): 2× Silber, keine Bronze. Keine nachträglichen Medaillenänderungen.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1801 Athleten, Hauptartikel 1802. Übernommen: Hauptartikel.
- Historische Nationen EUN (Vereintes Team) und TCH (Tschechoslowakei) neu, getrennt geführt; nicht auf der Weltkarte.
  Dazu Luxemburg (LUX) und Nordkorea (PRK), auch in der App-Weltkarte.
  1994–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Calgary 1988
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1988 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 138 Einträge, 46 Wettbewerbe, 17 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 46 / 46 / 46 = 138.
- Keine nachträglichen Medaillenänderungen, keine Gleichstände.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1423 Athleten, Hauptartikel 1426. Übernommen: Hauptartikel.
- Historische Nationen URS, GDR, FRG und YUG neu, getrennt geführt; nicht auf der Weltkarte.
  Schreibweise «20 kilometre freestyle» ergänzt. 1992–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-14 – Ingest Sarajevo 1984
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1984 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 117 Einträge, 39 Wettbewerbe, 17 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 39 / 39 / 39 = 117.
- Keine nachträglichen Medaillenänderungen, keine Gleichstände.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1272 Athleten, Hauptartikel 1273. Übernommen: Hauptartikel.
- Schreibweisen 1984 ergänzt (Langlauf ohne Stilangabe, «1,000 metres» usw., Eiskunstlauf «Men»/«Ladies»).
  1988–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Lake Placid 1980
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1980 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 115 Einträge, 38 Wettbewerbe, 19 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 38 / 39 / 38 = 115.
- Gleichstände Normalschanze (2× Silber) und 1000 m Eisschnelllauf Männer (2× Bronze). Keine nachträglichen Medaillenänderungen.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1072 Athleten, Hauptartikel 1073. Übernommen: Hauptartikel.
- Schreibweise «Ice Hockey» ergänzt. 1984–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Innsbruck 1976
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1976 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 111 Einträge, 37 Wettbewerbe, 16 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 37 / 37 / 37 = 111.
- **Nachträgliche Änderung:** Galina Kulakova (URS) nach Platz 3 über 5 km Langlauf wegen Ephedrin disqualifiziert
  (erste aberkannte Medaille an Winterspielen); Bronze bei Nina Baldycheva. Datum in der Quelle nicht angegeben.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1123 Athleten, Hauptartikel 1129. Übernommen: Hauptartikel.
- Schreibweise «4×10 km» (ohne Leerzeichen) ergänzt. 1980–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Sapporo 1972
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1972 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 105 Einträge, 35 Wettbewerbe, 17 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 36 / 34 / 35 = 105.
- Gleichstand Rodeln Doppelsitzer: zwei Gold (GDR, ITA), kein Silber.
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1006 Athleten, Hauptartikel 1010. Übernommen: Hauptartikel.
- Schreibweisen «3×5 km» und «10000 metres» ergänzt. 1976–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Grenoble 1968
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1968 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 106 Einträge, 35 Wettbewerbe, 15 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 35 / 39 / 32 = 106.
- Gleichstände Eisschnelllauf: Männer 500 m und 1500 m je 2 Silber, Frauen 500 m 3 Silber; dort keine Bronze.
- Keine nachträglichen Medaillenänderungen in den Quellen (Disqualifikationen Schranz und DDR-Rodlerinnen erfolgten während der Spiele).
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel Beginn 4. Februar und 1158 Athleten, Hauptartikel 6. Februar und 1163. Übernommen: Hauptartikel.
- Nation Rumänien (ROU) in Config und App-Weltkarte ergänzt. 1972–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Innsbruck 1964
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1964 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 104 Einträge, 34 Wettbewerbe, 14 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 34 / 39 / 31 = 104.
- **Nachträgliche Änderungen Paarlauf:** 1966 Disqualifikation Kilius/Bäumler (EUA), 1987 Silber zurück,
  Dezember 2013 IOC-Klärung: Silber EUA und CAN, Bronze USA. Daten entsprechen diesem Stand.
- **Widerspruch Paarlauf:** Profivertrag laut Medaillenspiegel-Artikel «während», laut Hauptartikel «vor» den Spielen unterschrieben.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 1091 Athleten, Hauptartikel 1095. Übernommen: Hauptartikel.
- Neue historische Nation Gesamtdeutsche Mannschaft (EUA) in Config und App (eigene Reihe, nicht mit DDR/BR Deutschland/Deutschland zusammengezählt);
  DDR und BR Deutschland im App-Vergleich jetzt erst ab 1968.
- Schreibweisen «3 x 5 km relay» und Nordische Kombination «Men's» ergänzt. 1968–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Squaw Valley 1960
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1960 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 81 Einträge, 27 Wettbewerbe, 14 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 28 / 26 / 27 = 81.
- Gleichstand Eisschnelllauf 1500 m Männer: zwei Gold (NOR, URS), kein Silber.
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 665 Athleten, Hauptartikel 666. Übernommen: Hauptartikel.
- Skispringen 1960 ohne Schanzenangabe in der Quelle: als «Einzel» übersetzt (nicht als Normal- oder Grossschanze).
- Schreibweisen «4 × 10 km relay», «3 × 5 km relay» ergänzt. 1964–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Cortina d'Ampezzo 1956
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1956 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 72 Einträge, 24 Wettbewerbe, 13 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 25 / 23 / 24 = 72.
- Gleichstand Eisschnelllauf 1500 m Männer: zwei Gold (beide URS), kein Silber.
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Medaillenspiegel-Artikel 821 Athleten, Hauptartikel 825. Übernommen: Hauptartikel.
- Bob-Schlittennamen («Italy I», «Switzerland I», «USA I») bei der Extraktion aus der Athletenspalte entfernt.
- App-Titel liest den Ortsnamen jetzt aus dem Frontmatter der Spiele-Seite («Cortina d'Ampezzo» statt «Cortina Dampezzo»).
- Schreibweisen Eiskunstlauf «Men's» / «Ladies'» ergänzt. 1960–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Oslo 1952
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1952 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 67 Einträge, 22 Wettbewerbe, 13 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 22 / 22 / 23 = 67.
- Gleichstand Eisschnelllauf 500 m Männer: zwei Bronze (CAN, NOR).
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Athleten 694 (Medaillenspiegel-Artikel) vs. 693 (Hauptartikel); Sportarten «6» vs. «4 (8 Disziplinen)». Übernommen: Hauptartikel.
- Deutschland 1952 wie in der Quelle als «Germany» (GER) = Deutschland geführt; laut Hauptartikel nur westdeutsche Athleten.
  App: Deutschland jetzt mit zwei Zeiträumen (bis 1952, ab 1992), Gesamtdeutsche Mannschaft 1956–1964.
- Eisschnelllauf ohne Geschlechtsangabe als Männer zugeordnet (Frauen laut Quelle erst ab 1960). Schreibweisen «18 km», «4×10 km relay» ergänzt.
  1956–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest St. Moritz 1948
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1948 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 68 Einträge, 22 Wettbewerbe, 13 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 22 / 24 / 22 = 68.
- Gleichstände: Abfahrt Männer zwei Bronze (beide SUI); Eisschnelllauf 500 m Männer drei Silber, keine Bronze. NOR und SWE gemeinsam Rang 1.
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Athleten 669 (Medaillenspiegel-Artikel) vs. 671 (Hauptartikel). Übernommen: Hauptartikel.
- Deutschland und Japan nicht eingeladen. App: Deutschland-Zeitraum auf 1952 und ab 1992 gesetzt, 1948 bleibt leer.
- Langlauf ohne Geschlechtsangabe als Männer zugeordnet (Frauen laut Quelle erst ab 1952). Schreibweise Skeleton «Men's individual» ergänzt.
  1952–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Garmisch-Partenkirchen 1936
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1936 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 51 Einträge, 17 Wettbewerbe, 11 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 17 / 17 / 17 = 51.
- Keine Gleichstände, keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Athleten 646 (Medaillenspiegel-Artikel) vs. 672 (Infobox); Nationen 28 (Infobox, Medaillenspiegel-Artikel) vs. «49» im Fliesstext des Hauptartikels. Übernommen: Infobox.
- Deutschland 1936 als GER = Deutschland. App: Deutschland-Zeitraum 1936, 1952 und ab 1992 (1928/1932 beim Ingest dieser Jahre ergänzen).
  1948–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest Lake Placid 1932
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1932 (Gewinnerliste per SHA-256 geprüft).
- Prüfung bestanden: 42 Einträge, 14 Wettbewerbe, 10 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 14 / 14 / 14 = 42.
- Keine Gleichstände, keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Schlussdatum 13. Februar (Infobox) vs. 15. Februar (Medaillenspiegel-Artikel). Übernommen: Infobox; laut Hauptartikel fand der Bob zwei Tage nach der Schlussfeier statt.
- App: Deutschland-Zeitraum auf 1932–1936, 1952 und ab 1992 erweitert.
  1936–2026 danach neu importiert, Daten byte-genau unverändert.

## 2026-12-16 – Ingest St. Moritz 1928
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1928 (Gewinnerliste per SHA-256 geprüft; die Hinweiszeile «competition was cancelled» zur 10 000 m vor dem Schreiben entfernt).
- Prüfung bestanden: 41 Einträge, 13 Wettbewerbe mit Medaillen, 12 Nationen, Medaillen pro Nation = Medaillenspiegel; Totale 14 / 12 / 15 = 41.
- Eisschnelllauf 10 000 m Männer abgebrochen (tauendes Eis), keine Medaillen; IOC-Entscheid zugunsten Jaffee von der ISU aufgehoben, US-Protest zu spät. Config: 13 Wettbewerbe mit Medaillen, neues Feld `ohne_medaillen`, das `build_spiele.py` auf der Seite ausgibt.
- Gleichstände 500 m Männer: 2 Gold, kein Silber, 3 Bronze.
- Keine nachträglichen Medaillenänderungen in den Quellen.
- **Widerspruch Eckdaten:** Athleten 464 (Medaillenspiegel-Artikel) vs. 467 (Infobox). Übernommen: Infobox.
- Neue Zuordnung: Bob «Five-man» = Fünferbob (Männer). App: Deutschland-Zeitraum 1928–1936, 1952, ab 1992.
  1932–2026 danach neu importiert, Daten byte-genau unverändert; alle Spiele-Seiten neu gebaut, unverändert.

## 2026-12-16 – Ingest Chamonix 1924
- Quellen nach `raw/`: Wikipedia-Medaillenspiegel und Medaillengewinner 1924 (Gewinnerliste per SHA-256 geprüft; Curling-Silber-Zelle mit zwei schwedischen Teams vor dem Schreiben in zwei Zeilen aufgeteilt).
- Prüfung bestanden mit zwei dokumentierten Abweichungen (neues Config-Feld `abweichungen`, von `import_spiele.py` berücksichtigt): 50 Einträge, 16 Wettbewerbe; Medaillenspiegel 11 Einträge, Totale 17 / 16 / 17 = 50.
- **Widerspruch Curling-Silber:** Gewinnerliste (laut ihr wie offizieller Bericht und IOC-Datenbank) zwei schwedische Silber-Teams; Medaillenspiegel 1 Silber für SWE. Beide Werte auf der Seite genannt.
- **Alpinismus-Gold «Mixed team» (ZZX):** nur im Medaillenspiegel (Everest-Expedition 1922, kein Wettbewerb). Nation «Gemischtes Team» ergänzt, ohne Link und ohne Karte.
- **Nachträgliche Änderung 12.09.1974:** Skispringen Bronze von Thorleif Haug (NOR) zu Anders Haugen (USA), Rechenfehler. Widerspruch: Haugens Alter 85 (Hauptartikel) vs. 83 (Medaillenspiegel-Artikel).
- Curling und Militärpatrouille laut IOC (2006) offiziell; Militärpatrouille als eigene Sportart geführt (IOC heute: Biathlon).
- **Widerspruch Eckdaten:** Athleten 304 (Infobox), 258 (IOC/Gewinnerliste), 313 (Sports-Reference), 291 (Mallon), 293 (offizieller Bericht); Schluss 5. vs. 4. Februar; Sportarten 5 vs. 9. Übernommen: Infobox.
- Import: «Alternates:» in den Athletenlisten wird zu «Ersatz:». Neue Zuordnungen: Militärpatrouille, Mehrkampf.
  1928–2026 danach neu importiert, Daten byte-genau unverändert; alle Spiele-Seiten neu gebaut.

## 2026-12-16 – Nationenseiten
- Neues Skript `scripts/build_nationen.py`: 49 Seiten in `wiki/nationen/` (alle Nationen mit mindestens einer Medaille; ohne AIN und das Gemischte Team 1924), dazu die Nationen-Tabelle in `wiki/index.md`.
- Inhalt je Seite: Medaillen nach Spielen (aus den Medaillenspiegeln), Medaillen nach Sportart und die 10 erfolgreichsten Athleten (aus den Gewinnerlisten), Gastgeber-Spiele, Verweise auf historisch verwandte, getrennt gezählte Einträge.
- Prüfung: Summe aller Seiten = Summe aller Medaillenspiegel ohne AIN/ZZX (1287 / 1286 / 1275). Einzige Abweichung Sportarten vs. Spiegel: Schweden 1924 (Curling-Silber), auf der Seite erklärt.
- Alle Nationen-Links der Spiele-Seiten führen jetzt auf bestehende Seiten; offen sind nur noch die Sportarten-Seiten.

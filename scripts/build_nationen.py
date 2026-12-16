"""Erzeugt wiki/nationen/<nation>.md für jede Nation mit mindestens einer Medaille
und ersetzt den Abschnitt «## Nationen» in wiki/index.md.

Aufruf (im Ordner olympia-wiki):  python scripts/build_nationen.py
Alles kommt aus data/<jahr>_*.csv; die Seiten werden komplett neu geschrieben, nie von Hand ändern.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

from spiele_config import OHNE_RANG, REIHENFOLGE, SPIELE, slug

ROOT = Path(__file__).resolve().parent.parent
ZIEL = ROOT / "wiki" / "nationen"
KEINE_SEITE = OHNE_RANG | {"ZZX"}  # AIN (nicht gewertet), ZZX (Alpinismus-Preis 1924, keine Nation)
TOP_ATHLETEN = 10

# Historisch verwandte Einträge, die laut CLAUDE.md getrennt geführt werden
VERWANDT = {
    "GER": ["EUA", "FRG", "GDR"], "EUA": ["GER", "FRG", "GDR"],
    "FRG": ["GDR", "EUA", "GER"], "GDR": ["FRG", "EUA", "GER"],
    "URS": ["EUN", "RUS"], "EUN": ["URS", "RUS"],
    "RUS": ["URS", "EUN", "OAR", "ROC"], "OAR": ["RUS", "ROC"], "ROC": ["RUS", "OAR"],
    "TCH": ["CZE", "SVK"], "CZE": ["TCH"], "SVK": ["TCH"],
    "YUG": ["SLO", "CRO"], "SLO": ["YUG"], "CRO": ["YUG"],
}


def lesen(datei):
    with datei.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def frontmatter_wert(text, feld):
    m = re.search(rf"^{feld}:\s*(.+)$", text, re.M)
    return m.group(1).strip() if m else ""


def main():
    spiegel, medaillen, seiten, gastgeber = {}, {}, {}, defaultdict(list)
    for j in REIHENFOLGE:
        if j not in SPIELE:
            continue
        spiegel[j] = lesen(ROOT / "data" / f"{j}_medaillenspiegel.csv")
        medaillen[j] = lesen(ROOT / "data" / f"{j}_medaillen.csv")
        seite = ROOT / "wiki" / "spiele" / f"{SPIELE[j]['slug']}.md"
        seiten[j] = (SPIELE[j]["slug"], f"{j} {SPIELE[j]['ort']}")
        if seite.exists():
            gastgeber[frontmatter_wert(seite.read_text(encoding="utf-8"), "land")].append(j)

    namen = {}
    for j in spiegel:
        for s in spiegel[j]:
            namen[s["nation_ioc"]] = s["nation"]
    ZIEL.mkdir(parents=True, exist_ok=True)
    uebersicht = []
    for ioc, name in sorted(namen.items(), key=lambda x: x[1]):
        if ioc in KEINE_SEITE:
            continue
        uebersicht.append(seite_schreiben(ioc, name, spiegel, medaillen, seiten, gastgeber, namen))
    index_nachfuehren(uebersicht)
    print(f"geschrieben: {len(uebersicht)} Nationenseiten in wiki/nationen")


def seite_schreiben(ioc, name, spiegel, medaillen, seiten, gastgeber, namen):
    zeilen = [(j, s) for j in spiegel for s in spiegel[j] if s["nation_ioc"] == ioc]
    tot = [sum(int(s[k]) for _, s in zeilen) for k in ("gold", "silber", "bronze", "total")]
    eigene = [(j, r) for j in medaillen for r in medaillen[j] if r["nation_ioc"] == ioc]

    out = ["---", "typ: nation", f"name: {name}", f"ioc_code: {ioc}", "fruehere_codes: []",
           f"medaillen_gold: {tot[0]}", f"medaillen_total: {tot[3]}",
           "status: entwurf", "---", f"# {name}", ""]
    erste, letzte = zeilen[0][0], zeilen[-1][0]
    out.append(f"{name} (IOC-Code {ioc}) gewann an Olympischen Winterspielen insgesamt "
               f"**{tot[0]} Gold, {tot[1]} Silber und {tot[2]} Bronze ({tot[3]} Medaillen)**, "
               f"verteilt auf {len(zeilen)} Spiele zwischen {erste} und {letzte}. "
               "Gezählt sind nur Spiele mit Medaillen; die Zahlen stammen aus den Medaillenspiegeln in `data/`.")
    if name in gastgeber:
        out.append("\n**Gastgeber:** " + ", ".join(f"[[{seiten[j][0]}|{seiten[j][1]}]]"
                                                    for j in gastgeber[name]))
    if ioc in VERWANDT:
        verw = [f"[[{slug(namen[c])}|{namen[c]}]] ({c})" for c in VERWANDT[ioc] if c in namen]
        if verw:
            out.append("\n**Siehe auch** (historisch verwandt, getrennt gezählt): " + ", ".join(verw))

    out += ["", "## Medaillen nach Spielen", "",
            "| Spiele | Rang | Gold | Silber | Bronze | Total |",
            "|--------|-----:|-----:|-------:|-------:|------:|"]
    for j, s in zeilen:
        out.append(f"| [[{seiten[j][0]}\\|{seiten[j][1]}]] | {s['rang']} | {s['gold']} | {s['silber']} "
                   f"| {s['bronze']} | {s['total']} |")
    out.append(f"| **Total** | | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** |")
    beste = max(zeilen, key=lambda x: (int(x[1]["gold"]), int(x[1]["silber"]), int(x[1]["bronze"])))
    out.append(f"\nErfolgreichste Spiele nach Medaillenspiegel-Sortierung: [[{seiten[beste[0]][0]}|"
               f"{seiten[beste[0]][1]}]] ({beste[1]['gold']} Gold, {beste[1]['total']} Medaillen).")

    # Sportarten aus den Gewinnerlisten
    sport = defaultdict(lambda: [0, 0, 0])
    for _, r in eigene:
        sport[r["sportart"]][["Gold", "Silber", "Bronze"].index(r["medaille"])] += 1
    out += ["", "## Medaillen nach Sportart", "",
            "| Sportart | Gold | Silber | Bronze | Total |",
            "|----------|-----:|-------:|-------:|------:|"]
    for sp, v in sorted(sport.items(), key=lambda x: (-x[1][0], -x[1][1], -x[1][2], x[0])):
        out.append(f"| [[{slug(sp)}\\|{sp}]] | {v[0]} | {v[1]} | {v[2]} | {sum(v)} |")
    summe = [sum(v[i] for v in sport.values()) for i in range(3)]
    if summe != tot[:3]:
        abw = [j for j in spiegel if SPIELE[j].get("abweichungen", {}).get(ioc)]
        out.append(f"\nDiese Tabelle zählt die Gewinnerlisten ({summe[0]}/{summe[1]}/{summe[2]}); "
                   f"sie weicht vom Medaillenspiegel ({tot[0]}/{tot[1]}/{tot[2]}) ab, weil sich die "
                   "Quellen widersprechen: " + ", ".join(f"[[{seiten[j][0]}|{j}]]" for j in abw) +
                   " (Details auf der Spiele-Seite).")

    # Athleten: jede Nennung in einer Medaillenzeile zählt, auch in Teams
    ath = defaultdict(lambda: [0, 0, 0, set()])
    for j, r in eigene:
        for n in (x.strip() for x in r["athleten"].split(";")):
            if n and n != "Ersatz:":
                a = ath[n]
                a[["Gold", "Silber", "Bronze"].index(r["medaille"])] += 1
                a[3].add(j)
    top = sorted(ath.items(), key=lambda x: (-x[1][0], -x[1][1], -x[1][2], x[0]))[:TOP_ATHLETEN]
    out += ["", "## Erfolgreichste Athleten", "",
            f"Die {len(top)} Athletinnen und Athleten mit den meisten Medaillen (sortiert nach Gold, Silber, "
            "Bronze), Teamwettbewerbe eingeschlossen. Namen wie in den Quellen; unterschiedliche "
            "Schreibweisen derselben Person werden nicht zusammengeführt.", "",
            "| Athlet/in | Gold | Silber | Bronze | Total | Spiele |",
            "|-----------|-----:|-------:|-------:|------:|--------|"]
    for n, (g, s, b, jahre) in top:
        out.append(f"| {n} | {g} | {s} | {b} | {g + s + b} | {', '.join(str(j) for j in sorted(jahre))} |")

    out += ["", "## Quellen", "",
            "- Medaillenspiegel: `data/<jahr>_medaillenspiegel.csv`, Sportarten und Athleten: "
            "`data/<jahr>_medaillen.csv`; Herkunft je Jahr siehe `raw/QUELLEN.md` und die Spiele-Seiten.",
            "- Seite erzeugt mit `scripts/build_nationen.py`, nicht von Hand ändern.", ""]
    (ZIEL / f"{slug(name)}.md").write_text("\n".join(out), encoding="utf-8")
    return name, ioc, tot


def index_nachfuehren(uebersicht):
    p = ROOT / "wiki" / "index.md"
    text = p.read_text(encoding="utf-8")
    zeilen = ["## Nationen", "",
              "Alle Nationen mit mindestens einer Medaille, sortiert nach Gold, Silber, Bronze "
              "(historische Nationen getrennt). Erzeugt von `scripts/build_nationen.py`.", "",
              "| Nation | IOC | Gold | Silber | Bronze | Total |",
              "|--------|-----|-----:|-------:|-------:|------:|"]
    for name, ioc, t in sorted(uebersicht, key=lambda x: (-x[2][0], -x[2][1], -x[2][2], x[0])):
        zeilen.append(f"| [[{slug(name)}\\|{name}]] | {ioc} | {t[0]} | {t[1]} | {t[2]} | {t[3]} |")
    neu, n = re.subn(r"## Nationen\n.*?(?=\n## )", "\n".join(zeilen) + "\n", text, flags=re.S)
    if n != 1:
        sys.exit("Abschnitt «## Nationen» in wiki/index.md nicht gefunden")
    p.write_text(neu, encoding="utf-8")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()

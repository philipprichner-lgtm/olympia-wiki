"""Erzeugt wiki/spiele/<jahr>-<ort>.md aus data/<jahr>_*.csv und scripts/texte/<jahr>-*.md.

Aufruf (im Ordner olympia-wiki):  python scripts/build_spiele.py 2022
Die Seite wird komplett neu geschrieben: Text in scripts/texte/ ändern, nie in der Seite selbst.
  <jahr>-kopf.md            Frontmatter, Titel, Einleitung, Abschnitt «Überblick»
  <jahr>-besonderheiten.md  Aufzählung für «Besonderheiten»
  <jahr>-quellen.md         (optional) zusätzliche Quellen
"""
import csv
import sys
from collections import OrderedDict
from pathlib import Path

from spiele_config import (OHNE_RANG, REIHENFOLGE, SPIELE, quelle_gewinner, quelle_spiegel,
                           slug)

ROOT = Path(__file__).resolve().parent.parent
TEXTE = Path(__file__).resolve().parent / "texte"
TEAM_NAMEN_MAX = 4  # bis zu so vielen Mitgliedern werden Namen auf der Seite gezeigt


def link(nation):
    return f"[[{slug(nation)}\\|{nation}]]"


def eintrag(r):
    namen = [n.strip() for n in r["athleten"].split(";")]
    if len(namen) == 1:
        return f"{namen[0]} ({r['nation_ioc']})"
    if len(namen) <= TEAM_NAMEN_MAX:
        return f"{r['nation']}: {', '.join(namen)}"
    return f"{r['nation']} ({len(namen)} Mitglieder)"


def navigation(jahr):
    """← vorherige Spiele · Übersicht · nächste Spiele →, nach vorhandenen Wiki-Seiten."""
    def seite(j):
        treffer = sorted((ROOT / "wiki" / "spiele").glob(f"{j}-*.md"))
        return treffer[0].stem if treffer else None
    def name(j, s):
        # Ortsname aus der Config (z. B. «Cortina d'Ampezzo»), sonst aus dem Dateinamen
        if j in SPIELE:
            return f"{j} {SPIELE[j]['ort']}"
        return s.replace('-', ' ', 1).replace('-', ' ').title()
    i = REIHENFOLGE.index(jahr)
    teile = []
    if i > 0 and (s := seite(j := REIHENFOLGE[i - 1])):
        teile.append(f"← [[{s}|{name(j, s)}]]")
    teile.append("[[index|Übersicht]]")
    if i + 1 < len(REIHENFOLGE) and (s := seite(j := REIHENFOLGE[i + 1])):
        teile.append(f"[[{s}|{name(j, s)}]] →")
    return " · ".join(teile)


def main(jahr):
    cfg = SPIELE[jahr]
    with (ROOT / "data" / f"{jahr}_medaillenspiegel.csv").open(encoding="utf-8") as f:
        spiegel = list(csv.DictReader(f))
    with (ROOT / "data" / f"{jahr}_medaillen.csv").open(encoding="utf-8") as f:
        medaillen = list(csv.DictReader(f))

    kopf = (TEXTE / f"{jahr}-kopf.md").read_text(encoding="utf-8").rstrip()
    kopf = kopf.replace("\n## Überblick", f"\n{navigation(jahr)}\n\n## Überblick", 1)
    out = [kopf, "\n## Medaillenspiegel\n",
           "| Rang | Nation | IOC | Gold | Silber | Bronze | Total |",
           "|-----:|--------|-----|-----:|-------:|-------:|------:|"]
    for s in spiegel:
        nation = s["nation"] if s["nation_ioc"] in OHNE_RANG | {"ZZX"} else link(s["nation"])  # ZZX: keine Nation
        out.append(f"| {s['rang']} | {nation} | {s['nation_ioc']} | {s['gold']} | "
                   f"{s['silber']} | {s['bronze']} | {s['total']} |")
    tot = [sum(int(s[k]) for s in spiegel) for k in ("gold", "silber", "bronze", "total")]
    out.append(f"| | **Total** | | **{tot[0]}** | **{tot[1]}** | **{tot[2]}** | **{tot[3]}** |")
    if any(s["nation_ioc"] in OHNE_RANG for s in spiegel):
        out.append("\nAIN (Individuelle Neutrale Athleten) wird vom IOC nicht offiziell gewertet.")

    out.append("\n## Resultate nach Sportart\n")
    out.append(f"Medaillengewinner aller {cfg['wettbewerbe']} Wettbewerbe. Bei Teams mit mehr als "
               f"{TEAM_NAMEN_MAX} Mitgliedern stehen die Namen in `data/{jahr}_medaillen.csv`.\n")
    if cfg.get("ohne_medaillen"):
        out.append(f"Ohne Medaillen: {cfg['ohne_medaillen']}\n")
    sports = OrderedDict()
    for r in medaillen:
        ev = sports.setdefault(r["sportart"], OrderedDict()).setdefault(
            (r["geschlecht"], r["wettbewerb"]), {"Gold": [], "Silber": [], "Bronze": []})
        ev[r["medaille"]].append(eintrag(r))
    for sport, events in sports.items():
        out.append(f"### [[{slug(sport)}\\|{sport}]]\n")
        out.append("| Wettbewerb | Gold | Silber | Bronze |")
        out.append("|------------|------|--------|--------|")
        for (g, w), m in events.items():
            zelle = lambda xs: "<br>".join(xs) if xs else "nicht vergeben"
            out.append(f"| {g}: {w} | {zelle(m['Gold'])} | {zelle(m['Silber'])} | "
                       f"{zelle(m['Bronze'])} |")
        out.append("")

    out.append("\n## Besonderheiten\n")
    out.append((TEXTE / f"{jahr}-besonderheiten.md").read_text(encoding="utf-8").rstrip())
    a = cfg["abruf"]
    out.append(f"""
## Quellen

- Medaillenspiegel und Eckdaten: Wikipedia, «{jahr} Winter Olympics medal table»
  ({quelle_spiegel(jahr)}), abgerufen {a}; stützt sich laut Artikel auf IOC-Angaben.
  Rohdaten: `raw/wikipedia-{jahr}-medaillenspiegel-{a}.csv`
- Medaillengewinner: Wikipedia, «List of {jahr} Winter Olympics medal winners»
  ({quelle_gewinner(jahr)}), abgerufen {a}.
  Rohdaten: `raw/wikipedia-{jahr}-medaillengewinner-{a}.csv`""")
    extra = TEXTE / f"{jahr}-quellen.md"
    if extra.exists():
        out.append(extra.read_text(encoding="utf-8").rstrip())
    out.append(f"""- Bereinigte Daten: `data/{jahr}_medaillenspiegel.csv`, `data/{jahr}_medaillen.csv`
  (erzeugt mit `scripts/import_spiele.py {jahr}`; diese Seite mit `scripts/build_spiele.py {jahr}`)
- Noch nicht erfasst: Platzierungen ab Rang 4, Zeiten und Punkte.
""")

    ziel = ROOT / "wiki" / "spiele" / f"{cfg['slug']}.md"
    ziel.write_text("\n".join(out), encoding="utf-8")
    print(f"geschrieben: {ziel.relative_to(ROOT)} ({len(sports)} Sportarten)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for j in (int(a) for a in sys.argv[1:]):
        main(j)

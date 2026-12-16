"""Bereinigt die Wikipedia-Rohdaten einer Ausgabe und schreibt data/<jahr>_*.csv.

Aufruf (im Ordner olympia-wiki):  python scripts/import_spiele.py 2022
Bricht ab, wenn Gewinnerliste und Medaillenspiegel nicht genau übereinstimmen.
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

from spiele_config import (MEDAILLE, NATIONEN, SPIELE, SPORTARTEN, geschlecht, quelle_gewinner,
                           quelle_spiegel, wettbewerb_de)

ROOT = Path(__file__).resolve().parent.parent


def main(jahr):
    cfg = SPIELE[jahr]
    raw = ROOT / "raw"
    with (raw / f"wikipedia-{jahr}-medaillengewinner-{cfg['abruf']}.csv").open(encoding="utf-8") as f:
        winners = list(csv.DictReader(f))
    with (raw / f"wikipedia-{jahr}-medaillenspiegel-{cfg['abruf']}.csv").open(encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    # Nachträgliche Änderungen, die in der Gewinnerliste fehlen: ganze Wettbewerbe ersetzen
    korr = cfg.get("korrekturen")
    if korr:
        with (raw / korr["datei"]).open(encoding="utf-8") as f:
            neu = list(csv.DictReader(f))
        for r in neu:
            r["_quelle"] = korr["quellen"][r["abschnitt"]]
        ersatz = defaultdict(list)
        for r in neu:
            ersatz[(r["sport"], r["abschnitt"], r["wettbewerb"])].append(r)
        alt, winners = winners, []
        for r in alt:  # an der ursprünglichen Stelle einsetzen
            k = (r["sport"], r["abschnitt"], r["wettbewerb"])
            if k in ersatz:
                winners += ersatz.pop(k)
            elif not any(k == (x["sport"], x["abschnitt"], x["wettbewerb"]) for x in neu):
                winners.append(r)
        if ersatz:
            sys.exit(f"Korrektur ohne passenden Wettbewerb: {list(ersatz)}")

    out, fehler = [], []
    for r in winners:
        try:
            ioc, nation = NATIONEN[r["nation"]]
            sport = SPORTARTEN[r["sport"]]
            g = geschlecht(r["sport"], r["abschnitt"], r["wettbewerb"])
            w = wettbewerb_de(r["sport"], r["abschnitt"], r["wettbewerb"])
        except (KeyError, ValueError) as e:
            fehler.append(f"Zuordnung fehlt: {e}")
            continue
        # Fussnoten-Sterne (z. B. *, ** im Eiskunstlauf-Teamwettbewerb) entfernen
        # Paare im Teamwettbewerb («A / B») als einzelne Namen führen
        athleten = "; ".join(re.sub(r"\*+$", "", a.strip())
                             for a in re.split(r";| / ", r["athleten"]))
        athleten = athleten.replace("Alternates:", "Ersatz:")  # 1924: Ersatzspieler in der Quelle markiert
        out.append({
            "jahr": jahr, "spiele": cfg["slug"], "sportart": sport, "geschlecht": g,
            "wettbewerb": w, "wettbewerb_en": r["wettbewerb"], "medaille": MEDAILLE[r["medaille"]],
            "nation_ioc": ioc, "nation": nation, "athleten": athleten,
            "quelle": r.get("_quelle") or quelle_gewinner(jahr),
        })

    spiegel = []
    for r in table:
        ioc, nation = NATIONEN[r["noc"]]
        spiegel.append({
            "jahr": jahr, "rang": r["rank"], "nation_ioc": ioc, "nation": nation,
            "gold": int(r["gold"]), "silber": int(r["silver"]), "bronze": int(r["bronze"]),
            "total": int(r["total"]), "quelle": quelle_spiegel(jahr),
        })

    # --- Prüfungen -------------------------------------------------------
    abw = cfg.get("abweichungen", {})  # bekannte, dokumentierte Widersprüche zwischen den Quellen
    zaehl = defaultdict(lambda: [0, 0, 0])
    for r in out:
        zaehl[r["nation_ioc"]][["Gold", "Silber", "Bronze"].index(r["medaille"])] += 1
    for s in spiegel:
        soll = [s["gold"], s["silber"], s["bronze"]]
        if sum(soll) != s["total"]:
            fehler.append(f"Summe falsch im Spiegel: {s['nation_ioc']}")
        soll = [a + b for a, b in zip(soll, abw.get(s["nation_ioc"], [0, 0, 0]))]
        if zaehl[s["nation_ioc"]] != soll:
            fehler.append(f"{s['nation_ioc']}: Gewinnerliste {zaehl[s['nation_ioc']]} ≠ Spiegel {soll}")
    if {k for k, v in zaehl.items() if any(v)} != {s["nation_ioc"] for s in spiegel
                      if any(s[k] + d for k, d in zip(("gold", "silber", "bronze"),
                                                      abw.get(s["nation_ioc"], [0, 0, 0])))}:
        fehler.append("Nationen in Gewinnerliste und Spiegel unterschiedlich")
    events = {(r["sportart"], r["geschlecht"], r["wettbewerb"]) for r in out}
    if len(events) != cfg["wettbewerbe"]:
        fehler.append(f"{len(events)} Wettbewerbe statt {cfg['wettbewerbe']} "
                      "(doppelte deutsche Namen?)")
    if fehler:
        print("FEHLER:\n  " + "\n  ".join(dict.fromkeys(fehler)))
        sys.exit(1)

    for name, rows in ((f"{jahr}_medaillen.csv", out), (f"{jahr}_medaillenspiegel.csv", spiegel)):
        with (ROOT / "data" / name).open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    tot = [sum(s[k] for s in spiegel) for k in ("gold", "silber", "bronze", "total")]
    print(f"OK {jahr}: {len(out)} Medaillen-Einträge, {len(events)} Wettbewerbe, "
          f"{len(spiegel)} Nationen, Totale G/S/B/T = {tot}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(int(sys.argv[1]))

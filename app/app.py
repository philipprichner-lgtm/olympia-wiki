"""Olympia-Wiki – grafische Auswertung der Winterspiele-Resultate.

Start (im Ordner olympia-wiki):  python -m streamlit run app/app.py
Liest nur data/<jahr>_medaillen.csv, data/<jahr>_medaillenspiegel.csv und wiki/spiele/*.md – schreibt nichts.
"""
import re
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
WIKI = ROOT / "wiki" / "spiele"

MEDAILLEN = ["Gold", "Silber", "Bronze"]
# Geprüft mit dem Palette-Validator (Farbsehschwäche-Abstände ok); Kontrast < 3:1 bei Gold
# wird durch Legende, Hover und Tabellenansicht aufgefangen.
FARBEN = {"Gold": "#c99700", "Silber": "#6b93d0", "Bronze": "#a3532a"}
SEQ_BLAU = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
TEXT_2 = "#666666"
# Kategoriale Reihenfolge (validierte Standardpalette, helles Design), max. 8 Linien
SERIEN = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
PLUS, MINUS = "#257de0", "#ec4647"  # divergierend: Zunahme blau, Abnahme rot
PLOT_CFG = {"displayModeBar": False}

# IOC-Code -> ISO-3 für die Weltkarte (AIN 2026, EUN 1992, URS, TCH, YUG, GDR, FRG und EUA entsprechen keinem heutigen Land und fehlen deshalb)
ISO3 = {
    "NOR": "NOR", "USA": "USA", "NED": "NLD", "ITA": "ITA", "GER": "DEU", "FRA": "FRA",
    "SWE": "SWE", "SUI": "CHE", "AUT": "AUT", "JPN": "JPN", "CAN": "CAN", "CHN": "CHN",
    "KOR": "KOR", "AUS": "AUS", "GBR": "GBR", "CZE": "CZE", "SLO": "SVN", "ESP": "ESP",
    "BRA": "BRA", "KAZ": "KAZ", "POL": "POL", "NZL": "NZL", "FIN": "FIN", "LAT": "LVA",
    "DEN": "DNK", "EST": "EST", "GEO": "GEO", "BUL": "BGR", "BEL": "BEL", "HUN": "HUN",
    "SVK": "SVK", "BLR": "BLR", "UKR": "UKR", "LIE": "LIE", "UZB": "UZB", "LUX": "LUX", "PRK": "PRK", "ROU": "ROU", "RUS": "RUS", "CRO": "HRV",
    "ROC": "RUS",  # 2022: Russisches Olympisches Komitee
    "OAR": "RUS",  # 2018: Olympic Athletes from Russia
}

st.set_page_config(page_title="Olympia-Wiki", page_icon="⛷️", layout="wide")


# ---------------------------------------------------------------- Daten
@st.cache_data(ttl=30)  # neue Jahrgänge in data/ erscheinen ohne Neustart
def jahre():
    return sorted((int(p.name[:4]) for p in DATA.glob("*_medaillen.csv")), reverse=True)


@st.cache_data(ttl=30)
def lade(jahr):
    df = pd.read_csv(DATA / f"{jahr}_medaillen.csv", dtype=str)
    df["medaille"] = pd.Categorical(df["medaille"], MEDAILLEN, ordered=True)
    return df


@st.cache_data
def abschnitt(spiele_slug, titel):
    """Text eines Abschnitts («## <titel>») der Spiele-Seite, Wikilinks als Klartext."""
    p = WIKI / f"{spiele_slug}.md"
    if not p.exists():
        return None
    text = p.read_text(encoding="utf-8")
    m = re.search(rf"^## {re.escape(titel)}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if not m:
        return None
    return re.sub(r"\[\[[^\]|]*\\?\|([^\]]*)\]\]", r"\1", m.group(1)).strip() or None


def download(tabelle, dateiname, key):
    """CSV-Download; Semikolon und UTF-8 mit BOM, damit Excel (Schweiz) es direkt öffnet."""
    st.download_button("⬇️ Als CSV herunterladen",
                       tabelle.to_csv(index=False, sep=";").encode("utf-8-sig"),
                       file_name=dateiname, mime="text/csv", key=key)


def spiegel(df):
    t = (df.groupby(["nation_ioc", "nation", "medaille"], observed=False).size()
         .unstack("medaille", fill_value=0).reindex(columns=MEDAILLEN, fill_value=0)
         .reset_index())
    t["Total"] = t[MEDAILLEN].sum(axis=1)
    t = t[t["Total"] > 0]
    t = t.sort_values(["Gold", "Silber", "Bronze", "nation_ioc"],
                      ascending=[False, False, False, True]).reset_index(drop=True)
    # Rang nach IOC-Regel (Gleichstand = gleicher Rang); AIN ohne Rang
    rang, letzter, n = [], None, 0
    for _, r in t.iterrows():
        if r["nation_ioc"] == "AIN":
            rang.append("–")
            continue
        n += 1
        key = (r["Gold"], r["Silber"], r["Bronze"])
        if key != letzter:
            aktuell, letzter = n, key
        rang.append(str(aktuell))
    t.insert(0, "Rang", rang)
    return t


def personen(d):
    """Eine Zeile je Person und Medaille (Teams aufgeteilt); «Ersatz:» ist nur eine Markierung."""
    p = d.assign(athlet=d["athleten"].str.split("; ")).explode("athlet")
    return p[p["athlet"].notna() & (p["athlet"] != "Ersatz:")]


def saeulen(t, x_col, hoehe=360):
    """Vertikal gestapelte Säulen Gold/Silber/Bronze je Jahr, Total als Label."""
    fig = go.Figure()
    for m in MEDAILLEN:
        fig.add_bar(x=t[x_col], y=t[m], name=m,
                    marker=dict(color=FARBEN[m], line=dict(color="white", width=2)),
                    customdata=t[MEDAILLEN + ["Total"]].values,
                    hovertemplate="<b>%{x}</b><br>Gold %{customdata[0]} · Silber %{customdata[1]} · "
                                  "Bronze %{customdata[2]}<br>Total %{customdata[3]}<extra></extra>")
    fig.add_scatter(x=t[x_col], y=t["Total"], mode="text", text=t["Total"].where(t["Total"] > 0, ""),
                    textposition="top center", textfont=dict(color=TEXT_2, size=12),
                    showlegend=False, hoverinfo="skip")
    fig.update_layout(barmode="stack", bargap=0.3, height=hoehe, plot_bgcolor="white",
                      margin=dict(l=10, r=10, t=40, b=10),
                      legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0, traceorder="normal"),
                      xaxis=dict(type="category", title=None),
                      yaxis=dict(title=None, gridcolor="#eeeeee", zeroline=False),
                      hoverlabel=dict(bgcolor="white"))
    return fig


def gestapelt(t, label_col, hoehe_pro_zeile=26):
    """Horizontal gestapelte Balken Gold/Silber/Bronze, grösster Wert oben."""
    t = t.iloc[::-1]
    fig = go.Figure()
    for m in MEDAILLEN:
        fig.add_bar(
            y=t[label_col], x=t[m], name=m, orientation="h",
            marker=dict(color=FARBEN[m], line=dict(color="white", width=2)),
            customdata=t[MEDAILLEN + ["Total"]].values,
            hovertemplate="<b>%{y}</b><br>Gold %{customdata[0]} · Silber %{customdata[1]} · "
                          "Bronze %{customdata[2]}<br>Total %{customdata[3]}<extra></extra>",
        )
    fig.add_scatter(  # Totalwert als Direktlabel am Balkenende
        y=t[label_col], x=t["Total"], mode="text", text=t["Total"], textposition="middle right",
        textfont=dict(color=TEXT_2, size=12), showlegend=False, hoverinfo="skip")
    fig.update_layout(
        barmode="stack", bargap=0.35, height=max(260, hoehe_pro_zeile * len(t) + 90),
        margin=dict(l=10, r=40, t=30, b=10), plot_bgcolor="white",
        legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0, title=None, traceorder="normal"),
        xaxis=dict(showgrid=True, gridcolor="#eeeeee", zeroline=False, title=None),
        yaxis=dict(title=None, tickfont=dict(size=13)), hoverlabel=dict(bgcolor="white"),
    )
    return fig


# ---------------------------------------------------------------- Seitenkopf + Filter
alle_jahre = jahre()
if not alle_jahre:
    st.error("Keine Daten gefunden: data/<jahr>_medaillen.csv fehlt.")
    st.stop()

with st.sidebar:
    st.header("Filter")
    modus = st.radio("Auswahl", ["Einzelne Spiele", "Zeitraum"], horizontal=True)
    if modus == "Einzelne Spiele":
        jahr = st.selectbox("Winterspiele", alle_jahre)
        jahre_sel = [jahr]
    else:
        auf = sorted(alle_jahre)
        von, bis = st.select_slider("Zeitraum", options=auf,
                                    value=(auf[-6] if len(auf) > 6 else auf[0], auf[-1]))
        jahre_sel = [j for j in auf if von <= j <= bis]
        jahr = None
    einzel = len(jahre_sel) == 1
    df_jahr = pd.concat([lade(j) for j in sorted(jahre_sel)], ignore_index=True)
    sportarten = st.multiselect("Sportart", sorted(df_jahr["sportart"].unique()),
                                placeholder="alle")
    kategorien = [k for k in ["Männer", "Frauen", "Mixed", "Open"] if k in set(df_jahr["geschlecht"])]
    geschlechter = st.multiselect("Kategorie", kategorien, placeholder="alle")
    # Abrufdatum steht im Namen der Rohdatei: raw/wikipedia-<jahr>-medaillengewinner-<datum>.csv
    abrufe = set()
    for j in jahre_sel:
        rohdatei = sorted((ROOT / "raw").glob(f"wikipedia-{j}-medaillengewinner-*.csv"))
        abrufe.add(rohdatei[-1].stem.rsplit("-medaillengewinner-", 1)[1] if rohdatei else "?")
    abruf = " bis ".join(sorted(abrufe)[::max(1, len(abrufe) - 1)]) if len(abrufe) > 1 else abrufe.pop()
    st.caption(f"Quelle: Wikipedia (abgerufen {abruf}), geprüft gegen den Medaillenspiegel. "
               "Details: wiki/spiele und raw/QUELLEN.md")

df = df_jahr
if sportarten:
    df = df[df["sportart"].isin(sportarten)]
if geschlechter:
    df = df[df["geschlecht"].isin(geschlechter)]

slug = df_jahr["spiele"].iloc[0]
if einzel:
    ort = slug.split("-", 1)[1].replace("-", " ").title()
    _seite = WIKI / f"{slug}.md"  # genauer Ortsname (z. B. «Cortina d'Ampezzo») aus dem Frontmatter
    if _seite.exists():
        _m = re.search(r"^ort:\s*(.+)$", _seite.read_text(encoding="utf-8"), re.M)
        if _m:
            ort = _m.group(1).strip()
    st.title(f"Olympische Winterspiele {jahr} · {ort}")
    etikett = str(jahr)
else:
    st.title(f"Olympische Winterspiele {jahre_sel[0]}–{jahre_sel[-1]}")
    st.caption(f"{len(jahre_sel)} Spiele zusammengezählt: " + ", ".join(map(str, jahre_sel)))
    etikett = f"{jahre_sel[0]}-{jahre_sel[-1]}"
if sportarten or geschlechter:
    st.caption("Gefiltert: " + ", ".join(sportarten + geschlechter))

t = spiegel(df)
wettbewerbe = df.groupby(["jahr", "sportart", "geschlecht", "wettbewerb"]).ngroups
k1, k2, k3, k4 = st.columns(4)
k1.metric("Wettbewerbe", wettbewerbe)
k2.metric("Medaillen", len(df))
k3.metric("Nationen mit Medaille", len(t))
k4.metric("Beste Nation", t.iloc[0]["nation_ioc"] if len(t) else "–",
          f"{t.iloc[0]['Gold']} Gold · {t.iloc[0]['Total']} Total" if len(t) else None,
          delta_color="off", delta_arrow="off", help=t.iloc[0]["nation"] if len(t) else None)

tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs(
    ["🏅 Medaillenspiegel", "🌍 Weltkarte", "🎿 Sportarten", "👤 Athleten", "📋 Resultate",
     "📈 Vergleich", "📊 Analysen", "🔎 Profile"])

# ---------------------------------------------------------------- 1 Medaillenspiegel
with tab1:
    if len(t) == 0:
        st.info("Keine Medaillen für diese Auswahl.")
    else:
        n = st.slider("Anzahl Nationen", 5, len(t), min(15, len(t))) if len(t) > 5 else len(t)
        st.plotly_chart(gestapelt(t.head(n), "nation"), use_container_width=True, config=PLOT_CFG)
        with st.expander("Als Tabelle"):
            tab_t = t.rename(columns={"nation": "Nation", "nation_ioc": "IOC"})
            st.dataframe(tab_t, hide_index=True, use_container_width=True)
            download(tab_t, f"medaillenspiegel-{etikett}.csv", "dl_spiegel")
        if not einzel:
            st.caption("Über mehrere Spiele aus den Gewinnerlisten zusammengezählt. Die Ränge "
                       "gelten für den ganzen Zeitraum, nicht für einzelne Spiele.")
        if "AIN" in t["nation_ioc"].values:
            st.caption("AIN (Individuelle Neutrale Athleten) wird vom IOC nicht offiziell gewertet.")
    if einzel:
        for titel, label in (("Überblick", "Überblick aus dem Wiki"),
                             ("Besonderheiten", "Besonderheiten: Gleichstände, Änderungen, Widersprüche"),
                             ("Quellen", "Quellen")):
            text = abschnitt(slug, titel)
            if text:
                with st.expander(label):
                    st.markdown(text)
    else:
        st.caption("Überblick, Besonderheiten und Quellen gibt es je Spiele: links «Einzelne Spiele» "
                   "wählen.")

# ---------------------------------------------------------------- 2 Weltkarte
with tab2:
    karte = t[t["nation_ioc"].isin(ISO3)].copy()
    karte["iso3"] = karte["nation_ioc"].map(ISO3)
    if len(karte) == 0:
        st.info("Keine Medaillen für diese Auswahl.")
    else:
        fig = px.choropleth(
            karte, locations="iso3", color="Total", color_continuous_scale=SEQ_BLAU,
            hover_name="nation", hover_data={"iso3": False, "Gold": True, "Silber": True,
                                             "Bronze": True, "Total": True},
            projection="natural earth")
        fig.update_traces(marker_line_color="white", marker_line_width=0.5)
        fig.update_geos(showcountries=True, countrycolor="#dddddd", showland=True,
                        landcolor="#f4f4f4", showframe=False, showcoastlines=False)
        fig.update_layout(height=520, margin=dict(l=0, r=0, t=10, b=0),
                          coloraxis_colorbar=dict(title="Medaillen"))
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        st.caption("Farbe = Anzahl Medaillen. Länder ohne Medaille sind grau.")

# ---------------------------------------------------------------- 3 Sportarten
with tab3:
    st.subheader("Welche Nation holt in welcher Sportart Medaillen?")
    mass = st.radio("Zählen", ["Alle Medaillen", "Nur Gold"], horizontal=True)
    basis = df if mass == "Alle Medaillen" else df[df["medaille"] == "Gold"]
    if len(basis) == 0:
        st.info("Keine Medaillen für diese Auswahl.")
    else:
        hm = basis.pivot_table(index="nation", columns="sportart", values="medaille",
                               aggfunc="size", fill_value=0)
        hm = hm.loc[hm.sum(axis=1).sort_values(ascending=False).index]
        hm = hm[hm.sum(axis=0).sort_values(ascending=False).index]
        txt = hm.map(lambda v: str(v) if v else "")
        fig = go.Figure(go.Heatmap(
            z=hm.values, x=hm.columns, y=hm.index, text=txt.values, texttemplate="%{text}",
            colorscale=[[0, "#ffffff"]] + [[(i + 1) / len(SEQ_BLAU), c] for i, c in enumerate(SEQ_BLAU)],
            xgap=2, ygap=2, colorbar=dict(title="Anzahl"),
            hovertemplate="<b>%{y}</b> · %{x}<br>%{z} Medaillen<extra></extra>"))
        fig.update_layout(height=max(350, 24 * len(hm) + 140), plot_bgcolor="white",
                          margin=dict(l=10, r=10, t=10, b=10),
                          xaxis=dict(side="top", tickangle=-35), yaxis=dict(autorange="reversed"))
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)

# ---------------------------------------------------------------- 4 Athleten
with tab4:
    st.subheader("Erfolgreichste Athletinnen und Athleten")
    ath = personen(df)
    nur_einzel = st.checkbox("Nur Einzelwettbewerbe zählen", value=False)
    if nur_einzel:
        ath = ath[~ath["athleten"].str.contains(";", regex=False)]
    a = (ath.groupby(["athlet", "nation_ioc", "medaille"], observed=False).size()
         .unstack("medaille", fill_value=0).reindex(columns=MEDAILLEN, fill_value=0).reset_index())
    a["Total"] = a[MEDAILLEN].sum(axis=1)
    a = a[a["Total"] > 0].sort_values(["Gold", "Silber", "Bronze", "athlet"],
                                      ascending=[False, False, False, True])
    if len(a) == 0:
        st.info("Keine Medaillen für diese Auswahl.")
    else:
        a["label"] = a["athlet"] + " (" + a["nation_ioc"] + ")"
        n = st.slider("Anzahl Personen", 5, min(40, len(a)), min(15, len(a))) if len(a) > 5 else len(a)
        st.plotly_chart(gestapelt(a.head(n), "label"), use_container_width=True, config=PLOT_CFG)
        st.caption("Teammedaillen zählen für jedes Teammitglied.")

# ---------------------------------------------------------------- 5 Resultate
with tab5:
    c1, c2 = st.columns([1, 2])
    nation = c1.selectbox("Nation", ["alle"] + sorted(df["nation"].unique()))
    suche = c2.text_input("Suche (Athlet oder Wettbewerb)", placeholder="z. B. Odermatt, Abfahrt")
    r = df if nation == "alle" else df[df["nation"] == nation]
    if suche:
        s = suche.lower()
        r = r[r["athleten"].str.lower().str.contains(s, regex=False)
              | r["wettbewerb"].str.lower().str.contains(s, regex=False)]
    spalten = ([] if einzel else ["jahr"]) + ["sportart", "geschlecht", "wettbewerb", "medaille",
                                              "nation", "nation_ioc", "athleten"]
    res = r[spalten].rename(columns={"jahr": "Jahr", "sportart": "Sportart", "geschlecht": "Kategorie",
                                     "wettbewerb": "Wettbewerb", "medaille": "Medaille",
                                     "nation": "Nation", "nation_ioc": "IOC", "athleten": "Athleten"})
    st.dataframe(res, hide_index=True, use_container_width=True)
    c1, c2 = st.columns([1, 3])
    c1.caption(f"{len(r)} Einträge")
    with c2:
        download(res, f"resultate-{etikett}.csv", "dl_resultate")

# ---------------------------------------------------------------- 6 Vergleich über die Jahre
# Nationen, die es nur in einem Zeitraum gab (erstes, letztes Jahr; None = offen).
# Ausserhalb davon zeigt der Verlauf eine Lücke statt 0 Medaillen.
ZEITRAUM = {
    "Deutschland": [(1928, 1936), (1952, 1952), (1992, None)], "DDR": (1968, 1988), "BR Deutschland": (1968, 1988),
    "Gesamtdeutsche Mannschaft": (1956, 1964),
    "Sowjetunion": (None, 1988), "Vereintes Team": (1992, 1992), "Russland": (1994, 2014),
    "Tschechoslowakei": (None, 1992), "Tschechien": (1994, None), "Slowakei": (1994, None),
    "Jugoslawien": (None, 1992), "Slowenien": (1992, None), "Kroatien": (1992, None),
    "Estland": (1992, None), "Lettland": (1992, None), "Ukraine": (1994, None),
    "Belarus": (1994, None), "Kasachstan": (1994, None), "Usbekistan": (1994, None),
    "Georgien": (1994, None),
}


def gab_es(nation, jahr):
    bereiche = ZEITRAUM.get(nation, (None, None))
    if isinstance(bereiche, tuple):
        bereiche = [bereiche]
    j = int(jahr)
    return any((von is None or j >= von) and (bis is None or j <= bis) for von, bis in bereiche)


with tab6:
    if len(alle_jahre) < 2:
        st.info("Für einen Vergleich braucht es mindestens zwei erfasste Spiele in data/.")
    else:
        jahre_auf = sorted(alle_jahre) if einzel else sorted(jahre_sel)
        if not einzel:
            st.caption(f"Vergleich im gewählten Zeitraum {jahre_auf[0]}–{jahre_auf[-1]}.")
        teile, ausgelassen = [], []
        for j in jahre_auf:
            d = lade(j)
            if sportarten and not d["sportart"].isin(sportarten).any():
                ausgelassen.append(j)  # Sportart wurde in diesem Jahr nicht ausgetragen
                continue
            if sportarten:
                d = d[d["sportart"].isin(sportarten)]
            if geschlechter:
                d = d[d["geschlecht"].isin(geschlechter)]
            s = spiegel(d)
            s["jahr"] = str(j)
            teile.append(s)
        if ausgelassen:
            st.caption("Nicht ausgetragen und daher weggelassen: " + ", ".join(map(str, ausgelassen)))
        if len(teile) < 2:
            st.info("Für diese Auswahl gibt es weniger als zwei vergleichbare Spiele.")
        else:
            lang = pd.concat(teile, ignore_index=True)
            jahre_v = [t_["jahr"].iloc[0] for t_ in teile]
            c1, c2 = st.columns([1, 3])
            mass = c1.radio("Kennzahl", ["Total", "Gold"], horizontal=True, key="vgl_mass")
            gesamt = lang.groupby("nation")[mass].sum().sort_values(ascending=False)
            vorschlag = [n for n in ["Schweiz", "Norwegen", "Deutschland", "Österreich", "USA"]
                         if n in gesamt.index] or list(gesamt.index[:5])
            wahl = c2.multiselect("Nationen (max. 8)", list(gesamt.index), default=vorschlag,
                                  max_selections=8, key="vgl_nationen")

            # --- Verlauf pro Nation: Farbe folgt der Nation (feste Reihenfolge der Auswahl)
            if wahl:
                fig = go.Figure()
                for i, n in enumerate(wahl):
                    reihe = (lang[lang["nation"] == n].set_index("jahr")[mass]
                             .reindex(jahre_v, fill_value=0).astype(float))
                    reihe[[not gab_es(n, j) for j in jahre_v]] = float("nan")
                    fig.add_scatter(
                        x=jahre_v, y=reihe.values, name=n, mode="lines+markers+text",
                        line=dict(color=SERIEN[i], width=2),
                        marker=dict(size=9, color=SERIEN[i], line=dict(color="white", width=2)),
                        text=[f"  {n}" if k == reihe.reset_index(drop=True).last_valid_index() else ""
                              for k in range(len(reihe))], textposition="middle right",
                        textfont=dict(color=TEXT_2, size=12), cliponaxis=False,
                        hovertemplate=f"<b>{n}</b> %{{x}}: %{{y}} {mass}<extra></extra>")
                fig.update_layout(
                    height=460, margin=dict(l=10, r=10, t=70, b=10), plot_bgcolor="white",
                    hovermode="closest",
                    legend=dict(orientation="h", yanchor="bottom", y=1.04, x=0),
                    xaxis=dict(type="category", title=None,
                               range=[-0.3, len(jahre_v) - 1 + 0.9]),
                    yaxis=dict(title="Medaillen" if mass == "Total" else "Goldmedaillen",
                               gridcolor="#eeeeee", zeroline=False, rangemode="tozero"))
                st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)

            # --- Veränderung zwischen den letzten beiden Spielen (alle Nationen)
            a_, b_ = jahre_v[-2], jahre_v[-1]
            breit = (lang.pivot_table(index="nation", columns="jahr", values=mass, aggfunc="sum")
                     .reindex(columns=[a_, b_]).fillna(0).astype(int))
            breit["Veränderung"] = breit[b_] - breit[a_]
            breit = breit.sort_values(["Veränderung", b_], ascending=[True, True])
            st.subheader(f"Veränderung {a_} → {b_} ({'Medaillen' if mass == 'Total' else 'Gold'})")
            ver = breit[breit["Veränderung"] != 0]
            if len(ver):
                fig = go.Figure(go.Bar(
                    y=ver.index, x=ver["Veränderung"], orientation="h",
                    marker=dict(color=[PLUS if v > 0 else MINUS for v in ver["Veränderung"]],
                                line=dict(color="white", width=2)),
                    text=[f"{v:+d}" for v in ver["Veränderung"]], textposition="outside",
                    textfont=dict(color=TEXT_2), cliponaxis=False,
                    customdata=ver[[a_, b_]].values,
                    hovertemplate="<b>%{y}</b><br>" + a_ + ": %{customdata[0]} → " + b_ +
                                  ": %{customdata[1]}<br>Veränderung %{x:+d}<extra></extra>"))
                fig.update_layout(
                    height=max(300, 24 * len(ver) + 80), margin=dict(l=10, r=40, t=10, b=10),
                    plot_bgcolor="white", bargap=0.35, showlegend=False,
                    xaxis=dict(gridcolor="#eeeeee", zeroline=True, zerolinecolor="#999999",
                               title=None),
                    yaxis=dict(title=None))
                st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
                st.caption("Blau = mehr als zuvor, Rot = weniger. Nationen ohne Veränderung "
                           "sind nur in der Tabelle.")
            with st.expander("Als Tabelle"):
                st.dataframe(breit.sort_values("Veränderung", ascending=False),
                             use_container_width=True)
                download(lang.rename(columns={"nation": "Nation", "nation_ioc": "IOC", "jahr": "Jahr"})
                         [["Jahr", "Rang", "IOC", "Nation"] + MEDAILLEN + ["Total"]],
                         f"vergleich-{jahre_v[0]}-{jahre_v[-1]}.csv", "dl_vergleich")
            st.caption("URS (bis 1988), EUN (1992), RUS (1994–2014), OAR (2018), ROC (2022) und AIN (2026) sind verschiedene Teams und werden nicht "
                       "zusammengezählt, ebenso EUA (1956–1964), DDR und BR Deutschland (1968–1988) und Deutschland (1928–1936; 1948 nicht eingeladen; 1952 nur westdeutsche Athleten; ab 1992); Jahre, in denen es eine Nation nicht gab, bleiben im Verlauf leer. Wettbewerbsprogramme unterscheiden sich zwischen den Spielen.")


# ---------------------------------------------------------------- 7 Analysen über alle Spiele
@st.cache_data(ttl=30)
def alle_spiegel():
    """Offizielle Medaillenspiegel aller Spiele (data/<jahr>_medaillenspiegel.csv)."""
    teile = [pd.read_csv(DATA / f"{j}_medaillenspiegel.csv") for j in sorted(alle_jahre)]
    return pd.concat(teile, ignore_index=True)


@st.cache_data(ttl=30)
def alle_medaillen():
    return pd.concat([lade(j) for j in sorted(alle_jahre)], ignore_index=True)


@st.cache_data
def gastgeber():
    """Jahr -> Gastgeberland (Feld «land» im Frontmatter der Spiele-Seiten)."""
    g = {}
    for p in WIKI.glob("*.md"):
        text = p.read_text(encoding="utf-8")
        mj, ml = re.search(r"^jahr:\s*(\d{4})", text, re.M), re.search(r"^land:\s*(.+)$", text, re.M)
        if mj and ml:
            g[int(mj.group(1))] = ml.group(1).strip()
    return g


def linien(fig, x, y, name, farbe):
    fig.add_scatter(x=x, y=y, name=name, mode="lines+markers", line=dict(color=farbe, width=2),
                    marker=dict(size=8, color=farbe, line=dict(color="white", width=2)))


# Vereinfachende Zusammenfassung für den ewigen Medaillenspiegel (nur auf Wunsch)
GRUPPEN = {
    "Sowjetunion / Russland": {"URS", "EUN", "RUS", "OAR", "ROC"},
    "Deutschland (alle Teams)": {"GER", "EUA", "FRG", "GDR"},
}

with tab7:
    st.caption("Diese Analysen umfassen alle erfassten Spiele "
               f"({min(alle_jahre)}–{max(alle_jahre)}); die Filter links gelten hier nicht.")
    analyse = st.radio("Analyse", ["Ewiger Medaillenspiegel", "Heimvorteil", "Konzentration",
                                   "Programm", "Dominanz"], horizontal=True, key="analyse")
    sp = alle_spiegel()
    sp = sp[sp["nation_ioc"] != "AIN"] if analyse in ("Heimvorteil", "Konzentration") else sp

    # --- A1 Ewiger Medaillenspiegel
    if analyse == "Ewiger Medaillenspiegel":
        c1, c2 = st.columns([2, 1])
        zus = c1.checkbox("Nachfolge-Teams zusammenfassen (vereinfachend)", value=False,
                          help="URS, EUN, RUS, OAR und ROC sowie GER, EUA, FRG und GDR "
                               "werden zu je einer Zeile addiert. Das IOC führt sie getrennt.")
        n = c2.slider("Anzahl Nationen", 5, 40, 20, key="ewig_n")
        e = sp.rename(columns={"gold": "Gold", "silber": "Silber", "bronze": "Bronze", "total": "Total"})
        if zus:
            for name, codes in GRUPPEN.items():
                e.loc[e["nation_ioc"].isin(codes), ["nation", "nation_ioc"]] = [name, "+"]
        ew = (e.groupby("nation").agg(Gold=("Gold", "sum"), Silber=("Silber", "sum"),
                                     Bronze=("Bronze", "sum"), Total=("Total", "sum"),
                                     Spiele=("jahr", "nunique"))
              .sort_values(["Gold", "Silber", "Bronze"], ascending=False).reset_index())
        st.plotly_chart(gestapelt(ew.head(n), "nation"), use_container_width=True,
                        config=PLOT_CFG)
        with st.expander("Als Tabelle"):
            st.dataframe(ew.rename(columns={"nation": "Nation", "Spiele": "Spiele mit Medaille"}),
                         hide_index=True, use_container_width=True)
            download(ew.rename(columns={"nation": "Nation", "Spiele": "Spiele mit Medaille"}),
                     "ewiger-medaillenspiegel.csv", "dl_ewig")
        st.caption("Grundlage: offizielle Medaillenspiegel je Spiele. 1924 zählt der Spiegel ein "
                   "Curling-Silber für Schweden und das Alpinismus-Gold (Gemischtes Team) anders "
                   "als die Gewinnerliste; siehe Wiki-Seite 1924.")

    # --- A2 Heimvorteil
    elif analyse == "Heimvorteil":
        st.subheader("Holen Gastgeber zu Hause mehr Medaillen?")
        st.caption("Medaillenanteil = Medaillen der Nation ÷ alle Medaillen der Spiele. Der Anteil "
                   "macht Spiele mit unterschiedlich vielen Wettbewerben vergleichbar. Vergleich mit "
                   "dem Durchschnitt der Spiele direkt davor und danach (soweit es die Nation gab).")
        tot = sp.groupby("jahr")["total"].sum()
        anteil = sp.assign(a=sp["total"] / sp["jahr"].map(tot) * 100).pivot_table(
            index="nation", columns="jahr", values="a", aggfunc="sum")
        js = sorted(alle_jahre)
        zeilen = []
        for j, land in sorted(gastgeber().items()):
            if j not in js:
                continue
            i = js.index(j)
            nachbarn = [x for x in (js[i - 1] if i > 0 else None, js[i + 1] if i + 1 < len(js) else None)
                        if x is not None and gab_es(land, x)]
            heim = anteil.at[land, j] if land in anteil.index and pd.notna(anteil.at[land, j]) else 0.0
            sonst = [anteil.at[land, x] if land in anteil.index and pd.notna(anteil.at[land, x]) else 0.0
                     for x in nachbarn]
            zeilen.append({"Spiele": f"{j} {land}", "jahr": j, "Gastgeber": land,
                           "Zu Hause %": round(heim, 1),
                           "Davor/danach %": round(sum(sonst) / len(sonst), 1) if sonst else None,
                           "Vergleich": ", ".join(map(str, nachbarn))})
        h = pd.DataFrame(zeilen).dropna(subset=["Davor/danach %"])
        h["Differenz Pp."] = (h["Zu Hause %"] - h["Davor/danach %"]).round(1)
        fig = go.Figure()
        for _, r in h.iterrows():  # Verbindungslinie je Spiele (Hantel)
            fig.add_scatter(x=[r["Davor/danach %"], r["Zu Hause %"]], y=[r["Spiele"]] * 2,
                            mode="lines", line=dict(color="#cccccc", width=2),
                            showlegend=False, hoverinfo="skip")
        fig.add_scatter(x=h["Davor/danach %"], y=h["Spiele"], mode="markers", name="Davor/danach",
                        marker=dict(size=11, color=SERIEN[1], line=dict(color="white", width=2)),
                        hovertemplate="<b>%{y}</b><br>Davor/danach: %{x:.1f} %<extra></extra>")
        fig.add_scatter(x=h["Zu Hause %"], y=h["Spiele"], mode="markers", name="Zu Hause",
                        marker=dict(size=11, color=SERIEN[0], line=dict(color="white", width=2)),
                        hovertemplate="<b>%{y}</b><br>Zu Hause: %{x:.1f} %<extra></extra>")
        fig.update_layout(height=max(320, 28 * len(h) + 100), plot_bgcolor="white",
                          margin=dict(l=10, r=10, t=40, b=10),
                          legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0),
                          xaxis=dict(title="Anteil an allen Medaillen (%)", gridcolor="#eeeeee",
                                     zeroline=False, rangemode="tozero"),
                          yaxis=dict(title=None, autorange="reversed"))
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        besser = (h["Differenz Pp."] > 0).sum()
        st.markdown(f"In **{besser} von {len(h)}** Fällen war der Medaillenanteil zu Hause höher; "
                    f"im Mittel um **{h['Differenz Pp.'].mean():+.1f} Prozentpunkte**.")
        with st.expander("Als Tabelle"):
            st.dataframe(h.drop(columns="jahr"), hide_index=True, use_container_width=True)
            download(h.drop(columns="jahr"), "heimvorteil.csv", "dl_heim")
        st.caption("Eine einfache Gegenüberstellung, keine Ursachenanalyse: Gastgeber stellen oft "
                   "grössere Teams, und Programme ändern sich. AIN (2026) ist nicht mitgezählt.")

    # --- A3 Konzentration
    elif analyse == "Konzentration":
        st.subheader("Wie stark konzentrieren sich die Medaillen auf wenige Nationen?")
        zeilen = []
        for j, g in sp.groupby("jahr"):
            a = g["total"] / g["total"].sum()
            hhi = (a ** 2).sum() * 10000
            zeilen.append({"Jahr": str(j), "Nationen mit Medaille": len(g),
                           "Top-3-Anteil %": round(a.nlargest(3).sum() * 100, 1),
                           "HHI": round(hhi), "Effektive Anzahl Nationen": round(10000 / hhi, 1)})
        k = pd.DataFrame(zeilen)
        c1, c2 = st.columns(2)
        for spalte, ziel, farbe in (("Top-3-Anteil %", c1, SERIEN[0]),
                                    ("Effektive Anzahl Nationen", c2, SERIEN[2])):
            fig = go.Figure()
            linien(fig, k["Jahr"], k[spalte], spalte, farbe)
            fig.update_traces(hovertemplate="%{x}: %{y}<extra></extra>")
            fig.update_layout(title=dict(text=spalte, font=dict(size=15)), height=340,
                              plot_bgcolor="white", showlegend=False,
                              margin=dict(l=10, r=10, t=50, b=10),
                              xaxis=dict(type="category", title=None),
                              yaxis=dict(gridcolor="#eeeeee", zeroline=False, rangemode="tozero"))
            ziel.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        st.caption("Top-3-Anteil: Anteil der drei medaillenstärksten Nationen an allen Medaillen. "
                   "HHI (Herfindahl-Hirschman-Index) = Summe der quadrierten Marktanteile × 10 000, "
                   "wie in der Wettbewerbsanalyse. Effektive Anzahl Nationen = 10 000 ÷ HHI: so viele "
                   "gleich starke Nationen ergäben dieselbe Konzentration.")
        with st.expander("Als Tabelle"):
            st.dataframe(k, hide_index=True, use_container_width=True)
            download(k, "konzentration.csv", "dl_konz")

    # --- A4 Programm
    elif analyse == "Programm":
        st.subheader("Wie hat sich das Wettbewerbsprogramm entwickelt?")
        md = alle_medaillen()
        ev = md.drop_duplicates(["jahr", "sportart", "geschlecht", "wettbewerb"])
        kat = (ev.groupby(["jahr", "geschlecht"]).size().unstack(fill_value=0)
               .reindex(columns=["Männer", "Frauen", "Mixed", "Open"], fill_value=0))
        fig = go.Figure()
        for i, c in enumerate(kat.columns):
            fig.add_bar(x=kat.index, y=kat[c], name=c,
                        marker=dict(color=SERIEN[i], line=dict(color="white", width=2)),
                        hovertemplate=f"<b>%{{x}}</b> · {c}: %{{y}}<extra></extra>")
        fig.add_scatter(x=kat.index, y=kat.sum(axis=1), mode="text", text=kat.sum(axis=1),
                        textposition="top center", textfont=dict(color=TEXT_2), showlegend=False,
                        hoverinfo="skip")
        fig.update_layout(barmode="stack", height=420, plot_bgcolor="white", bargap=0.3,
                          margin=dict(l=10, r=10, t=40, b=10),
                          legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0),
                          xaxis=dict(type="category", title=None),
                          yaxis=dict(title="Wettbewerbe mit Medaillen", gridcolor="#eeeeee"))
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        frauen = (kat["Frauen"] + kat["Mixed"]) / kat.sum(axis=1) * 100
        st.markdown(f"Anteil Frauen- und Mixed-Wettbewerbe: **{frauen.iloc[0]:.0f} %** "
                    f"({kat.index[0]}) → **{frauen.iloc[-1]:.0f} %** ({kat.index[-1]}).")
        hm = ev.pivot_table(index="sportart", columns="jahr", values="wettbewerb", aggfunc="size",
                            fill_value=0)
        hm = hm.loc[hm.sum(axis=1).sort_values(ascending=False).index]
        fig = go.Figure(go.Heatmap(
            z=hm.values, x=[str(c) for c in hm.columns], y=hm.index,
            text=hm.map(lambda v: str(v) if v else "").values, texttemplate="%{text}",
            colorscale=[[0, "#ffffff"]] + [[(i + 1) / len(SEQ_BLAU), c] for i, c in enumerate(SEQ_BLAU)],
            xgap=2, ygap=2, colorbar=dict(title="Wettbewerbe"),
            hovertemplate="<b>%{y}</b> %{x}: %{z} Wettbewerbe<extra></extra>"))
        fig.update_layout(height=max(350, 24 * len(hm) + 120), plot_bgcolor="white",
                          margin=dict(l=10, r=10, t=10, b=10),
                          xaxis=dict(side="top", type="category"), yaxis=dict(autorange="reversed"))
        st.subheader("Wettbewerbe je Sportart")
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        st.caption("Gezählt sind Wettbewerbe mit vergebenen Medaillen (1928 ohne die abgebrochenen "
                   "10 000 m im Eisschnelllauf).")

    # --- A5 Dominanz
    else:
        md = alle_medaillen()
        c1, c2 = st.columns([2, 1])
        sport = c1.selectbox("Sportart", sorted(md["sportart"].unique()),
                             index=sorted(md["sportart"].unique()).index("Langlauf")
                             if "Langlauf" in set(md["sportart"]) else 0, key="dom_sport")
        mass = c2.radio("Zählen", ["Alle Medaillen", "Nur Gold"], horizontal=True, key="dom_mass")
        d = md[md["sportart"] == sport]
        if mass == "Nur Gold":
            d = d[d["medaille"] == "Gold"]
        st.subheader(f"Wer hat {sport} wann dominiert?")
        hm = d.pivot_table(index="nation", columns="jahr", values="medaille", aggfunc="size",
                           fill_value=0)
        hm = hm.loc[hm.sum(axis=1).sort_values(ascending=False).index].head(15)
        anteil = hm / d.groupby("jahr").size().reindex(hm.columns) * 100
        fig = go.Figure(go.Heatmap(
            z=anteil.values, x=[str(c) for c in hm.columns], y=hm.index,
            text=hm.map(lambda v: str(v) if v else "").values, texttemplate="%{text}",
            customdata=hm.values,
            colorscale=[[0, "#ffffff"]] + [[(i + 1) / len(SEQ_BLAU), c] for i, c in enumerate(SEQ_BLAU)],
            zmin=0, xgap=2, ygap=2, colorbar=dict(title="Anteil %"),
            hovertemplate="<b>%{y}</b> %{x}: %{customdata} (%{z:.0f} %)<extra></extra>"))
        fig.update_layout(height=max(320, 26 * len(hm) + 120), plot_bgcolor="white",
                          margin=dict(l=10, r=10, t=10, b=10),
                          xaxis=dict(side="top", type="category"), yaxis=dict(autorange="reversed"))
        st.plotly_chart(fig, use_container_width=True, config=PLOT_CFG)
        st.caption("Zahl = Medaillen der Nation in dieser Sportart; Farbe = Anteil an allen "
                   "Medaillen der Sportart an diesen Spielen. Die 15 erfolgreichsten Nationen. "
                   "Grundlage: Gewinnerlisten (Teams zählen je eine Medaille).")


# ---------------------------------------------------------------- 8 Profile: Nation und Person
def zaehle(d, nach):
    z = (d.groupby([nach, "medaille"], observed=False).size().unstack("medaille", fill_value=0)
         .reindex(columns=MEDAILLEN, fill_value=0).reset_index())
    z["Total"] = z[MEDAILLEN].sum(axis=1)
    return z[z["Total"] > 0]


with tab8:
    st.caption(f"Profile über alle erfassten Spiele ({min(alle_jahre)}–{max(alle_jahre)}); "
               "die Filter links gelten hier nicht.")
    profil = st.radio("Profil", ["Nation", "Athletin / Athlet"], horizontal=True, key="profil")
    md = alle_medaillen()
    sp_all = alle_spiegel()

    # --- B7/B8 Nationenprofil (Schweiz vorausgewählt)
    if profil == "Nation":
        nationen = sorted(sp_all["nation"].unique())
        nat = st.selectbox("Nation", nationen,
                           index=nationen.index("Schweiz") if "Schweiz" in nationen else 0, key="prof_nat")
        s_n = sp_all[sp_all["nation"] == nat]
        m_n = md[md["nation"] == nat]
        heim = [j for j, land in sorted(gastgeber().items()) if land == nat]
        raenge = pd.to_numeric(s_n["rang"], errors="coerce")

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Medaillen", int(s_n["total"].sum()),
                  f"{int(s_n['gold'].sum())} Gold · {int(s_n['silber'].sum())} Silber · "
                  f"{int(s_n['bronze'].sum())} Bronze", delta_color="off", delta_arrow="off")
        k2.metric("Spiele mit Medaille", s_n["jahr"].nunique())
        if raenge.notna().any():
            best = s_n.loc[raenge.idxmin()]
            k3.metric("Bester Rang", f"{int(raenge.min())}.", str(best["jahr"]),
                      delta_color="off", delta_arrow="off")
        else:
            k3.metric("Bester Rang", "–")
        k4.metric("Heimspiele", len(heim), ", ".join(map(str, heim)) if heim else None,
                  delta_color="off", delta_arrow="off")

        st.subheader("Medaillen je Spiele")
        js = [j for j in sorted(alle_jahre) if gab_es(nat, j)]
        verlauf = (s_n.set_index("jahr")[["gold", "silber", "bronze", "total"]]
                   .reindex(js, fill_value=0).reset_index())
        verlauf.columns = ["jahr"] + MEDAILLEN + ["Total"]
        verlauf["Jahr"] = [f"{j} 🏠" if j in heim else str(j) for j in verlauf["jahr"]]
        st.plotly_chart(saeulen(verlauf, "Jahr"), use_container_width=True, config=PLOT_CFG)
        st.caption("🏠 = Heimspiele. Gezeigt sind nur Spiele, in denen es die Nation als Team gab "
                   "(siehe Hinweis im Tab «Vergleich»). Grundlage: offizielle Medaillenspiegel.")

        if len(m_n):
            c1, c2 = st.columns(2)
            with c1:
                st.subheader("Stärkste Sportarten")
                sp_z = zaehle(m_n, "sportart").sort_values(["Gold", "Silber", "Bronze"], ascending=False)
                st.plotly_chart(gestapelt(sp_z.head(10), "sportart"), use_container_width=True,
                                config=PLOT_CFG)
            with c2:
                st.subheader("Erfolgreichste Personen")
                p_z = zaehle(personen(m_n), "athlet").sort_values(
                    ["Gold", "Silber", "Bronze", "athlet"], ascending=[False, False, False, True])
                st.plotly_chart(gestapelt(p_z.head(10), "athlet"), use_container_width=True,
                                config=PLOT_CFG)
            erste = m_n.sort_values("jahr").iloc[0]
            erstes_gold = m_n[m_n["medaille"] == "Gold"].sort_values("jahr")
            txt = (f"Erste Medaille: **{erste['jahr']}**, {erste['medaille']} im "
                   f"{erste['sportart']} ({erste['geschlecht']}, {erste['wettbewerb']})")
            if len(erstes_gold):
                g = erstes_gold.iloc[0]
                txt += (f" · erstes Gold: **{g['jahr']}**, {g['sportart']} "
                        f"({g['geschlecht']}, {g['wettbewerb']})")
            st.markdown(txt + ".")
            with st.expander(f"Alle {len(m_n)} Medaillen als Tabelle"):
                tab_n = (m_n.sort_values(["jahr", "medaille"], ascending=[False, True])
                         [["jahr", "sportart", "geschlecht", "wettbewerb", "medaille", "athleten"]]
                         .rename(columns={"jahr": "Jahr", "sportart": "Sportart",
                                          "geschlecht": "Kategorie", "wettbewerb": "Wettbewerb",
                                          "medaille": "Medaille", "athleten": "Athleten"}))
                st.dataframe(tab_n, hide_index=True, use_container_width=True)
                download(tab_n, f"medaillen-{nat}.csv", "dl_nation")
            st.caption("Sportarten und Personen zählen nach den Gewinnerlisten (Teammedaillen "
                       "zählen für jedes Teammitglied). In wenigen Fällen weichen sie vom offiziellen "
                       "Medaillenspiegel ab, z. B. 1924 Curling (siehe Wiki).")

    # --- B6 Athletenkarriere
    else:
        pers = personen(md)
        z = zaehle(pers, "athlet").sort_values(["Gold", "Silber", "Bronze"], ascending=False)
        namen = list(z["athlet"])
        st.caption("Tipp: Ins Feld tippen, um nach einem Namen zu suchen. Die Liste ist nach "
                   "Erfolg sortiert.")
        wer = st.selectbox("Person", namen, index=0, key="prof_person")
        p = pers[pers["athlet"] == wer].sort_values(["jahr", "medaille"])
        nat_p = sorted(p["nation"].unique())
        k1, k2, k3 = st.columns(3)
        k1.metric("Medaillen", len(p),
                  " · ".join(f"{(p['medaille'] == m).sum()} {m}" for m in MEDAILLEN),
                  delta_color="off", delta_arrow="off")
        k2.metric("Spiele", p["jahr"].nunique(), f"{p['jahr'].min()}–{p['jahr'].max()}",
                  delta_color="off", delta_arrow="off")
        k3.metric("Nation", ", ".join(nat_p))
        verlauf = zaehle(p, "jahr")
        st.plotly_chart(saeulen(verlauf, "jahr", hoehe=320), use_container_width=True,
                        config=PLOT_CFG)
        tab_p = (p[["jahr", "sportart", "geschlecht", "wettbewerb", "medaille", "nation", "athleten"]]
                 .rename(columns={"jahr": "Jahr", "sportart": "Sportart", "geschlecht": "Kategorie",
                                  "wettbewerb": "Wettbewerb", "medaille": "Medaille", "nation": "Nation",
                                  "athleten": "Team / Athlet"}))
        st.dataframe(tab_p, hide_index=True, use_container_width=True)
        download(tab_p, f"medaillen-{wer}.csv", "dl_person")
        st.caption("Die Zuordnung erfolgt über den Namen, wie er in der Quelle steht. Gleichnamige "
                   "Personen werden daher zusammengezählt, und unterschiedliche Schreibweisen "
                   "derselben Person getrennt geführt.")

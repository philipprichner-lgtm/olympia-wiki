"""Gemeinsame Einstellungen und Übersetzungen für import_spiele.py und build_spiele.py.

Neue Spiele: Eintrag in SPIELE ergänzen, Rohdaten nach raw/ legen, fehlende Übersetzungen
unten ergänzen (das Import-Skript meldet sie), Texte in scripts/texte/<jahr>-*.md schreiben.
"""

SPIELE = {
    2026: {"slug": "2026-milano-cortina", "ort": "Milano Cortina", "abruf": "2026-12-14",
           "wettbewerbe": 116},
    2022: {"slug": "2022-peking", "ort": "Peking", "abruf": "2026-12-14",
           "wettbewerbe": 109},
    2018: {"slug": "2018-pyeongchang", "ort": "Pyeongchang", "abruf": "2026-12-14",
           "wettbewerbe": 102},
    2014: {"slug": "2014-sotschi", "ort": "Sotschi", "abruf": "2026-12-14",
           "wettbewerbe": 98,
           # Die Gewinnerliste zeigt die Biathlon-Staffeln noch vor der Neuverteilung
           # (Frauen 19.5.2022, Männer 19.9.2025). Diese Zeilen werden ersetzt.
           "korrekturen": {"datei": "wikipedia-2014-biathlon-staffeln-2026-12-14.csv",
                           "quellen": {"Men's events": "https://en.wikipedia.org/wiki/Biathlon_at_the_2014_Winter_Olympics_%E2%80%93_Men%27s_relay",
                                       "Women's events": "https://en.wikipedia.org/wiki/Biathlon_at_the_2014_Winter_Olympics_%E2%80%93_Women%27s_relay"}}},
    2010: {"slug": "2010-vancouver", "ort": "Vancouver", "abruf": "2026-12-14",
           "wettbewerbe": 86,
           # Gewinnerliste zeigt in der Biathlon-Staffel der Männer noch RUS Bronze
           # (Neuverteilung an SWE am 19.9.2025)
           "korrekturen": {"datei": "wikipedia-2010-biathlon-staffel-maenner-2026-12-14.csv",
                           "quellen": {"": "https://en.wikipedia.org/wiki/Biathlon_at_the_2010_Winter_Olympics_%E2%80%93_Men%27s_relay"}}},
    2006: {"slug": "2006-turin", "ort": "Turin", "abruf": "2026-12-14",
           "wettbewerbe": 84},
    2002: {"slug": "2002-salt-lake-city", "ort": "Salt Lake City", "abruf": "2026-12-14",
           "wettbewerbe": 78},
    1998: {"slug": "1998-nagano", "ort": "Nagano", "abruf": "2026-12-14",
           "wettbewerbe": 68},
    1994: {"slug": "1994-lillehammer", "ort": "Lillehammer", "abruf": "2026-12-14",
           "wettbewerbe": 61},
    1992: {"slug": "1992-albertville", "ort": "Albertville", "abruf": "2026-12-14",
           "wettbewerbe": 57},
    1988: {"slug": "1988-calgary", "ort": "Calgary", "abruf": "2026-12-14",
           "wettbewerbe": 46},
    1984: {"slug": "1984-sarajevo", "ort": "Sarajevo", "abruf": "2026-12-14",
           "wettbewerbe": 39},
    1980: {"slug": "1980-lake-placid", "ort": "Lake Placid", "abruf": "2026-12-16",
           "wettbewerbe": 38},
    1976: {"slug": "1976-innsbruck", "ort": "Innsbruck", "abruf": "2026-12-16",
           "wettbewerbe": 37},
    1972: {"slug": "1972-sapporo", "ort": "Sapporo", "abruf": "2026-12-16",
           "wettbewerbe": 35},
    1968: {"slug": "1968-grenoble", "ort": "Grenoble", "abruf": "2026-12-16",
           "wettbewerbe": 35},
    1964: {"slug": "1964-innsbruck", "ort": "Innsbruck", "abruf": "2026-12-16",
           "wettbewerbe": 34},
    1960: {"slug": "1960-squaw-valley", "ort": "Squaw Valley", "abruf": "2026-12-16",
           "wettbewerbe": 27},
    1956: {"slug": "1956-cortina-dampezzo", "ort": "Cortina d'Ampezzo", "abruf": "2026-12-16",
           "wettbewerbe": 24},
    1952: {"slug": "1952-oslo", "ort": "Oslo", "abruf": "2026-12-16",
           "wettbewerbe": 22},
    1948: {"slug": "1948-st-moritz", "ort": "St. Moritz", "abruf": "2026-12-16",
           "wettbewerbe": 22},
    1936: {"slug": "1936-garmisch-partenkirchen", "ort": "Garmisch-Partenkirchen", "abruf": "2026-12-16",
           "wettbewerbe": 17},
    1932: {"slug": "1932-lake-placid", "ort": "Lake Placid", "abruf": "2026-12-16",
           "wettbewerbe": 14},
    # 14 Wettbewerbe ausgeschrieben, Medaillen nur in 13 (10 000 m Eisschnelllauf abgebrochen)
    1928: {"slug": "1928-st-moritz", "ort": "St. Moritz", "abruf": "2026-12-16",
           "wettbewerbe": 13,
           "ohne_medaillen": "Eisschnelllauf 10 000 m Männer: wegen tauenden Eises abgebrochen, keine Medaillen vergeben."},
    # Gewinnerliste minus Medaillenspiegel, je Nation [G, S, B]: in den Quellen widersprüchlich (siehe wiki/log.md)
    1924: {"slug": "1924-chamonix", "ort": "Chamonix", "abruf": "2026-12-16",
           "wettbewerbe": 16,
           "abweichungen": {"SWE": [0, 1, 0],   # Curling: zwei schwedische Teams mit Silber in der Gewinnerliste
                            "ZZX": [-1, 0, 0]}},  # Alpinismus-Gold (Everest 1922) nur im Medaillenspiegel
}
REIHENFOLGE = [1924, 1928, 1932, 1936, 1948, 1952, 1956, 1960, 1964, 1968, 1972, 1976, 1980,
               1984, 1988, 1992, 1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026]


def quelle_spiegel(jahr):
    return f"https://en.wikipedia.org/wiki/{jahr}_Winter_Olympics_medal_table"


def quelle_gewinner(jahr):
    return f"https://en.wikipedia.org/wiki/List_of_{jahr}_Winter_Olympics_medal_winners"


NATIONEN = {  # englischer Name (Wikipedia) -> (IOC-Code, deutscher Name)
    "Norway": ("NOR", "Norwegen"), "United States": ("USA", "USA"),
    "Netherlands": ("NED", "Niederlande"), "Italy": ("ITA", "Italien"),
    "Germany": ("GER", "Deutschland"), "France": ("FRA", "Frankreich"),
    "Sweden": ("SWE", "Schweden"), "Switzerland": ("SUI", "Schweiz"),
    "Austria": ("AUT", "Österreich"), "Japan": ("JPN", "Japan"),
    "Canada": ("CAN", "Kanada"), "China": ("CHN", "China"),
    "South Korea": ("KOR", "Südkorea"), "Australia": ("AUS", "Australien"),
    "Great Britain": ("GBR", "Grossbritannien"), "Czech Republic": ("CZE", "Tschechien"),
    "Slovenia": ("SLO", "Slowenien"), "Spain": ("ESP", "Spanien"),
    "Mixed team": ("ZZX", "Gemischtes Team"),  # 1924: Alpinismus-Preis an die Everest-Expedition 1922
    "Romania": ("ROU", "Rumänien"),
    "United Team of Germany": ("EUA", "Gesamtdeutsche Mannschaft"),
    "Brazil": ("BRA", "Brasilien"), "Kazakhstan": ("KAZ", "Kasachstan"),
    "Poland": ("POL", "Polen"), "New Zealand": ("NZL", "Neuseeland"),
    "Finland": ("FIN", "Finnland"), "Latvia": ("LAT", "Lettland"),
    "Denmark": ("DEN", "Dänemark"), "Estonia": ("EST", "Estland"),
    "Georgia": ("GEO", "Georgien"), "Bulgaria": ("BUL", "Bulgarien"),
    "Belgium": ("BEL", "Belgien"), "Hungary": ("HUN", "Ungarn"),
    "Slovakia": ("SVK", "Slowakei"), "Belarus": ("BLR", "Belarus"),
    "Ukraine": ("UKR", "Ukraine"),
    "Individual Neutral Athletes": ("AIN", "Individuelle Neutrale Athleten"),
    "ROC": ("ROC", "ROC"), "Russia": ("RUS", "Russland"), "Croatia": ("CRO", "Kroatien"),
    "Olympic Athletes from Russia": ("OAR", "Olympische Athleten aus Russland"),
    "Liechtenstein": ("LIE", "Liechtenstein"), "Uzbekistan": ("UZB", "Usbekistan"),
    "Unified Team": ("EUN", "Vereintes Team"), "Czechoslovakia": ("TCH", "Tschechoslowakei"),
    "Luxembourg": ("LUX", "Luxemburg"), "North Korea": ("PRK", "Nordkorea"),
    "Soviet Union": ("URS", "Sowjetunion"), "East Germany": ("GDR", "DDR"),
    "West Germany": ("FRG", "BR Deutschland"), "Yugoslavia": ("YUG", "Jugoslawien"),
}
# Teams ohne eigenes Land im Medaillenspiegel-Rang (vom IOC nicht gewertet)
OHNE_RANG = {"AIN"}

SPORTARTEN = {
    "Alpine skiing": "Ski Alpin", "Biathlon": "Biathlon", "Bobsleigh": "Bob",
    "Cross-country skiing": "Langlauf", "Curling": "Curling",
    "Military patrol": "Militärpatrouille",  # 1924, laut IOC seit 2006 offiziell
    "Figure skating": "Eiskunstlauf", "Freestyle skiing": "Freestyle-Skiing",
    "Ice hockey": "Eishockey", "Ice Hockey": "Eishockey", "Luge": "Rodeln",
    "Nordic combined": "Nordische Kombination",
    "Short-track speed skating": "Shorttrack", "Short track speed skating": "Shorttrack",
    "Skeleton": "Skeleton", "Ski jumping": "Skispringen",
    "Ski mountaineering": "Skibergsteigen", "Snowboarding": "Snowboard",
    "Speed skating": "Eisschnelllauf",
}

# Sonderfälle: (Sportart, Abschnitt, Wettbewerb) bzw. (Sportart, Wettbewerb)
WETTBEWERB_ABSCHNITT = {
    ("Freestyle skiing", "Mixed team event", "Aerials"): "Team-Aerials",
}
WETTBEWERB_SPORT = {
    ("Curling", "Men"): "Turnier", ("Curling", "Women"): "Turnier",
    ("Curling", "Mixed doubles"): "Mixed Doubles",
    ("Figure skating", "singles"): "Einzel", ("Luge", "singles"): "Einsitzer",
    ("Luge", "doubles"): "Doppelsitzer", ("Luge", "Doubles"): "Doppelsitzer",
    ("Figure skating", "Ladies' singles"): "Einzel", ("Skeleton", "Men's"): "Einzel", ("Skeleton", "Men's individual"): "Einzel", ("Bobsleigh", "Five-man"): "Fünferbob",  # 1928
     # Schreibweise 1948
   
    ("Skeleton", "Women's"): "Einzel", ("Ski mountaineering", "relay"): "Staffel",
    ("Biathlon", "Individual"): "Einzel",
    # Schreibweisen 2010 (Distanz im Namen)
    ("Biathlon", "10 km sprint"): "Sprint", ("Biathlon", "7.5 km sprint"): "Sprint",
    ("Biathlon", "12.5 km pursuit"): "Verfolgung", ("Biathlon", "10 km pursuit"): "Verfolgung",
    ("Biathlon", "15 km mass start"): "Massenstart", ("Biathlon", "12.5 km mass start"): "Massenstart",
    ("Biathlon", "20 km individual"): "Einzel", ("Biathlon", "15 km individual"): "Einzel",
    ("Biathlon", "4 × 7.5 km relay"): "Staffel", ("Biathlon", "4 × 6 km relay"): "Staffel",
    ("Curling", "team"): "Turnier", ("Ice hockey", "team"): "Turnier",
    # Schreibweisen 2006
    ("Biathlon", "individual"): "Einzel",
    # Schreibweisen 2002
    ("Curling", "Men's"): "Turnier", ("Curling", "Women's"): "Turnier",
    # Schreibweisen 1998 (Biathlon nur mit Distanz)
    # Schreibweisen 1984
    ("Figure skating", "Men"): "Einzel", ("Figure skating", "Ladies"): "Einzel",
    ("Nordic combined", "individual"): "Einzel",
    ("Ski jumping", "normal hill"): "Normalschanze Einzel",
    ("Ski jumping", "large hill"): "Grossschanze Einzel",
    ("Nordic combined", "Men's"): "Einzel",  # Schreibweise 1964
    ("Figure skating", "Men's"): "Einzel", ("Figure skating", "Ladies'"): "Einzel",  # Schreibweise 1956
    ("Ski jumping", "individual"): "Einzel",  # 1960: nur ein Springen, Schanze in der Quelle nicht genannt
    ("Biathlon", "20 km"): "Einzel", ("Biathlon", "15 km"): "Einzel",
    ("Biathlon", "10 km"): "Sprint", ("Biathlon", "7.5 km"): "Sprint",
    ("Biathlon", "4 × 7.5 km"): "Staffel", ("Biathlon", "4 x 7.5 km"): "Staffel", ("Nordic combined", "Individual"): "Einzel",
}
WETTBEWERB = {
    "Downhill": "Abfahrt", "Super-G": "Super-G", "Giant slalom": "Riesenslalom",
    "Slalom": "Slalom", "Team combined": "Team-Kombination", "Combined": "Kombination",
    "Sprint": "Sprint", "Pursuit": "Verfolgung", "Mass start": "Massenstart",
    "Relay": "Staffel", "Two-man": "Zweierbob", "Four-man": "Viererbob",
    "monobob": "Monobob", "Two-woman": "Zweierbob",
    "10 kilometre freestyle": "10 km Freistil", "10 kilometre classical": "10 km klassisch",
    "15 kilometre classical": "15 km klassisch", "15 kilometre freestyle": "15 km Freistil",
    "30 kilometre classical": "30 km klassisch", "15 kilometre skiathlon": "15 km Skiathlon",
    "20 kilometre skiathlon": "20 km Skiathlon", "30 kilometre skiathlon": "30 km Skiathlon",
    "30 kilometre freestyle": "30 km Freistil", "50 kilometre freestyle": "50 km Freistil",
    "50 kilometre classical": "50 km klassisch",
    "4 × 5 kilometre relay": "Staffel 4 × 5 km", "4 × 7.5 kilometre relay": "Staffel 4 × 7,5 km",
    "4 × 10 kilometre relay": "Staffel 4 × 10 km",
    "Sprint classical": "Sprint klassisch", "Sprint freestyle": "Sprint Freistil",
    "Team sprint freestyle": "Teamsprint Freistil", "Team sprint classical": "Teamsprint klassisch",
    "Pair skating": "Paarlauf", "Ice dance": "Eistanz", "Team event": "Teamwettbewerb",
    "Aerials": "Aerials", "Big air": "Big Air", "Halfpipe": "Halfpipe",
    "Slopestyle": "Slopestyle", "Moguls": "Buckelpiste", "Dual moguls": "Dual Moguls",
    "Ski cross": "Skicross", "Team aerials": "Team-Aerials", "tournament": "Turnier",
    "Team relay": "Teamstaffel",
    "Individual large hill/10 km": "Einzel Grossschanze / 10 km",
    "Individual normal hill/10 km": "Einzel Normalschanze / 10 km",
    "Team large hill/2 x 7.5 km": "Team Grossschanze / 2 × 7,5 km",
    "Team large hill/4 x 5 km": "Team Grossschanze / 4 × 5 km",
    "500 metres": "500 m", "1000 metres": "1000 m", "1500 metres": "1500 m",
    "3000 metres": "3000 m", "5000 metres": "5000 m", "10,000 metres": "10 000 m",
    "5000 metre relay": "Staffel 5000 m", "3000 metre relay": "Staffel 3000 m",
    "2000 metre relay": "Staffel 2000 m", "team": "Team",
    "normal hill individual": "Normalschanze Einzel", "large hill individual": "Grossschanze Einzel",
    "large hill super team": "Grossschanze Super-Team", "large hill team": "Grossschanze Team",
    "normal hill team": "Normalschanze Team",
    "sprint": "Sprint", "Parallel giant slalom": "Parallel-Riesenslalom",
    "Snowboard cross": "Snowboardcross", "Team snowboard cross": "Team-Snowboardcross",
    "Team pursuit": "Teamverfolgung",
    # Schreibweisen 2014 (Gross-/Kleinschreibung wird ignoriert)
    "Team trophy": "Teamwettbewerb", "Team sprint": "Teamsprint", "parallel slalom": "Parallelslalom",
    "large hill/10 km": "Einzel Grossschanze / 10 km", "normal hill/10 km": "Einzel Normalschanze / 10 km",
    "10000 metres": "10 000 m",
    # Schreibweisen 2010
    "10 km": "10 km", "15 km": "15 km", "30 km": "30 km", "50 km": "50 km",
    "15 km pursuit": "15 km Verfolgung", "30 km pursuit": "30 km Verfolgung",
    "4 x 10 km relay": "Staffel 4 × 10 km", "4 x 5 km relay": "Staffel 4 × 5 km", "Pairs": "Paarlauf",
    "individual LH/10 km": "Einzel Grossschanze / 10 km", "individual NH/10 km": "Einzel Normalschanze / 10 km",
    "team LH/4 x 5 km": "Team Grossschanze / 4 × 5 km",
    "500 m": "500 m", "1000 m": "1000 m", "1500 m": "1500 m", "3000 m": "3000 m", "5000 m": "5000 m",
    "10000 m": "10 000 m", "5000 m relay": "Staffel 5000 m", "3000 m relay": "Staffel 3000 m",
    # Schreibweisen 2018
    "Mixed team": "Team", "Mixed relay": "Staffel", "relay": "Staffel",
    "Pairs skating": "Paarlauf", "Ice dancing": "Eistanz", "Big Air": "Big Air",
    "Team large hill/4 × 5 km": "Team Grossschanze / 4 × 5 km",
    "individual normal hill": "Normalschanze Einzel", "individual large hill": "Grossschanze Einzel",
    "team large hill": "Grossschanze Team",
    # Schreibweisen 2006
    "individual Gundersen": "Einzel Gundersen",
    # Schreibweisen 2002
    "2 × 10 kilometre pursuit": "2 × 10 km Verfolgung", "2 × 5 kilometre pursuit": "2 × 5 km Verfolgung",
    "30 kilometre freestyle mass start": "30 km Freistil Massenstart",
    "15 kilometre freestyle mass start": "15 km Freistil Massenstart",
    # Schreibweisen 1998
    "5 km classical": "5 km klassisch", "10 km classical": "10 km klassisch",
    "15 km classical": "15 km klassisch", "30 km classical": "30 km klassisch",
    "30 km freestyle": "30 km Freistil", "50 km freestyle": "50 km Freistil",
    "15 km freestyle pursuit": "15 km Freistil Verfolgung",
    # Schreibweisen 1984 (Langlauf ohne Stilangabe in der Quelle)
    "5 km": "5 km", "20 km": "20 km",
    "4 × 10 km": "Staffel 4 × 10 km", "4 × 5 km": "Staffel 4 × 5 km",
    "1,000 metres": "1000 m", "1,500 metres": "1500 m", "3,000 metres": "3000 m",
    "5,000 metres": "5000 m",
    # Schreibweisen 1976
    "4×10 km": "Staffel 4 × 10 km", "4×5 km": "Staffel 4 × 5 km",
    # Schreibweisen 1924
    "Military patrol": "Militärpatrouille", "All-round": "Mehrkampf",
    # Schreibweisen 1952
    "18 km": "18 km", "4×10 km relay": "Staffel 4 × 10 km",
    # Schreibweisen 1960
    "4 × 10 km relay": "Staffel 4 × 10 km", "3 × 5 km relay": "Staffel 3 × 5 km",
    # Schreibweisen 1964
    "3 x 5 km relay": "Staffel 3 × 5 km",
    # Schreibweisen 1972
    "3×5 km": "Staffel 3 × 5 km", "10000 metres": "10 000 m",
    # Schreibweisen 1988
    "20 kilometre freestyle": "20 km Freistil",
    # Schreibweisen 1994
    "5 kilometre classical": "5 km klassisch",
    "10 kilometre freestyle pursuit": "10 km Freistil Verfolgung",
    "15 kilometre freestyle pursuit": "15 km Freistil Verfolgung",
    "Combined 5 km + 10 km pursuit": "Verfolgung 5 km + 10 km",
    "4 × 10 km relay": "Staffel 4 × 10 km", "4 × 5 km relay": "Staffel 4 × 5 km",
    "Individual, normal hill": "Normalschanze Einzel", "Individual, large hill": "Grossschanze Einzel",
    "1,000 m": "1000 m", "1,500 m": "1500 m", "3,000 m": "3000 m", "5,000 m": "5000 m",
    "10,000 m": "10 000 m", "5,000 m relay": "Staffel 5000 m", "3,000 m relay": "Staffel 3000 m",
}

MEDAILLE = {"Gold": "Gold", "Silver": "Silber", "Bronze": "Bronze"}


def geschlecht(sport, abschnitt, event):
    if abschnitt.startswith("Men"):
        return "Männer"
    if abschnitt.startswith("Women"):
        return "Frauen"
    if abschnitt.startswith("Mixed") or abschnitt == "Team event":
        return "Mixed"
    e = event.lower()
    if e.startswith("open"):
        return "Open"
    if e.startswith("women") or e.startswith("ladies") or "woman" in e:
        return "Frauen"
    if e.startswith("men") or e in ("two-man", "four-man", "five-man"):
        return "Männer"
    if sport == "Luge" and event == "Doubles":
        return "Open"  # wie 2022 ("Open doubles"): Doppelsitzer ohne Geschlechtertrennung
    if e.startswith("mixed") or event in ("Pair skating", "Ice dance", "Team event", "Team relay", "Team trophy", "Pairs",
                                          "Pairs skating", "Ice dancing"):
        return "Mixed"
    if sport == "Nordic combined":
        return "Männer"  # olympisch bisher nur Männerwettbewerbe
    if sport == "Ski jumping":
        return "Männer"  # ohne Angabe: vor 2014 gab es nur Männerwettbewerbe (z. B. 2002)
    if sport == "Cross-country skiing":
        return "Männer"  # ohne Angabe (1948): Langlauf der Frauen erst ab 1952 olympisch
    if sport == "Military patrol":
        return "Männer"  # 1924 nur Männer (Frauen laut Quelle nur im Eiskunstlauf)
    if sport == "Speed skating":
        return "Männer"  # ohne Angabe (1952): Eisschnelllauf der Frauen erst ab 1960 olympisch
    raise ValueError(f"Kategorie unklar: {sport} / {event}")


def wettbewerb_de(sport, abschnitt, event):
    if (sport, abschnitt, event) in WETTBEWERB_ABSCHNITT:
        return WETTBEWERB_ABSCHNITT[(sport, abschnitt, event)]
    event = event.replace(" / ", "/")
    kurz = event
    for p in ("Men's ", "Women's ", "Mixed ", "Open "):
        if kurz.startswith(p):
            kurz = kurz[len(p):]
            break
    for key in ((sport, event), (sport, kurz)):
        if key in WETTBEWERB_SPORT:
            return WETTBEWERB_SPORT[key]
    if kurz in WETTBEWERB:
        return WETTBEWERB[kurz]
    klein = {k.lower(): v for k, v in WETTBEWERB.items()}
    if kurz.lower() in klein:
        return klein[kurz.lower()]
    raise ValueError(f"Keine Übersetzung: {sport} / {event}")


def slug(name):
    s = name.lower()
    for a, b in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), (" ", "-")):
        s = s.replace(a, b)
    return s

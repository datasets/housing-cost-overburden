"""Build data/housing-cost-overburden.csv from Eurostat ilc_lvho07a (archive/raw/, run scripts/fetch.sh first).
    python3 scripts/build.py        (standard library only)

One row per country (or aggregate) and year: the share of the population living in households that spend more than
40% of disposable income on housing, for everyone, for people below and above the at-risk-of-poverty threshold
(60% of median income), and for under-18s, 18-64s and over-65s (both sexes). Eurostat's flags are kept in one column.
Stops on an unknown geography code.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAMES = {"AL": "Albania", "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CH": "Switzerland", "CY": "Cyprus", "CZ": "Czechia",
         "DE": "Germany", "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France",
         "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IS": "Iceland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
         "LV": "Latvia", "ME": "Montenegro", "MK": "North Macedonia", "MT": "Malta", "NL": "Netherlands", "NO": "Norway",
         "PL": "Poland", "PT": "Portugal", "RO": "Romania", "RS": "Serbia", "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia",
         "TR": "Türkiye", "UK": "United Kingdom", "XK": "Kosovo", "EU27_2020": "European Union (27 countries)"}
COLS = {("TOTAL", "TOTAL"): "overburden_rate", ("B_60", "TOTAL"): "overburden_rate_below_poverty_line",
        ("A_60", "TOTAL"): "overburden_rate_above_poverty_line", ("TOTAL", "Y_LT18"): "overburden_rate_under_18",
        ("TOTAL", "Y18-64"): "overburden_rate_18_64", ("TOTAL", "Y_GE65"): "overburden_rate_65_plus"}
SKIP = {"EA", "EA18", "EA19", "EA20", "EA21", "EU", "EU27_2007", "EU28"}  # older or overlapping aggregates


def fail(msg):
    raise SystemExit(f"build: {msg}")


by = {}
for r in csv.DictReader(open(ROOT / "archive" / "raw" / "ilc_lvho07a.csv", newline="", encoding="utf-8")):
    col = COLS.get((r["rskpovth"], r["age"]))
    if r["sex"] != "T" or r["unit"] != "PC" or not col or r["geo"] in SKIP:
        continue
    if r["geo"] not in NAMES:
        fail(f"unknown geo {r['geo']}")
    row = by.setdefault((r["geo"], r["TIME_PERIOD"]), {"year": r["TIME_PERIOD"], "geo": r["geo"], "country": NAMES[r["geo"]], "flags": set()})
    row[col] = r["OBS_VALUE"]
    for flag in r["OBS_FLAG"]:
        row["flags"].add(flag)
rows = []
for row in by.values():
    if not row.get("overburden_rate"):
        continue
    row["flags"] = "".join(sorted(row["flags"]))
    rows.append(row)
rows.sort(key=lambda r: (r["country"], r["year"]))
FIELDS = ["year", "geo", "country", *COLS.values(), "flags"]
with open(ROOT / "data" / "housing-cost-overburden.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(rows)
print(f"data/housing-cost-overburden.csv: {len(rows)} rows, {len({r['geo'] for r in rows})} areas, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")

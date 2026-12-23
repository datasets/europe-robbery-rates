"""Build robberies recorded by the police by European country and year from Eurostat.

Sources: Eurostat tables crim_off_cat (police-recorded offences since 2008), crim_gen (1993-2007, not comparable) and
demo_pjan (population of the EU, for the EU rate). Robbery is offence code ICCS0401.
Writes data/robberies.csv, data/robberies-1993-2007.csv and data/eu-total.csv.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data"
START = ["DATAFLOW", "LAST UPDATE", "freq"]
END = ["geo", "TIME_PERIOD", "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]

# Eurostat's copyright notice does not allow commercial reuse of data for countries outside the EU, EFTA and the
# official candidates, so only those three groups are kept. Status checked 23 December 2026. Add a country here when
# it becomes a candidate; take one out if it loses that status.
EU = {"AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "HR": "Croatia", "CY": "Cyprus", "CZ": "Czechia",
      "DK": "Denmark", "EE": "Estonia", "FI": "Finland", "FR": "France", "DE": "Germany", "EL": "Greece",
      "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LV": "Latvia", "LT": "Lithuania", "LU": "Luxembourg",
      "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania", "SK": "Slovakia",
      "SI": "Slovenia", "ES": "Spain", "SE": "Sweden"}
EFTA = {"IS": "Iceland", "LI": "Liechtenstein", "NO": "Norway", "CH": "Switzerland"}
CANDIDATES = {"AL": "Albania", "BA": "Bosnia and Herzegovina", "GE": "Georgia", "MD": "Moldova", "ME": "Montenegro",
              "MK": "North Macedonia", "RS": "Serbia", "TR": "Türkiye", "UA": "Ukraine"}
COUNTRIES = {**EU, **EFTA, **CANDIDATES}


def fetch(table, key, dims, keep=COUNTRIES, flags=False):
    """{(geo, year, unit): number} for the countries kept."""
    req = urllib.request.Request(f"{API}/{table}/{key}?format=SDMX-CSV", headers={"User-Agent": "DataHub (datahub.io)"})
    with urllib.request.urlopen(req, timeout=180) as r:
        reader = csv.DictReader(io.StringIO(r.read().decode("utf-8")))
    assert reader.fieldnames == START + dims + END, (table, reader.fieldnames)
    out = {}
    for r in reader:
        if r["geo"] not in keep or not r["OBS_VALUE"]:
            continue
        k = (r["geo"], int(r["TIME_PERIOD"]), r["unit"])
        assert r["freq"] == "A" and k not in out and r.get("iccs", "ICCS0401") == "ICCS0401", r
        # The crime tables carry no flags today. If Eurostat starts to mark breaks, the README and files need to say so.
        assert flags or not (r["OBS_FLAG"] or r["CONF_STATUS"]), r
        out[k] = float(r["OBS_VALUE"])
        assert out[k] >= 0, r
    assert out, table
    return out


def whole(v):
    assert v == int(v), v
    return int(v)


def since_2008():
    d = fetch("crim_off_cat", "A.ICCS0401..", ["iccs", "unit"])
    assert {u for _, _, u in d} == {"NR", "P_HTHAB"}, "units changed"
    keys = {k[:2] for k in d}
    assert all((*k, "NR") in d for k in keys), "a rate without a number"
    out = []
    for geo, y in sorted(keys, key=lambda k: (COUNTRIES[k[0]], k[1])):
        rate = d.get((geo, y, "P_HTHAB"))
        assert rate is None or rate < 400, (geo, y, rate)
        out.append({"country_code": geo, "country": COUNTRIES[geo], "year": y, "robberies": whole(d[geo, y, "NR"]),
                    "robberies_per_100000": "" if rate is None else round(rate, 2)})
    return out


def before_2008():
    d = fetch("crim_gen", "A.NR.ICCS0401.", ["unit", "iccs"])  # FX, metropolitan France, repeats FR and is not kept
    return [{"country_code": g, "country": COUNTRIES[g], "year": y, "robberies": whole(v)}
            for (g, y, _), v in sorted(d.items(), key=lambda kv: (COUNTRIES[kv[0][0]], kv[0][1]))]


def eu_total(rows):
    """Sum of today's 27 members. A missing country takes its last available figure, as in Eurostat's own EU total."""
    pop = {y: v for (_, y, _), v in
           fetch("demo_pjan", "A.NR.TOTAL.T.EU27_2020", ["unit", "age", "sex"], {"EU27_2020"}, flags=True).items()}
    n = {(r["country_code"], r["year"]): r["robberies"] for r in rows if r["country_code"] in EU}
    out = []
    for y in sorted({y for _, y in n}):
        total, filled = 0, []
        for geo in EU:
            last = max((z for g, z in n if g == geo and z <= y), default=None)
            assert last is not None, (geo, y)
            total += n[geo, last]
            if last < y:
                filled.append(EU[geo])
        if len(filled) > 3:  # too few countries have reported this year
            continue
        out.append({"year": y, "robberies": total, "robberies_per_100000": round(1e5 * total / pop[y], 2),
                    "carried_forward": "; ".join(sorted(filled))})
    return out


def write(name, rows):
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{name}: {len(rows)} rows, {min(r['year'] for r in rows)}-{max(r['year'] for r in rows)}")


def main():
    now, old = since_2008(), before_2008()
    eu = eu_total(now)
    assert min(r["year"] for r in now) == 2008 and max(r["year"] for r in now) >= 2024
    assert len(now) >= 610 and len({r["country"] for r in now}) >= 37, len(now)
    assert len(old) >= 420 and (min(r["year"] for r in old), max(r["year"] for r in old)) == (1993, 2007), len(old)
    assert len(eu) >= 17 and all(150000 < r["robberies"] < 500000 for r in eu)
    write("robberies.csv", now)
    write("robberies-1993-2007.csv", old)
    write("eu-total.csv", eu)


if __name__ == "__main__":
    main()

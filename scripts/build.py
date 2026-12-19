"""Build the estimated median age at first marriage in the US, by sex, since 1890, from the Census Bureau's
historical marital status table MS-2: https://www2.census.gov/programs-surveys/demo/tables/families/time-series/marital/ms2.xls

Rows are in reverse order; labels carry markers: "Census" (decennial census, 1890-1940), "r" (revised to the latest
census population; where a year appears twice the revised figure is kept), "s" (2014 redesign), "t" (population
estimate method change). Writes data/median-age-first-marriage.csv. Needs xlrd. Run: python3 scripts/build.py
"""
import csv
import io
import re
import urllib.request
from pathlib import Path

import xlrd

ROOT = Path(__file__).resolve().parent.parent
URL = "https://www2.census.gov/programs-surveys/demo/tables/families/time-series/marital/ms2.xls"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
NOTES = {"r": "revised to the latest census population", "s": "2014 survey redesign",
         "t": "change in population estimates method; part of the change from the previous year is methodological"}


def main():
    raw = urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60).read()
    sheet = xlrd.open_workbook(file_contents=raw).sheet_by_index(0)
    head = next(i for i in range(20) if str(sheet.cell_value(i, 1)).startswith("Men's median age at first marriage"))
    assert str(sheet.cell_value(head, 2)).startswith("Women's median age at first marriage"), sheet.row_values(head)
    rows = {}
    for i in range(head + 1, sheet.nrows):
        label = str(sheet.cell_value(i, 0)).strip()
        m = re.fullmatch(r"(\d{4})(?:\.0)?\s*(Census|[rst]+)?", label)
        if not m:
            continue
        year, mark = int(m.group(1)), m.group(2) or ""
        men, women = sheet.cell_value(i, 1), sheet.cell_value(i, 2)
        if year in rows and "r" not in mark:
            continue  # keep the revised figure where a year appears twice
        source = "Decennial census" if mark == "Census" else "Current Population Survey (March / ASEC)"
        note = "; ".join(NOTES[c] for c in mark if c in NOTES) if mark != "Census" else ""
        rows[year] = [year, f"{float(men):.1f}", f"{float(women):.1f}", source, note]
    years = sorted(rows)
    assert years[0] == 1890 and 1947 in rows and len(years) > 85, (years[:3], len(years))
    # every year from 1947 to the latest must be present (a label the parser missed would leave a gap)
    assert all(y in rows for y in range(1947, years[-1] + 1)), [y for y in range(1947, years[-1] + 1) if y not in rows]
    with open(ROOT / "data" / "median-age-first-marriage.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["year", "men", "women", "source", "note"])
        w.writerows(rows[y] for y in years)
    print(f"{len(years)} years, {years[0]}-{years[-1]}")


if __name__ == "__main__":
    main()

Americans now marry for the first time later than at almost any time on record. In 2026 the median age at first marriage was 30.5 for men, just off the high of 30.8 in 2025, and 28.6 for women, equal to the record; in 1956, the low point, it was 22.5 and 20.1 (men were also 22.5 in 1959). This dataset gives the Census Bureau's estimated median age at first marriage by sex since 1890.

## What stands out

- **Women marry about eight and a half years later than in 1956**, and men eight years later.
- **The 1950s were the exception, not the rule.** In 1890 men first married at a median 26.1 and women at 22.0; the age fell to the 1950s low and has risen in every decade since 1960.
- **The gap between men and women has narrowed**, from about four years in 1890 to about two today.

## Data

- `data/median-age-first-marriage.csv`: one row per year: men's and women's estimated median age at first marriage, the source, and the table's note for the year. Census years 1890 to 1940, then every year from 1947 to 2026.

The figures are estimates from the decennial census to 1940 and from the Current Population Survey (its March supplement, now the Annual Social and Economic Supplement) from 1947, so the early years and the survey years are not strictly comparable. Where the Census Bureau published a year twice (2011 and 2021), the figure revised to the latest census population is kept. From 2019 the estimates include same-sex married couples. Recent years carry notes where part of the change comes from a change in method.

## Source and licence

US Census Bureau, [Historical Marital Status Tables](https://www.census.gov/data/tables/time-series/demo/families/marital.html), Table MS-2: Estimated median age at first marriage, by sex, 1890 to the present (released November 2026). A work of the US federal government, in the public domain in the US (the Census Bureau states no reuse terms on the table page), and so is this package. Please credit the US Census Bureau.

## Upkeep

Updated annually. The Census Bureau adds a year to the table each November; a GitHub Actions job checks monthly, rebuilds the file with `python3 scripts/build.py` (it needs xlrd), runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. The figures quoted above are for 2026.

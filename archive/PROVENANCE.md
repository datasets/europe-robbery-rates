# Provenance

Retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`. ec.europa.eu's robots.txt does not bar the paths used, and the site shows no terms to accept. The raw files are on disk only, not in git, because they hold figures for countries that Eurostat's reuse permission does not cover for commercial use.

| File | URL | Last updated by Eurostat | sha256 |
|---|---|---|---|
| crim_off_cat_robbery.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_off_cat/A.ICCS0401..?format=SDMX-CSV | 25/11/26 23:00:00 | ebe2be4b17a66fb94a724c76089e799bbed87226ac3d41cb430bf1aa324c6e6f |
| crim_gen_robbery.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/crim_gen/A.NR.ICCS0401.?format=SDMX-CSV | 17/09/15 23:00:00 | 8eedae073531fe8f6d8b0c96e54d1808492870ed98877a3c06490a1273426298 |
| demo_pjan_eu27.csv | https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/demo_pjan/A.NR.TOTAL.T.EU27_2020?format=SDMX-CSV | 10/12/26 23:00:00 | c7c3d46fc09b01e36ded42deda41bf968137fe94808bc5960398e2a3b6c7b420 |

## Terms

https://ec.europa.eu/eurostat/help/copyright-notice: "Reuse of statistical data, metadata, publications, and other dissemination tools published on this website for commercial or non-commercial purposes is authorised provided the source is acknowledged." Editorial content is licensed under CC BY 4.0. Modifications "must be stated clearly to the end user of the information. A disclaimer regarding the non-responsibility of Eurostat shall be included."

Exception, not for commercial reuse: data for countries other than members of the EU, members of EFTA and "official EU acceding and candidate countries".

Kept: the 27 members; Iceland, Liechtenstein, Norway and Switzerland; and the candidates Albania, Bosnia and Herzegovina, Georgia, Moldova, Montenegro, North Macedonia, Serbia, Türkiye and Ukraine (https://enlargement.ec.europa.eu/enlargement-policy/candidate-countries-and-potential-candidates_en, read 23 December 2026). Georgia, Moldova and Ukraine are not in these tables.

Left out: England and Wales, Scotland, Northern Ireland and Kosovo (potential candidate). Also FX (metropolitan France) in crim_gen, which repeats FR.

## Definitions

Eurostat metadata, https://ec.europa.eu/eurostat/cache/metadata/en/crim_sims.htm, read 23 December 2026:

- Robbery (ICCS0401): "Theft of property from a person, overcoming resistance by force or threat of force. Where possible, the category “robbery” should include muggings (bag-snatching) and theft with violence, but should exclude pick-pocketing and extortion."
- The comparable series starts in 2008. Earlier data "are based on different definitions and cannot be directly compared".
- The joint yearly collection with the UN Office on Drugs and Crime began in 2014.
- Breaks are meant to carry the flag "b", but no robbery figure in either table has a flag.
- Annex 15.1 Comparability (crim_sims_an_15.1.Comparability.xlsx), sheet "15.1 Robbery": robberies of vehicles and of establishments are excluded by France, Malta and Slovakia; establishments by Luxembourg; vehicles by Albania. Luxembourg, Norway and Poland include theft without violence; Norway says this is robbery with threats.
- Finland: "Large increace in robberies, specifically done by minors (under 18-years)." Also: counting revised to include reports that police decide were not an offence.
- Estonia: "There is no clear reason for the increase in robberies in 2024, but compared to 2022, the level remained the same."
- France: revised; counts metropolitan France and the overseas departments. Germany and Luxembourg include attempts. Slovenia: amended to fit the definition better.

## Checked against national statistics (23 December 2026)

- Estonia, Statistics Estonia JS001: the same number in every year from 2008 to 2021 (909 to 129). The table stops in 2021.
- Latvia, Central Statistical Bureau NOR010: equal or within 25 in every year; 1,441 in 2008, 271 in 2024, 231 in 2025.
- Norway, Statistics Norway 08484, robbery plus aggravated robbery: 1,598 in 2008, 1,667 in 2013, 1,063 in 2014, 766 in 2021, 1,382 in 2023, 1,519 in 2024, all as in Eurostat. 1,295 in 2025.
- Sweden, Brå table 1.1: 8,909 in 2008, 9,035 in 2019, 7,301 in 2021, 6,402 in 2023, 4,760 in 2024, all as in Eurostat. 3,769 in 2025.
- Finland, Statistics Finland 13kq: 1,696 in 2008, 1,808 in 2019 (Eurostat 1,805), 2,592 in 2024. 2,433 in 2025.
- Italy, Istat 73_67_DF_DCCV_DELITTIPS_1: robberies (ROBBER) 45,857 in 2008, 43,754 in 2013, 39,236 in 2014, 28,709 in 2024; bag-snatching (BAGTHEF) 18,678 in 2008, 20,016 in 2013. Eurostat's figures for 2008 and 2013 are the two added together (64,535 and 63,770); from 2014 they are close to robberies alone (39,236 and 29,351).
- Lithuania: not checked. The national statistics site puts a browser check in front of scripts.

## Doubtful figures, kept as published

Montenegro 7 or fewer in 2008 to 2010, then 144 in 2011; Bosnia and Herzegovina 111 in 2015 between 1,025 and 1,015; Romania 6,418 in 2014, twice the years either side. In the 1993 to 2007 table, Serbia has 21,000 to 40,000 a year (4,082 in 2008) and Montenegro about 4,000 in 2002 to 2004.

## Changes made

- Codes replaced by country names; robbery only; rates as Eurostat publishes them, rounded to two decimals.
- Eurostat's rates do not always use its current population table: recalculated with it, Portugal in 2024 is 83.9, not 88.4, and Bulgaria in 2022 is 13.9, not 13.2.
- EU total: sum of today's 27 members, with Luxembourg's 2024 figure missing and its 2023 figure used. The total for 2024, 251,162, equals the one in Eurostat's article https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Crime_statistics.

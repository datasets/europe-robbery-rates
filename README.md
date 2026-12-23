Police in Estonia recorded about 100 robberies in 2024, down from about 900 in 2008. This dataset gives the number of robberies and the rate per 100,000 people in 37 European countries for most years since 2008. Robbery is taking something from a person by force or threat, while burglary is breaking into a building to steal and theft is stealing without force.

## What stands out

- **Lithuania and Estonia are both down by about 90%.** Lithuania went from 107 robberies per 100,000 people in 2008 to 12 in 2024, and Estonia from 68 to 7. Latvia fell from 66 to 14.
- **Sweden's rate has halved since 2019**, from 88 to 45. That is about 4,800 robberies in 2024, down from 9,000.
- **Norway's has almost doubled since 2021**, a pandemic low, from 14 to 27. Finland is up from 33 in 2019 to 46, and [Eurostat's notes](https://ec.europa.eu/eurostat/cache/metadata/en/crim_sims.htm) point to robberies by under-18s. Germany's rate, 52, is above its 2019 level of 43.
- **Spain and Belgium record the most**, 130 and 116 per 100,000. Both rates are lower than in 2008.

## Data

- `data/robberies.csv`: one row per country and year since 2008.
- `data/eu-total.csv`: the 27 EU countries together, added up by DataHub.
- `data/robberies-1993-2007.csv`: an older Eurostat series. Definitions differ, so do not join the two.

## Caveats

- **Compare each country with its own past, not with its neighbours.** Laws, police recording and reporting habits differ. France, for example, leaves out robberies of shops and of vehicles, according to Eurostat.
- **Italy's fall in 2014 is mostly a change in counting.** Until 2013 its figures include bag-snatching. Without it, [Italy's statistics office](https://esploradati.istat.it/databrowser/) shows a fall from 46,000 robberies in 2008 to 29,000 in 2024.
- **Check other falls in 2014 too.** Eurostat began collecting the data jointly with the UN that year, and rates fell by a fifth or more in 11 other countries. Norway's and Estonia's own statistics show the same falls.
- **A few figures look wrong**: Montenegro in 2008 to 2010, Bosnia and Herzegovina in 2015 and Romania in 2014. Eurostat's file marks no breaks.
- **Some rates use older population counts.** With today's, Portugal's for 2024 would be 84, not 88.
- **The UK and Kosovo are left out.** Eurostat does not allow commercial reuse of data for countries outside the EU, EFTA and the official candidates.

## Source and licence

Eurostat, [Police-recorded offences by offence category](https://ec.europa.eu/eurostat/databrowser/view/crim_off_cat/default/table) (crim_off_cat), [the 1993 to 2007 series](https://ec.europa.eu/eurostat/databrowser/view/crim_gen/default/table) (crim_gen) and population (demo_pjan), accessed 23 December 2026. Changed by DataHub: robbery and countries selected, EU total calculated. Eurostat is not responsible for this version.

Eurostat's [copyright notice](https://ec.europa.eu/eurostat/help/copyright-notice) allows reuse of its data if the source is credited, with the exception above. Its editorial content is under CC BY 4.0, the licence named in this package.

Related: [burglary rates](https://datahub.io/core/europe-burglary-rates) and [prison population](https://datahub.io/core/europe-prison-population) in Europe.

## Upkeep

Updated annually. A job checks Eurostat every month, runs `python3 scripts/build.py` and saves the result if it passes a data check. Figures for 2025 are due in April 2027.

One in four people in Greece live in households that spend more than 40% of their disposable income on housing, more than three times the EU rate of 7.6% (2025). The share of people so overburdened in each European country, every year since 2003, by poverty status and age. From Eurostat, updated annually.

## What stands out

- **Greece is the outlier.** 26.4% of people in Greece lived in households spending over 40% of their income on housing in 2025, down from 45.5% in 2015 at the height of its debt crisis. Denmark (14.7%, with a break in series), Norway (13.5%) and Germany (11.2%) follow; Cyprus (2.4%), Albania (2.6%) and Croatia (3.2%) are lowest. Switzerland (15.3% in 2024) has no 2025 figure.
- **Easing across the EU.** The EU rate was 11.6% in 2013 and 7.6% in 2025.
- **The poor bear the burden.** 29% of people below the poverty line were overburdened in 2025, against 3.4% of those above it.

## Data

### data/housing-cost-overburden.csv

One row per country (or the EU) and year, 2003-2025 (720 rows, 37 countries and the EU): the overburden rate for everyone, below and above the at-risk-of-poverty threshold, and for under-18s, 18-64s and over-65s, with Eurostat's flags (b break in series, e estimated, p provisional, u low reliability). Coverage of countries and years varies.

## Caveats

- **Housing costs** include rent or mortgage interest, utilities and regular maintenance, net of housing allowances; mortgage principal repayments are not included.
- **Survey-based.** Figures come from the EU Survey on Income and Living Conditions (EU-SILC); income usually refers to the previous year.
- **Breaks.** Flagged breaks in series make years before and after less comparable.

## Source and licence

Source: Eurostat, "Housing cost overburden rate by age, sex and poverty status" (ilc_lvho07a), https://ec.europa.eu/eurostat/databrowser/view/ilc_lvho07a/default/table, downloaded 19 December 2026.

Licence: Creative Commons Attribution 4.0 (CC BY 4.0), as for Eurostat data. Please credit Eurostat.

## Upkeep

Updated annually: a GitHub Actions workflow (`.github/workflows/update.yml`) checks the table each month, rebuilds the CSV when Eurostat updates it and commits it after the data gate passes.

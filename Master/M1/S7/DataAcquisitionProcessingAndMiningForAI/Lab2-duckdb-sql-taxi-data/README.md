# Lab2: DuckDB and SQL on NYC taxi data

The 200 000 yellow-cab rides of Lab 1 plus the lookup of the city's 265 taxi zones, queried in SQL with DuckDB straight from the files. Two views name the files; a grouped query keeps the busy hours; the gaps of three columns are counted and traced to one payment code; a left join gives every ride its pickup zone, after a check that the join cannot duplicate rides; anti-joins list the zones nobody is picked up in; window functions give a running total, the top zones per borough and each fare against its zone's mean; seeded and stratified samples are drawn and compared; and one count per borough is done in SQL and in pandas until both agree.

## State

Done: all eight exercises, the optional parts included, in the staff's notebook completed as the hand-in, and an explained Quarto book of six chapters. Three columns go missing on the same 31 054 rows (15.53 %), exactly the rides with payment code 0. The join keeps 200 000 rows; 24 zones see no pickup, 13 of them in Staten Island. New Year's Day runs from 438 rides at midnight to 5 217 by 11 p.m. A seeded 1 % sample holds 1 942 rows on every run. pandas loses the 82 rides of the "N/A" borough because `read_csv` reads that text as missing; `keep_default_na=False` makes the two counts agree.

Nothing is left to do.

## Layout

- `solution/` holds the hand-in `lab2.ipynb` (the staff's notebook, every `...` filled and every question answered, executed) and the two files it reads, `data/raw/taxi_2025_01_sample.parquet` and `data/raw/taxi_zone_lookup.csv`.
- `solution-explained/` holds the Quarto book: six chapters following the exercises, plus `recap.json`.

## What the handout provides

The subject as a notebook, `handout/lab2.ipynb`, with `...` left to fill, and the staff's archive `handout/as-downloaded.zip`, which also holds the taxi sample and the zone lookup. Both data files are copied, unchanged, into `solution/data/raw/`.

## Running it

```bash
../../../environment/install-environments.sh m1ai   # once per machine; m1ai stands in for the course's datacq env
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace lab2.ipynb && cd ..   # the hand-in, executed
cd solution-explained && quarto render                                                   # the book, in _book/
```

Everything runs offline in a few seconds. The unseeded sample of Exercise 6 changes size at every run, by design.

## Where the explanation lives

This folder holds code. The concepts it uses are in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/`: the lab note
`Labs/Lab 2 - DuckDB and SQL on the Taxi Data.md`, and the concept notes of
`Relational Data and Advanced SQL/` (DuckDB, clause order, NULL, joins,
window functions, sampling).

## Source material

The subject notebook and the taxi data are the course staff's and are not
redistributed here: see [NOTICE](../../../../../NOTICE). They sit in
`handout/` and `solution/data/raw/`, and `.publishignore` keeps them out of
this copy.

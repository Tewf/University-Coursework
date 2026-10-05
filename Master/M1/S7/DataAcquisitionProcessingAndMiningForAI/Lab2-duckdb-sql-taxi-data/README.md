# Lab2: DuckDB and SQL on NYC taxi data

A 200 000-trip sample of January 2025 Yellow Taxi trips, plus the official
taxi zone lookup table, queried in DuckDB: joined into one table per trip,
audited for gaps, ranked with window functions, then sampled.

## State

Done: all eight exercises, the optional seventh included, in
[Lab2-duckdb-sql-taxi-data.ipynb](solution/Lab2-duckdb-sql-taxi-data.ipynb), run top to
bottom in the `datacq` kernel.

## What the handout provides

`handout/` holds the subject notebook, with the `...` placeholders left to fill.
`data/raw/taxi_2025_01_sample.parquet` is the trips dataset; `data/raw/taxi_zone_lookup.csv`
is the taxi zone lookup table (265 zones). Both are relative paths the notebook
reads; they stay where they were shipped.

## Running it

The course's one conda environment, declared in the staff's `environment.yml`
in the setup bundle:

```bash
conda env create -f ../Setup/handout/environment.yml
conda activate datacq
```

Then copy the subject out of `handout/` and open the copy — the copy is what
gets committed, `handout/` never changes:

```bash
cp handout/lab2.ipynb Lab2-duckdb-sql-taxi-data.ipynb
jupyter lab Lab2-duckdb-sql-taxi-data.ipynb
```

`TRIPS` and `ZONES` in the first code cell point at `../../data/raw/`, the
depth the Moodle bundle used. Opened at the lab root, both need adjusting to
`data/raw/`.

## Where the explanation lives

This folder holds code. The concepts it needs — DuckDB's SQL dialects for semi
and anti joins, HAVING vs WHERE for aggregate filtering, NULL handling in
counts and comparisons, fan-out risks on join keys, window functions for
running totals and per-group rankings, stratified sampling and its tradeoffs
— are notes in the Notes vault, one per concept.

## Source material

The subject notebook and the taxi datasets are the course staff's and are not
redistributed here: see [NOTICE](../../../../../NOTICE). Both stay on disk,
in `handout/` and `data/`, and `.publishignore` keeps them out of this copy.

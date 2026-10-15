# Lab1: pandas on New York taxi data

Two hundred thousand yellow-cab rides from January 2025, in one Parquet file, worked with pandas from the first read to a chart: a timing of NumPy against a Python list, a look at sizes, types and summary statistics, selections by position and by condition, two columns derived from the timestamps, counts and averages per group, a bar chart of the day, and a comparison of mean and median per party size. The raw sample holds refunds, rides without passengers and rides that end before they start, and the lab counts them rather than stepping over them.

## State

Done: all nine exercises, the optional eighth included, in the staff's notebook completed as the hand-in, and an explained Quarto book of six chapters. NumPy sums 200 000 floats about a hundred times faster than a list. The fare's mean is 16.83 $ against a median of 12.21 $; 8 284 rides have a negative fare and 458 cost over 50 $ for no distance. Demand bottoms out at 4 a.m. (1 167 rides) and peaks at 6 p.m. (15 371). The mean fare differs between party sizes, but the medians hardly move, and the rise follows the share of airport rides, not the number of riders.

Nothing is left to do.

## Layout

- `solution/` holds the hand-in `lab1.ipynb` (the staff's notebook, every `...` filled and every question answered, executed) and the dataset it reads, `data/raw/taxi_2025_01_sample.parquet`.
- `solution-explained/` holds the Quarto book: six chapters following the exercises, plus `recap.json`.

## What the handout provides

The subject as a notebook, `handout/lab1.ipynb`, with `...` left to fill, and the staff's archive `handout/as-downloaded.zip`, which also holds the taxi sample. The sample is copied, unchanged, into `solution/data/raw/`.

## Running it

```bash
../../../environment/install-environments.sh m1ai   # once per machine; m1ai stands in for the course's datacq env
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace lab1.ipynb && cd ..   # the hand-in, executed
cd solution-explained && quarto render                                                   # the book, in _book/
```

Everything runs offline in a few seconds.

## Where the explanation lives

This folder holds code. The concepts it uses are in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/`: the lab note
`Labs/Lab 1 - pandas on New York Taxi Data.md`, and the concept notes of
`Introduction and Python for Data/` (NumPy arrays, Parquet, boolean masks,
split-apply-combine).

## Source material

The subject notebook and the taxi sample are the course staff's and are not
redistributed here: see [NOTICE](../../../../../NOTICE). They sit in
`handout/` and `solution/data/raw/`, and `.publishignore` keeps them out of
this copy.

# Lab5: Exploratory analysis of the taxi data

The week 1 taxi sample, read this time for what is wrong with it: why five
columns go blank on the same rows, which values no trip could produce and which
only look odd, and a written findings report that ranks what to fix first.

## State

Done: all eight exercises, the optional questions and the optional eighth
exercise included, in the hand-in `solution/lab5.ipynb`, executed top to bottom
in the `datacq` kernel, and an explained Quarto book of eight chapters. The five
gaps fall on the same 31 054 trips (15.5 %), exactly the Flex Fare trips
(payment code 0), so the missingness is MAR, and the trips `dropna()` would
remove have a median fare of 14.11 $ against 12.10 $ for the rest. 8 412 trips are impossible
and 6 603 ambiguous; the fare/distance correlation is 0.006 raw and 0.891 clean,
and seven absurd distances account for nearly all of the difference. The
notebook writes `solution/findings.md`, the report the next lab reads. Nothing
left.

## Layout

- `solution/` holds the hand-in `lab5.ipynb` (the staff's notebook, every blank
  filled, every question answered, executed), the staff's
  `findings_template.md` and taxi sample `data/raw/taxi_2025_01_sample.parquet`
  copied unchanged so it runs from there alone, and `findings.md`, the report the
  notebook writes.
- `solution-explained/` holds the Quarto book: eight chapters following the
  exercises, plus `recap.json`.

## What the handout provides

`handout/` holds the subject notebook with its placeholders, the findings
template and the bundle as downloaded. The dataset is the same 200 000-trip
Parquet as Lab 1, byte for byte.

| Provided | Where it went |
|---|---|
| `lab5.ipynb` | completed as `solution/lab5.ipynb` |
| `findings_template.md` | copied to `solution/`, read there, filled into `solution/findings.md` |
| `data/raw/taxi_2025_01_sample.parquet` (in the zip) | `solution/data/raw/`, unchanged |

## Running it

```bash
conda activate m1ai                       # stands in for the course's datacq env, kernel name included
cd solution && jupyter nbconvert --to notebook --execute --inplace lab5.ipynb && cd ..   # a few seconds, offline
cd solution-explained && quarto render    # the book, in _book/
```

## Where the explanation lives

The book explains each step in place. The concepts it uses (the three
missingness mechanisms and how a cross-tabulation tells them apart, why
`dropna()` biases what is left, impossible against extreme against ambiguous
values, how a few rows can decide a correlation, naive timestamps, and who a
dataset leaves out) are also notes in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/EDA for Data Quality/`, with
the lab's own note in `Labs/Lab 5 - Exploratory Analysis of the Taxi Data.md`.

## Source material

The subject notebook, the findings template and the taxi sample are the course
staff's and are not redistributed here: see [NOTICE](../../../../../NOTICE).
They stay on disk, in `handout/` and `solution/`, and `.publishignore`
keeps them out of this copy.

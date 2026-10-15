# Lab6: Cleaning and leakage

Two halves. Lab 5's findings on the taxi sample become a logged cleaning
pipeline that never touches the raw frame; then a synthetic churn file on which
a random forest looks almost perfect is taken apart until its real score shows,
by finding and removing the three leaks planted in it.

## State

Done: all eight exercises, the optional questions and the optional eighth
exercise included, in the hand-in `solution/lab6.ipynb`, executed top to bottom
in the `datacq` kernel, and an explained Quarto book of eight chapters. The
pipeline drops 8 412 impossible trips, then flags 5 700 ambiguous ones and
imputes the passenger count of 26 171 Flex Fare trips (fewer than Lab 5's raw
6 603 and 31 054, because the drop runs first). On the churn file the AUC goes
from 0.996 with every column to 0.81 without the exit survey (target leakage),
0.778 without the campaign churn rate (a target encoding computed on the whole
file), and 0.654 once the split keeps each of the 1 200 duplicated customers on
one side (train-test contamination); cross-validated by customer, the honest
model scores 0.66 ± 0.02. The handout's text quotes 0.652 for the single split
by customer; this run gives 0.654. The notebook writes
`solution/cleaning_decisions.md`. Nothing left.

## Layout

- `solution/` holds the hand-in `lab6.ipynb` (the staff's notebook, every blank
  filled, every question answered, executed), links to the churn file and the
  taxi sample so it runs from there alone, and `cleaning_decisions.md`, the
  table the notebook writes.
- `solution-explained/` holds the Quarto book: eight chapters following the
  exercises, plus `recap.json`.

## What the handout provides

`handout/` holds the subject notebook with its blanks and the churn file,
unpacked from the week 6 bundle. The taxi sample in the bundle is Lab 1's file
byte for byte, so `handout/data/raw/` links to that one copy. The lab does not
read Lab 5's `findings.md`: its first exercise restates the three decisions in
a table.

| Provided | Where it went |
|---|---|
| `lab6.ipynb` | completed as `solution/lab6.ipynb` |
| `churn.parquet` | read by `solution/` through a link to `handout/` |
| `data/raw/taxi_2025_01_sample.parquet` (in the bundle) | a link to `../Lab1-pandas-taxi-data/handout/data/raw/`, from `handout/` and `solution/` |

## Running it

```bash
conda activate m1ai                       # stands in for the course's datacq env, kernel name included
cd solution && jupyter nbconvert --to notebook --execute --inplace lab6.ipynb && cd ..   # about ten seconds, offline
cd solution-explained && quarto render    # the book, in _book/
```

## Where the explanation lives

The book explains each step in place, leakage, cross-validation and target
encoding included. The Notes vault's week 6 chapter,
`S7/Data Acquisition, Processing and Mining for AI/Data Cleaning and Leakage/`,
owns the ideas behind it: the decisions log, imputation and the indicator
column, the outlier fences, fit on train and transform both, the three kinds of
leak, target encoding and the cross-validated spread. The cleaning half also
leans on the week 5 notes under `EDA for Data Quality/`, and
`Labs/Lab 6 - Cleaning and Leakage.md` maps each exercise to the notes it needs.

## Source material

The subject notebook, the churn file and the taxi sample are the course
staff's and are not redistributed here: see [NOTICE](../../../../../NOTICE).
They stay on disk, in `handout/`, and `.publishignore` keeps them out of this
copy.

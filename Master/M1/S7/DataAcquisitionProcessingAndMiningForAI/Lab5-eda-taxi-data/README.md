# Lab5: Exploratory analysis of the taxi data

The week 1 taxi sample, read this time for what is wrong with it: why five
columns go blank on the same rows, which values no trip could produce and which
only look odd, and a written findings report that ranks what to fix first.

## State

Done: all eight exercises, the optional questions and the optional eighth
exercise included, in [Lab5-eda-taxi-data.ipynb](solution/Lab5-eda-taxi-data.ipynb),
run top to bottom in the `datacq` kernel. The notebook writes
[findings.md](solution/findings.md) beside itself, the report the next lab reads.

## What the handout provides

`handout/` holds the subject notebook, with the `...` placeholders left to fill,
and the template of the findings report. The dataset is the same 200 000-trip
Parquet as Lab 1, byte for byte; a copy sits in `solution/data/raw/` so the
notebook reads it from its own folder.

| Provided | Where it went |
|---|---|
| `lab5.ipynb` | completed as `solution/Lab5-eda-taxi-data.ipynb` |
| `findings_template.md` | stays in `handout/`; the notebook reads it from there and writes `solution/findings.md` |
| `data/raw/taxi_2025_01_sample.parquet` | `solution/data/raw/`, unchanged |

## Running it

The course's one conda environment, declared in the staff's `environment.yml`
in the setup bundle:

```bash
conda env create -f ../Setup/handout/environment.yml
conda activate datacq
cd solution
jupyter lab Lab5-eda-taxi-data.ipynb
```

The paths in the first cell are relative to `solution/`: the Parquet in
`data/raw/`, the template one level up in `../handout/`.

## Where the explanation lives

This folder holds code. The concepts it needs (the three missingness
mechanisms and how a cross-tabulation tells them apart, why `dropna()` biases
what is left, impossible against extreme against ambiguous values, how a few
rows can decide a correlation, naive timestamps, and who a dataset leaves out)
are notes in the Notes vault, one per concept.

## Source material

The subject notebook, the findings template and the taxi sample are the course
staff's and are not redistributed here: see [NOTICE](../../../../../NOTICE).
They stay on disk, in `handout/` and `solution/data/`, and `.publishignore`
keeps them out of this copy.

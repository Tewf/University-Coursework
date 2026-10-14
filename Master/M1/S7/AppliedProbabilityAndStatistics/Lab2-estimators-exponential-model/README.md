# Lab2: Estimators in the exponential model

A simulation study of the exponential model. The limit theorems are watched on four models of equal mean, two estimators of the exponential rate are compared by bias, variance, risk and limit law, and two confidence intervals for the rate, one exact and one asymptotic, are built and their coverage checked.

## State

Done: the four exercises of the subject, as a package, the staff's notebook completed as the hand-in and an explained Quarto book. The real-data exercise gives an estimate of 0.267 and a 90 % interval of about [0.130, 0.398] (exact, best split). Numbers agree with last year's R edition (risks 0.010 and 0.014 at n = 10, best split 0.28 for n = 10, asymptotic risk ratio 1.25).

## Layout

- `solution/` holds the hand-in `TP2.ipynb` (the staff's notebook, every question answered, executed), and the package `lab2/`: `models.py` (the four laws at a common mean), `limit_theorems.py`, `estimators.py`, `confidence_intervals.py`, `plots.py` (the figures).
- `solution-explained/` holds the Quarto book: one chapter per exercise, plus `recap.json`.

## What the handout provides

The subject and a table of the staff's R to Python commands, in `handout/`. No dataset: every question draws its own samples. The same subject came later as a notebook to complete, `TP2.ipynb`, which also fixes two misprints of the PDF (the lower quantile of the exact interval, the half-width of the asymptotic one); the solution already used the corrected forms.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution-explained && quarto render
cd solution && jupyter nbconvert --to notebook --execute --inplace TP2.ipynb && cd ..   # the hand-in, executed
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 2 - Estimators in the Exponential Model.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory out of this copy.

# Lab1: Descriptive statistics and simulation

A first lab in Python for statistics: the descriptive numbers and plots of one small sample (ten bulb lifetimes), simulation from four usual laws checked against their theory, the law of large numbers as running means, and the central limit theorem as histograms of sample means for three sample sizes and two parent laws.

## State

Done: all four exercises, as the staff's notebook completed as the hand-in, which calls a small package. Left undone: nothing the handout asks for, the optional QQ-plot included.

## Layout

- `solution/` holds the hand-in `TP1.ipynb` (the staff's notebook, every question answered, executed), plus the package `lab1/` (`descriptive.py`, `simulation.py`, `limit_theorems.py`).

## What the handout provides

The subject and the staff's command reference, as PDF and text, in `handout/`. No dataset: the lifetimes are in the subject and everything else is simulated. The same subject came later as a notebook to complete, `TP1.ipynb`.

## Running it

```bash
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace TP1.ipynb && cd ..   # the hand-in, executed
```

## Where the explanation lives

This folder holds code. The concept notes for it are in the Notes vault, under
`S7/Applied Probability and Statistics/`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It stays with the work on the private side, as the [course README](../README.md#source-material) says.

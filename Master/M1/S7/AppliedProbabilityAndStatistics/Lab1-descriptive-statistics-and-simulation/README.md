# Lab1: Descriptive statistics and simulation

A first lab in Python for statistics: the descriptive numbers and plots of one small sample (ten bulb lifetimes), simulation from four usual laws checked against their theory, the law of large numbers as running means, and the central limit theorem as histograms of sample means for three sample sizes and two parent laws.

## State

Done: all four exercises, as a short hand-in notebook that calls a small package, and as an explained book. Both render without error. Left undone: nothing the handout asks for, the optional QQ-plot included.

## Layout

Two folders hold the work:

- `solution/` holds the hand-in: [Lab1-descriptive-statistics-and-simulation.qmd](solution/Lab1-descriptive-statistics-and-simulation.qmd) and its executed render `.ipynb`, plus the package `lab1/` (`descriptive.py`, `simulation.py`, `limit_theorems.py`).
- `solution-explained/` holds the Quarto book that solves the lab again in front of a reader, one chapter per exercise, with the source of each function shown from the package.

## What the handout provides

The subject and the staff's command reference, as PDF and text, in `handout/`. No dataset: the lifetimes are in the subject and everything else is simulated. The same subject came later as a notebook to complete, `TP1.ipynb`.

## Running it

```bash
conda activate m1ai-applied-stats
python3 ../../../explained/render_handin.py solution/Lab1-descriptive-statistics-and-simulation.qmd   # the hand-in, executed
cd solution-explained && quarto render                            # the book, in _book/
```

## Where the explanation lives

This folder holds code. The concept notes for it are in the Notes vault, under
`S7/Applied Probability and Statistics/`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory out of this copy.

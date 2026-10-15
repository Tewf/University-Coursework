# Lab0: First steps in Python

A warm-up for people who know R and now work in Python: one random generator passed around, vectorised code instead of loops, what `type()` reports, a DataFrame as a dict of columns. The practical works through a football season (home goals against a Poisson law) and a tumour dataset (a threshold test and its ROC curve).

## State

Done: every exercise of the handout, as a package `lab0`, the staff's notebook completed as the hand-in and an explained book. The hand-in notebook is rendered with its outputs. The book renders with every chapter executed. The handout numbers its last section's questions 1 to 5 in the text but 3, 4 and 6 in its table of contents; all five are answered. The recap chapter is generated from `recap.json` and rendered with the book.

## Layout

- `solution/` holds the hand-in `TP0.ipynb` (the staff's notebook, every question answered, executed), the package `lab0/` (one module per exercise) and the two datasets, which the code reads.
- `solution-explained/` holds the Quarto book that solves the lab again, one chapter per exercise, with `recap.json` for the recap chapter.

## What the handout provides

A twelve-page PDF with an R-to-Python equivalence table, a note on Jupyter and the working directory, and the exercises; the two datasets come in an archive, unpacked into `solution/`. The same exercises came later as a notebook to complete, `TP0.ipynb`, beside the PDF; it reads the season file as `season_2022.csv`, which is the name the dataset now has in `solution/`.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution && jupyter nbconvert --to notebook --execute --inplace TP0.ipynb && cd ..   # the hand-in, executed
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

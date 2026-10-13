# Lab3: Gaussian vectors and kriging for temperature forecasts

Simulating a Gaussian vector from a square root of its covariance, then a
kriging forecast of August 2003 temperatures across France from a handful of
weather stations.

## State

Done: the five preliminary questions and the five practical ones, in
[solution/Lab3-kriging.Rmd](solution/Lab3-kriging.Rmd), rendered top to bottom without error
and compared with the staff's solution (same range, 160 km, and the same
campus forecast, 37.25 °C).

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: the R Markdown subject completed in place, the five preliminary questions answered in prose at its top, and the three `.Rdata` files beside it, where the code loads them.
- `solution-explained/` holds the step-by-step notebook, [`Lab3-kriging-explained.ipynb`](solution-explained/Lab3-kriging-explained.ipynb): per question, what was asked, what was done and why, the chunk or the derivation shown from the `.Rmd`, its run in the R kernel, and the check the record made beside it (the eigen square root's rounding gap, a regression on the draws for the conditional law, the closed-form C₀, the official log-likelihood run on the same grid).

## What the handout provides

`Lab3-kriging.pdf`, the subject, with a `.txt` extraction alongside it, and
`Lab3-kriging.Rmd`, the notebook to complete in place. The teaching staff's
own `Lab-Solutions.r` sits beside them. `data_temperatures.Rdata`,
`frontieres_france.Rdata` and `grille_france.Rdata` sit beside the solution rather
than in `handout/`, since the code loads them directly by that path.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution
Rscript -e 'rmarkdown::render("Lab3-kriging.Rmd")'
```

The notebook runs the same chunks: open it with the course's R kernel, or execute it with `jupyter nbconvert --to notebook --execute --inplace Lab3-kriging-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 3 - Meteorological Forecast by Kriging.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory, along with the three `.Rdata` files beside the solution,
out of this copy.

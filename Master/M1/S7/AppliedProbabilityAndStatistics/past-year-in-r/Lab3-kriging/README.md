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

- `solution/` holds what the handout asks for: the R Markdown subject completed in place, the five preliminary questions answered in prose at its top, and the three `.Rdata` files beside it, where the code loads them.

## What the handout provides

`Lab3-kriging.pdf`, the subject, with a `.txt` extraction alongside it, and
`Lab3-kriging.Rmd`, the notebook to complete in place. The teaching staff's
own `Lab-Solutions.r` sits beside them. `data_temperatures.Rdata`,
`frontieres_france.Rdata` and `grille_france.Rdata` sit beside the solution rather
than in `handout/`, since the code loads them directly by that path.

## Running it

```bash
conda activate m1ai
cd solution
Rscript -e 'rmarkdown::render("Lab3-kriging.Rmd")'
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 3 - Meteorological Forecast by Kriging.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory, along with the three `.Rdata` files beside the solution,
out of this copy.

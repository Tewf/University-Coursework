# Lab1: Real random variables: CDFs, densities and simulation

Distribution functions, densities and expectations for the exponential and
normal laws, worked by hand and checked by simulation, plus a change-of-variable
construction for a piecewise mixture variable built out of two uniforms.

## State

Done: all 22 questions in
[solution/Lab1-real-random-variables.Rmd](solution/Lab1-real-random-variables.Rmd), the subject
with every chunk completed and a short answer under each question, derivations
included. Every random chunk is seeded and it knits to HTML without error. Three
pieces of the given code were corrected and say why where they changed: the
CDF check plot of Exercise 1, and the legend and y-limit of the Gamma density
plot in Exercise 3.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: the R Markdown subject completed in place.
- `solution-explained/` holds the step-by-step notebook, [`Lab1-real-random-variables-explained.ipynb`](solution-explained/Lab1-real-random-variables-explained.ipynb): per question, what was asked, what was done and why, the chunk or the derivation shown from the `.Rmd`, its run in the R kernel with the knit's draws, and the side checks (numerical integrals, Kolmogorov–Smirnov tests, simulations) the record ran outside the lab file.

## What the handout provides

`Lab1-real-random-variables.Rmd`, the R Markdown subject to complete in
place. No datasets: every question draws its own sample.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution
Rscript -e 'rmarkdown::render("Lab1-real-random-variables.Rmd")'
```

The notebook runs the same chunks: open it with the course's R kernel, or execute it with `jupyter nbconvert --to notebook --execute --inplace Lab1-real-random-variables-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 1 - Real Random Variables.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory out of this copy.

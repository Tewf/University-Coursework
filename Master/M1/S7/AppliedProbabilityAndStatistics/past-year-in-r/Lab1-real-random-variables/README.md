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

- `solution/` holds what the handout asks for: the R Markdown subject completed in place.

## What the handout provides

`Lab1-real-random-variables.Rmd`, the R Markdown subject to complete in
place. No datasets: every question draws its own sample.

## Running it

```bash
conda activate m1ai
cd solution
Rscript -e 'rmarkdown::render("Lab1-real-random-variables.Rmd")'
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 1 - Real Random Variables.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It stays with the work on the private side, as the [course README](../../README.md#source-material) says.

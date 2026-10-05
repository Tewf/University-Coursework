# Lab0: Objects, vectorised code and first random draws

A first R session: object classes, vectorised alternatives to loops, and
simulating from a discrete distribution, worked against a season of football
results and a tumour-measurement dataset.

## State

Done. `solution/Lab0-first-manipulations-with-r.Rmd` completes every
exercise, with a short answer under each one quoting the run, and renders with
0 errors. Two lines of the subject were corrected so it runs: `history()` is
skipped when knitting, and the draws are called `echantillon` throughout
rather than `sample`, which is R's sampling function.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: the R Markdown subject completed in place, the PDF it knits to, and the two datasets beside it, where the code reads them.
- `solution-explained/` holds the step-by-step notebook, [`Lab0-first-manipulations-with-r-explained.ipynb`](solution-explained/Lab0-first-manipulations-with-r-explained.ipynb): per question, what was asked, what was done and why, the chunk of the `.Rmd` shown where it answers it, and its run in the R kernel, the draws being those of the knit.

## What the handout provides

`Lab0-first-manipulations-with-r.Rmd`, the R Markdown subject to complete in
place. `saison_2022.csv` and `BreastCancer.csv` sit beside the solution rather
than in `handout/`, since the code loads them directly by that path.
`BreastCancer.csv` is never actually read: the notebook pulls that dataset
from the `mlbench` package instead, and the file simply ships alongside it.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution
Rscript -e 'rmarkdown::render("Lab0-first-manipulations-with-r.Rmd")'
```

The notebook runs the same chunks: open it with the course's R kernel, or execute it with `jupyter nbconvert --to notebook --execute --inplace Lab0-first-manipulations-with-r-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 0 - First Manipulations with R.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory, along with the two datasets beside the solution, out of
this copy.

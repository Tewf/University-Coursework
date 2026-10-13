# Lab2: Convergence and estimation in the exponential model

Three simulation studies in R: how sample averages settle down and take on a
bell shape as sample size grows, checked across four different underlying
models; two estimators of an exponential rate compared by empirical risk; and
a confidence interval whose tail split is tuned numerically.

## State

Done: all three exercises, fourteen questions, written from scratch in
[solution/Lab2-estimators-exponential-model.Rmd](solution/Lab2-estimators-exponential-model.Rmd)
in base R, every random chunk seeded, rendered to HTML top to bottom with no
error.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: the R Markdown written for this lab, since no starter notebook was provided.
- `solution-explained/` holds the step-by-step notebook, [`Lab2-estimators-exponential-model-explained.ipynb`](solution-explained/Lab2-estimators-exponential-model-explained.ipynb): per question, what was asked, what was done and why, the chunk or the derivation shown from the `.Rmd`, and its run in the R kernel with the knit's figures, the three drafted claims the runs overturned included.

## What the handout provides

`Lab2-estimators-exponential-model.pdf`, the subject, with a `.txt`
extraction alongside it so it can be searched. Unlike the other three labs,
there is no starter notebook here: the work is written from scratch.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution
Rscript -e 'rmarkdown::render("Lab2-estimators-exponential-model.Rmd")'
```

The notebook runs the same chunks: open it with the course's R kernel, or execute it with `jupyter nbconvert --to notebook --execute --inplace Lab2-estimators-exponential-model-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 2 - Estimators in the Exponential Model.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory out of this copy.

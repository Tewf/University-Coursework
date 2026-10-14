# past-year-in-r/

The 2025 edition of the course, in R, kept as a reference after the 2026 switch
to Python. Four labs, each as it was: `handout/` (the `.Rmd` or PDF subject, the
official `Lab-Solutions.r` for Lab 3), `README.md`, `solution/` (the completed
`.Rmd` and its knit), `solution-explained/` (the explained notebook on the `ir`
kernel, with its `recap.json`), and `notebook-helpers.R`, which those notebooks
source. Nothing here is maintained; the current labs are one level up. `Lab3-kriging-python-port/` is the one Python folder here: last year's Lab 3 redone in Python while this year's subject was not out.

| 2025 | 2026 |
|---|---|
| `Lab0-first-manipulations-with-r/` | `Lab0-first-steps-in-python/`, same two datasets |
| `Lab1-real-random-variables/` | `Lab1-descriptive-statistics-and-simulation/`, a different subject |
| `Lab2-estimators-exponential-model/` | the same subject, in Python |
| `Lab3-kriging/` | a different subject; its Python port, made before the 2026 subject was out, is beside it in `Lab3-kriging-python-port/` |

Running one again needs R: the `r_env` conda env with `r-rmarkdown`, `r-knitr`,
`r-mlbench` and `r-irkernel`, then `Rscript -e 'rmarkdown::render("<Lab>.Rmd")'`
from its `solution/`.

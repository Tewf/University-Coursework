# Lab3: Meteorological forecast by kriging (2025 subject, ported to Python)

The 2025 Lab 3, redone in Python while the 2026 subject was not out yet. The
2026 edition handed out a different Lab 3, kriging as a surrogate of building
energy simulations, which is `../../Lab3-kriging-surrogate-model/`; this port is
kept beside the R original, `../Lab3-kriging/`, as reference and is not maintained.

Two parts that share one idea, a Gaussian vector as a linear image of independent
normals. The first simulates Gaussian vectors from three square roots of a
covariance matrix and checks the sample against the target. The second treats
the August 2003 temperatures of 150 French stations as one Gaussian vector,
picks the range of an exponential covariance by likelihood, and forecasts the
campus and a grid over France by conditioning, with the uncertainty map beside it.

## State

Done: both exercises, in Python, with the numbers of last year's R run
reproduced: range 160 km, minus log-likelihood 356.42, campus forecast 37.254 deg C
with standard deviation 2.265, grid forecasts from 19.40 to 40.36 deg C with two
points below and two above the stations' extremes. Sample statistics of Exercise 1
differ from the R run at the second digit, as the generator and seed differ.
Left: the pen-and-paper questions are only summarised (one line each in the hand-in,
the vault notes own the proofs); the likelihood of the subject's free variance
$C_0$ is not fitted, the variance is fixed at 16.2 as in the R lab.

## Layout

- `solution/` holds the hand-in: `Lab3-kriging.qmd` and its executed `Lab3-kriging.ipynb`, the package `lab3/` (`data.py`, `gaussian_vector.py`, `kriging.py`, `maps.py`) and the three R workspaces it reads.
- `solution-explained/` holds the Quarto book that solves the lab again step by step, one chapter per exercise.

## What the handout provides

The subject as a PDF (and its text extraction) written for R, and the three
workspaces `data_temperatures.Rdata`, `frontieres_france.Rdata` and
`grille_france.Rdata`. The R solution is beside this folder, in `../Lab3-kriging/`.

## Running it

```bash
conda activate m1ai-applied-stats
python3 ../../../../explained/render_handin.py solution/Lab3-kriging.qmd   # the hand-in, executed
cd solution-explained && quarto render                            # the book, in _book/
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Applied Probability and Statistics/Labs/Lab 3 - Meteorological Forecast by Kriging.md`.

## Source material

The handout is by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, and `.publishignore`
keeps that directory out of this copy.

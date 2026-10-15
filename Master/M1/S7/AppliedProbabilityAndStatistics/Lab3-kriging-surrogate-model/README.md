# Lab3: A kriging surrogate of a building energy simulator

A thousand annual EnergyPlus runs of one small cabin, each a configuration of eight inputs and three outputs, stand in for an expensive simulator. The lab builds a kriging surrogate of one output from the two inputs most correlated with it: a distance on standardised inputs, an exponential covariance with a nugget fitted by maximum likelihood, predictions checked on held-out runs, a response surface, and a sequential design that picks each new run where the kriging variance is largest.

## State

Done: the nine exercises of the subject for the life-cycle cost, as a package, the staff's notebook completed as the hand-in and an explained Quarto book, with seven tests of the kriging code. From 150 runs the surrogate predicts 850 unseen runs with RMSE 826 and R² 0.904. The likelihood puts the nugget ratio near 0.011, four orders above a regularising one: the six omitted inputs behave like a noise of standard deviation about 670. Picking runs by largest variance beats random picks in 18 of 20 repetitions after 20 runs (median RMSE 926 against 1004).

Three departures from the corrected notebook the staff handed out, each argued in the book: the likelihood is the concentrated one its text describes, not the fixed-variance one its code computes; the active-learning loop keeps its scoring runs out of its candidates, and is repeated 20 times because one repetition can give either verdict; the initial design is a maximin Latin hypercube, where the code's `random-cd` minimises a discrepancy. The handout's expectation that the zero-nugget matrix becomes singular does not hold for the exponential kernel on this design (condition number at most 2 x 10^5); the book shows the Gaussian kernel, where it does.

## Layout

- `solution/` holds the hand-in `TP3.ipynb` (the staff's notebook, every question answered, executed), the dataset `out_py.csv`, the tests in `tests/`, and the package `lab3/`: `simulations.py` (the table and its column groups), `design_space.py` (split, standardisation, grid), `covariance.py`, `likelihood.py`, `kriging.py` (fit and predict), `validation.py`, `sequential_design.py` (maximin hypercube, the growing loop), `plots.py`.
- `solution-explained/` holds the Quarto book: seven chapters following the exercises, plus `recap.json`.

## What the handout provides

The subject as a notebook, `TP3.ipynb`, already corrected by the staff, and the dataset of 1000 simulations, `out_py.csv`, kept in `handout/` and copied into `solution/`, where the notebook reads it. The previous Lab 3, temperatures over France, is kept in `../past-year-in-r/` in R and in its Python port.

## Running it

```bash
conda activate m1ai-applied-stats
cd solution && python -m unittest discover tests && cd ..
cd solution && jupyter nbconvert --to notebook --execute --inplace TP3.ipynb && cd ..   # the hand-in, executed
cd solution-explained && quarto render                                                 # the book, in _book/
```

## Where the explanation lives

This folder holds code. The concepts it uses are in the Notes vault, under
`S7/Applied Probability and Statistics/Conditional Expectation/Gaussian Process and Kriging.md`
and `Parameter Estimation/Maximum Likelihood Estimator.md`; a lab note for this 2026 subject is still to write.

## Source material

The handout and the dataset are by the teaching staff of Applied Probability and Statistics
(M1AM, UGA) and are **not redistributed here**: see
[NOTICE](../../../../../NOTICE). They sit in `handout/` and `solution/out_py.csv`, and `.publishignore`
keeps both out of this copy.

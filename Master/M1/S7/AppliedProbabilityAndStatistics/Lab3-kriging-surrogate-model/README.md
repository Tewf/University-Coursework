# Lab3: A kriging surrogate of a building energy simulator

A thousand annual EnergyPlus runs of one small cabin, each a configuration of eight inputs and three outputs, stand in for an expensive simulator. The lab builds a kriging surrogate of one output, chosen among the three, from the two inputs most correlated with it: a distance on standardised inputs, an exponential covariance with a nugget fitted by maximum likelihood, predictions checked on held-out runs, a response surface, and a sequential design that picks each new run where the kriging variance is largest.

## State

Done: the nine exercises of the subject for each of the three outputs, as a package shared by three hand-ins, one per output, each the staff's notebook completed and able to stand alone, with eight tests. From 150 runs the surrogate predicts 850 unseen runs with R² 0.904 for the life-cycle cost (RMSE 826), 0.908 for the life-cycle assessment, which moves with the cost (correlation 0.9999), and 0.928 for the thermal comfort. The comfort is the instructive branch: no input is correlated with it above 0.25, yet the daytime setpoint alone explains 90 % of its variance, through a hump peaking near 20.5 °C that a correlation cannot see. For the cost the likelihood puts the nugget ratio near 0.011, four orders above a regularising one: the six omitted inputs behave like a noise of standard deviation about 670.

Three departures from the corrected notebook the staff handed out: the likelihood is the concentrated one its text describes, not the fixed-variance one its code computes; the active-learning loop keeps its scoring runs out of its candidates, and is repeated 20 times because one repetition can give either verdict; the initial design is a maximin Latin hypercube, where the code's `random-cd` minimises a discrepancy. The handout's expectation that the zero-nugget matrix becomes singular does not hold for the exponential kernel on this design (condition number at most 2 x 10^5).

## Layout

- `solution/` holds the three hand-ins `TP3-life-cycle-cost.ipynb`, `TP3-life-cycle-assessment.ipynb` and `TP3-thermal-comfort.ipynb` (the staff's notebook, every question answered for that output, executed; the code cells differ only in the output's name), the dataset `out_py.csv`, the tests in `tests/`, and the package `lab3/` they share: `simulations.py` (the table, its column groups, ranking inputs by correlation and by correlation ratio), `design_space.py` (split, standardisation, grid), `covariance.py`, `likelihood.py`, `kriging.py` (fit and predict), `validation.py`, `sequential_design.py` (maximin hypercube, the growing loop), `plots.py`.

## What the handout provides

The subject as a notebook, `TP3.ipynb`, already corrected by the staff, and the dataset of 1000 simulations, `out_py.csv`, kept in `handout/`; `solution/out_py.csv`, where the notebook reads it, is a link to it. The previous Lab 3, temperatures over France, is kept in `../past-year-in-r/` in R and in its Python port.

## Running it

```bash
conda activate m1ai
cd solution && python -m unittest discover tests && cd ..
cd solution && jupyter nbconvert --to notebook --execute --inplace TP3-*.ipynb && cd ..  # the three hand-ins, executed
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

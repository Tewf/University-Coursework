# Toy production planning

Two questions. 1. Model, as an integer program with data loaded from `InstanceA.dat`, which toys to produce, each needing processing time on every workshop and sharing one component capped at a fixed total demand, to maximise profit. 2. Extend that model with a fixed cost, charged for any toy type produced at all, for the dedicated test machine its quality check needs.

(A generalisation of an earlier Caseine exercise, ‘Toy Shop’, not part of this repository.)

## State

Both questions answered in `toysQ1.mod` and `toysQ2.mod`. On instance A: 62 215 € for question 1; 59 108 € for question 2, making only types 2, 3 and 4. The shared-component row is read as an upper bound; an equality gives the same optimum here. `configExe` still names `toysQ1.mod`.

CPLEX is not available on this machine, so neither `.mod` was ever run here: their optima were confirmed by `check_toys.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_toys.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/26-toys.md` — the original Caseine statement, wording untouched
- `toysQ1.mod` — OPL template for question 1, completed here below the untouched data-loading lines
- `toysQ2.mod` — OPL template for question 2, completed here; the placeholder `fake` variable is gone
- `InstanceA.dat` — the toy prices, workshop capacities, per-toy processing times and the shared demand cap
- `configExe` — the Caseine grader config, names which model and `InstanceA.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_toys.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard, Olivier Briant) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

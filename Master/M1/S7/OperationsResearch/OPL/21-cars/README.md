# Car parking minimizing street length

Formulate, as a mathematical program, how to split 15 cars of given lengths between the two sides of a street so the longer side's occupied length is as short as possible, and solve it.

(From L. Liberti.)

## State

Answered in `cars.mod`. The fuller side takes 28.6 m (the other 28.5 m, of 57.1 m in all), confirmed optimal by trying all 32 768 splits.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_cars.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_cars.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/21-cars.md` — the original Caseine statement, wording untouched
- `cars.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `cars.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_cars.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

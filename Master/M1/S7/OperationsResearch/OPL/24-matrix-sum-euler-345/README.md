# Project Euler 345, matrix sum

Model Project Euler's problem 345 (the maximum matrix sum) as a mathematical program, with the matrix loaded from `data1.dat`.

The statement itself is just a link to projecteuler.net/problem=345 and an image (`assets/euler345.jpg`) that was not included in the download.

## State

Answered in `euler.mod` as an assignment problem. Optimum 13 938 on `data1.dat`, matched by a dynamic programme over sets of used columns.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_euler.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_euler.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/24-matrix-sum-euler-345.md` — the original Caseine statement, wording untouched
- `euler.mod` — OPL template, completed here
- `data1.dat` — the matrix for the instance
- `configExe` — the Caseine grader config, names `euler.mod` and `data1.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_euler.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

# Windscreen wiper production, integer

Two questions. 1. Model, as a mixed-integer linear program in `wipers.mod`, which of four machines to run and for how long each day to meet fixed minimum outputs of two wiper types at the lowest cost, including each machine's fixed cost where it has one. 2. Extend that model in `wipers2.mod` with two logical constraints: machines A and C are mutually exclusive, and using machine B at all forces at least an hour of machine C.

## State

Both questions answered in `wipers.mod` and `wipers2.mod`. Optimum 2613.33 € for both (machines C for 4.5 h and D for 5.33 h); the two extra rules of question 2 do not bind with the given costs, and on a test cost vector where B is cheap they raise the optimum from 1663.33 to 1991.11 €. `configExe` still names `wipers.mod`.

CPLEX is not available on this machine, so neither `.mod` was ever run here: their optima were confirmed by `check_wipers.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_wipers.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/19-wipers.md` — the original Caseine statement, wording untouched
- `wipers.mod` — OPL template for question 1, completed here
- `wipers2.mod` — OPL template for question 2, completed here with the two logical constraints
- `configExe` — the Caseine grader config, names which model runs

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_wipers.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

# Lot sizing with .dat files

Confirm the lot-sizing example model runs and evaluates as given, with its data loaded from `data1.dat`.

## State

Done: the provided model needs no change. On `data1.dat` its optimum is 132 500 (all 5000 units made on day 1), matched by a Wagner–Whitin dynamic programme.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_lotsizing.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_lotsizing.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/22-lot-sizing.md` — the original Caseine statement, wording untouched
- `lotsizing.mod` — the tutorial's own worked lot-sizing example, data-driven, ready to run
- `data1.dat` — the periods, demands and cost data for the example instance
- `configExe` — the Caseine grader config, names `lotsizing.mod` and `data1.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_lotsizing.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

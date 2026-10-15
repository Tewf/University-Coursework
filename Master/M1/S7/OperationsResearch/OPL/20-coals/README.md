# Coal blending, integer

Model, as a mixed-integer linear program, exactly which four of eight coal types to blend into one kilogram of coke mix, each used coal at least 5 % of the mix, respecting a silicon cap and two conditional-inclusion rules, at minimum cost.

## State

Answered in `coals.mod`. Optimum 11.05 € per kilogram: 0.8 kg of C8, 0.1 kg of C5, 0.05 kg each of C4 and C6, right on the silicon cap; an enumeration of every allowed four-coal set agrees.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_coals.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_coals.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/20-coals.md` — the original Caseine statement, wording untouched
- `coals.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `coals.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_coals.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

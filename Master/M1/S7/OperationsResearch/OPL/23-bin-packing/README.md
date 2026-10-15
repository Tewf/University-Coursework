# Bin packing formulation

Model, as a mixed-integer linear program, the fewest capacity-20 bins needed to pack 15 objects of given sizes, and solve it for the stated instance.

## State

Answered in `binpack.mod`. Seven bins, proved optimal by HiGHS in 0.13 s (limit 120 s), and matched by a counting argument showing six cannot suffice.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_binpack.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_binpack.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/23-bin-packing.md` — the original Caseine statement, wording untouched
- `binpack.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `binpack.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_binpack.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

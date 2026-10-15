# Incompatible chemical product warehouse assignment

Model, as a mathematical program with the incompatibility data loaded from `InstanceA.dat`, the fewest warehouses needed to store a set of chemical products so that no two incompatible products share one.

## State

Answered in `entrepot.mod` as graph colouring. Instance A needs 4 warehouses, and products 1–4, pairwise incompatible, show no plan can use fewer.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_entrepot.py`, the same model in PuLP solved with HiGHS (`~/miniforge3/envs/operations_research/bin/python solution-explained/check_entrepot.py`), which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/25-toxic-warehouse.md` — the original Caseine statement, wording untouched
- `entrepot.mod` — OPL template, completed here: variables, objective and constraints added below the untouched data-loading lines
- `InstanceA.dat` — the product count and the pairwise incompatibility matrix for one instance
- `configExe` — the Caseine grader config, names `entrepot.mod` and `InstanceA.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

Here, without CPLEX, `solution-explained/check_entrepot.py` solves the same model in PuLP on HiGHS and re-checks the solution; it is not part of the Caseine submission.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Pierre Lemaire) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

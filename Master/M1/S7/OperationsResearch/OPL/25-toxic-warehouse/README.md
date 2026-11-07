# Incompatible chemical product warehouse assignment

Model, as a mathematical program with the incompatibility data loaded from `InstanceA.dat`, the fewest warehouses needed to store a set of chemical products so that no two incompatible products share one.

## State

Answered in `entrepot.mod` as graph colouring. Instance A needs 4 warehouses, and products 1–4, pairwise incompatible, show no plan can use fewer.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_entrepot.py`, the same model in PuLP solved with HiGHS, which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/25-toxic-warehouse.md` — the original Caseine statement, wording untouched
- `entrepot.mod` — OPL template, completed here: variables, objective and constraints added below the untouched data-loading lines
- `InstanceA.dat` — the product count and the pairwise incompatibility matrix for one instance
- `configExe` — the Caseine grader config, names `entrepot.mod` and `InstanceA.dat`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

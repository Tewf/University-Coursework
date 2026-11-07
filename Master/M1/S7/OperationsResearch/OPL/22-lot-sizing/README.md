# Lot sizing with .dat files

Confirm the lot-sizing example model runs and evaluates as given, with its data loaded from `data1.dat`.

## State

Done: the provided model needs no change. On `data1.dat` its optimum is 132 500 (all 5000 units made on day 1), matched by a Wagner–Whitin dynamic programme.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_lotsizing.py`, the same model in PuLP solved with HiGHS, which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/22-lot-sizing.md` — the original Caseine statement, wording untouched
- `lotsizing.mod` — the tutorial's own worked lot-sizing example, data-driven, ready to run
- `data1.dat` — the periods, demands and cost data for the example instance
- `configExe` — the Caseine grader config, names `lotsizing.mod` and `data1.dat`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

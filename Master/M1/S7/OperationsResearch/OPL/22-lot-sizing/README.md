# Lot sizing with .dat files

Confirm the lot-sizing example model runs and evaluates as given, with its data loaded from `data1.dat`.

## State

Done: the provided model needs no change. On `data1.dat` its optimum is 132 500 (all 5000 units made on day 1), matched by a Wagner–Whitin dynamic programme.

The `.mod` was not run on CPLEX: its optimum comes from its PuLP twin, `check_lotsizing.py`, as the [course README](../../README.md#running-an-exercise) explains.

## What is provided

- `handout/22-lot-sizing.md` — the Caseine statement, as given
- `lotsizing.mod` — the tutorial's own worked lot-sizing example, data-driven, ready to run
- `data1.dat` — the periods, demands and cost data for the example instance
- `configExe` — the Caseine grader config, names `lotsizing.mod` and `data1.dat`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

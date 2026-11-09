# Bin packing formulation

Model, as a mixed-integer linear program, the fewest capacity-20 bins needed to pack 15 objects of given sizes, and solve it for the stated instance.

## State

Answered in `binpack.mod`. Seven bins, proved optimal by HiGHS in 0.13 s (limit 120 s), and matched by a counting argument showing six cannot suffice.

The `.mod` was not run on CPLEX: its optimum comes from its PuLP twin, `check_binpack.py`, as the [course README](../../README.md#running-an-exercise) explains.

## What is provided

- `handout/23-bin-packing.md` — the Caseine statement, as given
- `binpack.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `binpack.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

# Bin packing formulation

Model, as a mixed-integer linear program, the fewest capacity-20 bins needed to pack 15 objects of given sizes, and solve it for the stated instance.

## State

Answered in `binpack.mod`. Seven bins, proved optimal by HiGHS in 0.13 s (limit 120 s), and matched by a counting argument showing six cannot suffice.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_binpack.py`, the same model in PuLP solved with HiGHS, which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/23-bin-packing.md` — the original Caseine statement, wording untouched
- `binpack.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `binpack.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

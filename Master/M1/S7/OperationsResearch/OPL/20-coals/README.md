# Coal blending, integer

Model, as a mixed-integer linear program, exactly which four of eight coal types to blend into one kilogram of coke mix, each used coal at least 5 % of the mix, respecting a silicon cap and two conditional-inclusion rules, at minimum cost.

## State

Answered in `coals.mod`. Optimum 11.05 € per kilogram: 0.8 kg of C8, 0.1 kg of C5, 0.05 kg each of C4 and C6, right on the silicon cap; an enumeration of every allowed four-coal set agrees.

CPLEX is not available on this machine, so the `.mod` itself was never run here: its optimum was confirmed by `check_coals.py`, the same model in PuLP solved with HiGHS, which also re-checks the solution without the solver. OPL syntax that PuLP cannot exercise is a remaining risk, to be confirmed by Caseine's grader.

## What is provided

- `handout/20-coals.md` — the original Caseine statement, wording untouched
- `coals.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `coals.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

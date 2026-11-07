# Vegetable production planning

Model, as a linear program, how much of three vegetables a farm should grow from its labour time and two fertilizer budgets, to meet a 120 kg demand floor at the lowest total labour cost.

## State

Done: `legumes.mod` completed with three variables and three constraints. Its PuLP twin `check_legumes.py` finds 436 hours at (82, 6, 32) kg, the optimum of the course's own correction of this exercise. The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only, and the grade is Caseine's.

## What is provided

- `handout/02-vegetables.md` — the original Caseine statement, wording untouched
- `legumes.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `legumes.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

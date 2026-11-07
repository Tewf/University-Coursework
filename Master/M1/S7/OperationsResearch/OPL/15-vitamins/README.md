# Diet problem, vitamin requirements

Model, as a linear program, how much of six foods a family should buy to meet its vitamin A and C requirements at minimum cost.

## State

Done. The cheapest diet costs 179 €: 5 kg of food 5 and 2 kg of food 6; the duals of the two vitamin rows are 3 and 8 € per unit.

`vitamins.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_vitamins.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/15-vitamins.md` — the original Caseine statement, wording untouched
- `vitamins.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `vitamins.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

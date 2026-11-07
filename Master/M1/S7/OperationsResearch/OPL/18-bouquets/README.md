# Flower bouquet selection

Model, as an integer program, which of four one-off flower bunches to buy to reach at least 40 flowers at the lowest total cost.

## State

Done. Bunches B and C give 41 flowers for 38 €; listing all 16 choices confirms no cheaper one reaches 40.

`bouquets.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_bouquets.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/18-bouquets.md` — the original Caseine statement, wording untouched
- `bouquets.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `bouquets.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

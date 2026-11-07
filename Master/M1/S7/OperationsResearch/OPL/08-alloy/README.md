# Steel alloy blending

Model, as a linear program, the cheapest blend of aluminium, iron and zinc that produces at least 60 tonnes of alloy within given carbon- and manganese-percentage ranges.

## State

Done: `steel.mod` completed in kilograms, following the course's video correction, with a total-alloy variable. Its PuLP twin `check_steel.py` finds 1 288 000 euros for 40 000 kg of aluminium, 16 000 of iron and 4 000 of zinc. The `.mod` itself was not run here (no CPLEX).

## What is provided

- `handout/08-alloy.md` — the original Caseine statement, wording untouched
- `steel.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `steel.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

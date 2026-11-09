# Smartphone production allocation across plants (Pomme, question 4)

Model, as a linear program, how to split a fixed 2,000-unit smartphone order between two plants with different capacities and unit costs, each required to build at least 600 units a day, at the lowest total cost, allowing fractional units.

## State

Done: `pommeQ4.mod` completed as production plus transport, the reading the eight-entry cost array implies. Its PuLP twin `check_pommeQ4.py` finds 238 579 euros a day. The `.mod` itself was not run here (no CPLEX), and the reading of the question (transport included) is a risk to check against Caseine's grader.

## What is provided

- `handout/05-apple-q4.md` — the Caseine statement, as given
- `pommeQ4.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `pommeQ4.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

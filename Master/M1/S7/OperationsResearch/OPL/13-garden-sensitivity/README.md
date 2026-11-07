# Garden planning, sensitivity analysis

Model, as a linear program, how many square metres of zucchini and turnips to plant to maximise harvest weight under caps on two home-made fertilizers and an anti-parasite treatment, then read the coefficient and right-hand-side ranges off OPL's sensitivity table.

## State

Done. The harvest peaks at 22 kg with 3 m² of zucchini and 2 m² of turnips; fertilizers A and B have duals 1 and 2 kg per litre, the anti-parasite 0. The duals and ranges come from HiGHS (PuLP's `.pi` and HiGHS's ranging), not from CPLEX's table.

`garden.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_garden.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/13-garden-sensitivity.md` — the original Caseine statement, wording untouched
- `garden.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `garden.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

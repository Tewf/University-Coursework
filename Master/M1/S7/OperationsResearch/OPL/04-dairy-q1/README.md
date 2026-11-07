# Dairy product mix, question 1

Model, as a linear program, how much of three cheeses a dairy co-operative should make from its weekly milk supply and labour hours to maximise revenue, selling off whatever milk goes unused.

## State

Done: `laiterieQ1.mod` completed with one variable per cheese and one per kind of unused milk. Its PuLP twin `check_laiterieQ1.py` finds 20 119.05 euros (422 500 / 21). The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only.

## What is provided

- `handout/04-dairy-q1.md` — the original Caseine statement, wording untouched
- `laiterieQ1.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `laiterieQ1.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

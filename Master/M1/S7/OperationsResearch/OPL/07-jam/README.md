# Jam production planning

Model, as a linear program, how many pots of rhubarb and strawberry jam to make from fixed stocks of rhubarb, strawberries and sugar, to maximise profit.

## State

Done: `confiture.mod` completed with one variable per jam and one named constraint per stock, so the sensitivity report `configExe` asks for can name them. Its PuLP twin `check_confiture.py` finds 36 euros at 2 and 6 pots. The `.mod` itself was not run here (no CPLEX), so CPLEX's sensitivity table is not reproduced; the twin measures the worth of each stock by re-solving.

## What is provided

- `handout/07-jam.md` — the original Caseine statement, wording untouched
- `confiture.mod` — blank OPL template: objective and constraints empty
- `configExe` — the Caseine grader config, names `confiture.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

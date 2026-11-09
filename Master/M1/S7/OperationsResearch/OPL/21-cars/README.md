# Car parking minimizing street length

Formulate, as a mathematical program, how to split 15 cars of given lengths between the two sides of a street so the longer side's occupied length is as short as possible, and solve it.

(From L. Liberti.)

## State

Answered in `cars.mod`. The fuller side takes 28.6 m (the other 28.5 m, of 57.1 m in all), confirmed optimal by trying all 32 768 splits.

The `.mod` was not run on CPLEX: its optimum comes from its PuLP twin, `check_cars.py`, as the [course README](../../README.md#running-an-exercise) explains.

## What is provided

- `handout/21-cars.md` — the Caseine statement, as given
- `cars.mod` — OPL template, completed here
- `configExe` — the Caseine grader config, names `cars.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

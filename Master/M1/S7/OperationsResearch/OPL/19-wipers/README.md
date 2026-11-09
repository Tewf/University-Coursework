# Windscreen wiper production, integer

Two questions. 1. Model, as a mixed-integer linear program in `wipers.mod`, which of four machines to run and for how long each day to meet fixed minimum outputs of two wiper types at the lowest cost, including each machine's fixed cost where it has one. 2. Extend that model in `wipers2.mod` with two logical constraints: machines A and C are mutually exclusive, and using machine B at all forces at least an hour of machine C.

## State

Both questions answered in `wipers.mod` and `wipers2.mod`. Optimum 2613.33 € for both (machines C for 4.5 h and D for 5.33 h). The two extra rules of question 2 do not bind with the given costs, and on a test cost vector where B is cheap they raise the optimum from 1663.33 to 1991.11 €. `configExe` still names `wipers.mod`.

Neither `.mod` was run on CPLEX: their optima come from the PuLP twin, `check_wipers.py`, as the [course README](../../README.md#running-an-exercise) explains.

## What is provided

- `handout/19-wipers.md` — the Caseine statement, as given
- `wipers.mod` — OPL template for question 1, completed here
- `wipers2.mod` — OPL template for question 2, completed here with the two logical constraints
- `configExe` — the Caseine grader config, names which model runs

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

# Wine production with data abstraction

Model, as a linear program with its data loaded from `InstanceA.dat`, how much of each wine a cooperative should blend from its grape stocks to maximise profit, meeting each wine's minimum demand and allowing leftover grape juice to be sold off at a fixed price.

## State

Done: `wines.mod` completed under the given data-loading lines, which are unchanged. Its PuLP twin `check_wines.py` reads the same `InstanceA.dat` and finds 48 000 euros. The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only.

## What is provided

- `handout/06-wines.md` — the original Caseine statement, wording untouched
- `wines.mod` — OPL template with the data-loading section given; variables, objective and constraints are empty
- `InstanceA.dat` — the wine count, grape count, costs, stocks, blend proportions and demands for one instance
- `configExe` — the Caseine grader config, names `wines.mod` and `InstanceA.dat`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

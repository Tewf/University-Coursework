# Wine pricing from dual solution

Model, as a linear program building on the wine model, the lowest price per grape type the EU could offer to buy out the cooperative's stock while leaving its profit unchanged.

## State

Done. The EU's cheapest offer for the whole stock is 50 000 €, the cooperative's own best profit; the prices per grape are not unique (HiGHS returns 4.29, 28.57 and 0 €/l, the production program's duals give 0, 50 and 0). The proportions and profits come from TD1's wine table, the same as `06-wines/InstanceA.dat`.

`wines.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_wines.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/14-wines-q2.md` — the original Caseine statement, wording untouched
- `wines.mod` — blank OPL template for this question: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `wines.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

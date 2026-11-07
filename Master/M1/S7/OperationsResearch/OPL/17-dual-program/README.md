# Write the dual of a program

Write, by hand, the dual of the given three-variable minimisation linear program.

## State

Done. The dual is max 30 y1 + 10 y2 under three rows, one per primal variable, with y1 ≥ 0 and y2 ≤ 0; its optimum is 104 at (4.4, −2.8), equal to the primal's at x = (0, 14, 2), and HiGHS's duals of the primal rows are that same point.

`dual.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_dual.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/17-dual-program.md` — the original Caseine statement, wording untouched
- `dual.mod` — blank OPL template, the array `c` given (the primal's right-hand sides); objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `dual.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

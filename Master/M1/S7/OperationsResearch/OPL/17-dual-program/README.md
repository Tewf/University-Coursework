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

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_dual.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_dual.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

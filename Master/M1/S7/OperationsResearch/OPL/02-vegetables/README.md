# Vegetable production planning

Model, as a linear program, how much of three vegetables a farm should grow from its labour time and two fertilizer budgets, to meet a 120 kg demand floor at the lowest total labour cost.

## State

Done: `legumes.mod` completed with three variables and three constraints. Its PuLP twin `check_legumes.py` finds 436 hours at (82, 6, 32) kg, the optimum of the course's own correction of this exercise. The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only, and the grade is Caseine's.

## What is provided

- `handout/02-vegetables.md` — the original Caseine statement, wording untouched
- `legumes.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `legumes.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

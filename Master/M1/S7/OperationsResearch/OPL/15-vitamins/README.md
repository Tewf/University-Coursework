# Diet problem, vitamin requirements

Model, as a linear program, how much of six foods a family should buy to meet its vitamin A and C requirements at minimum cost.

## State

Done. The cheapest diet costs 179 €: 5 kg of food 5 and 2 kg of food 6; the duals of the two vitamin rows are 3 and 8 € per unit.

`vitamins.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_vitamins.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/15-vitamins.md` — the original Caseine statement, wording untouched
- `vitamins.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `vitamins.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_vitamins.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_vitamins.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

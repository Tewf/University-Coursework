# Flower bouquet selection

Model, as an integer program, which of four one-off flower bunches to buy to reach at least 40 flowers at the lowest total cost.

## State

Done. Bunches B and C give 41 flowers for 38 €; listing all 16 choices confirms no cheaper one reaches 40.

`bouquets.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_bouquets.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/18-bouquets.md` — the original Caseine statement, wording untouched
- `bouquets.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `bouquets.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_bouquets.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_bouquets.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Pierre Lemaire) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

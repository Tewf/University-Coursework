# Cocktail blending

Three questions. 1. Model, as a linear program, the mix of two drinks that maximises a barman's profit under a minimum total volume, a taste ratio between the drinks, a cap on one of them, and a cap on total alcohol; solve it graphically by hand before checking the OPL run. 2. From the sensitivity table OPL reports, read off how far drink b2's profit per centilitre can move without changing which recipe is optimal. 3. From the same table, read off how much the alcohol cap could be relaxed before a different recipe becomes optimal.

## State

Done: all three questions. The recipe is 2 cl of b1 and 6 cl of b2 for 1.40 €; b2's profit can be anything from 1/15 € up, and the alcohol cap can rise from 1.8 to 2.55 units with the same constraints binding. The ranges come from HiGHS's ranging, read through PuLP, and agree with the graphical work; CPLEX's own sensitivity table was not seen.

`cocktail.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_cocktail.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/11-cocktail.md` — the original Caseine statement, wording untouched
- `cocktail.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `cocktail.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_cocktail.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_cocktail.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

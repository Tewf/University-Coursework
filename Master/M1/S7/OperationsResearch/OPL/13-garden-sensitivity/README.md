# Garden planning, sensitivity analysis

Model, as a linear program, how many square metres of zucchini and turnips to plant to maximise harvest weight under caps on two home-made fertilizers and an anti-parasite treatment, then read the coefficient and right-hand-side ranges off OPL's sensitivity table.

## State

Done. The harvest peaks at 22 kg with 3 m² of zucchini and 2 m² of turnips; fertilizers A and B have duals 1 and 2 kg per litre, the anti-parasite 0. The duals and ranges come from HiGHS (PuLP's `.pi` and HiGHS's ranging), not from CPLEX's table.

`garden.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_garden.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/13-garden-sensitivity.md` — the original Caseine statement, wording untouched
- `garden.mod` — blank OPL template: objective and constraints empty; completed here
- `configExe` — the Caseine grader config, names `garden.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_garden.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_garden.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

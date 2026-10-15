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

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_wines.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_wines.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

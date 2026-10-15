# Competitive pricing for synthetic vitamins

Model, as a linear program building on the vitamins diet problem, the selling prices for synthetic vitamin A and C tablets that stay competitive with the foods while maximising the producer's profit.

## State

Done. Tablet prices of 3 € per unit of A and 8 € per unit of C bring 179 €, the cost of the best diet in `15-vitamins`; the duals of the food rows give that diet back.

`vitamins2.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_vitamins2.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/16-vitamins-q2.md` — the original Caseine statement, wording untouched
- `vitamins2.mod` — blank OPL template: objective and constraints empty; completed here
- No `configExe` was provided with this exercise.

## Running it

This is a Caseine VPL exercise; no `configExe` was distributed with it. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_vitamins2.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_vitamins2.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

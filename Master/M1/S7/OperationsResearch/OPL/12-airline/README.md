# Airline scheduling with data abstraction

Two questions. 1. Model, as an integer linear program with its data loaded from `data1.dat`, how many agents to assign to each of five overlapping shifts to cover the demand in every time slot at minimum cost, and notice which coverage constraints are redundant. 2. Force the assignment variables to be integers and see what changes, as a check on how tight the linear relaxation already was.

(Hillier and Lieberman, *Introduction to Operations Research*, is the source of this instance.)

## State

Done: both questions. The cheapest cover costs 30 610 € a day with 48, 31, 39, 43 and 15 agents on shifts 1 to 5; slots 3 and 6 are implied by slots 2 and 7. Integer and continuous variables give the same plan, so the relaxation is already integral here.

`airline.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_airline.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/12-airline.md` — the original Caseine statement, wording untouched
- `airline.mod` — OPL template with the data-loading section given; variables, objective and constraints are empty; completed here
- `data1.dat` — the shift definitions, per-slot demand and per-shift cost for one instance
- `configExe` — the Caseine grader config, names `airline.mod` and `data1.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_airline.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_airline.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

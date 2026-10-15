# Bill-of-materials production planning

Three questions. 1. By hand, work out the optimal weekly plan for the example instance: two products, each assembled from bought sub-components and processed on four time-capped machines, maximising profit. 2. Redo that hand computation after product P's time on machine C rises from 15 to 20 minutes, and find the new optimum. 3. Write the general linear program for the bill-of-materials plan, with the machine-time data for an instance loaded from `data1.dat`.

The statement points at a diagram (`assets/exoPDP.png`) that was not included in the download.

## State

Done: all three questions. By hand, buying parts exactly as needed leaves two unknowns; machines B and C bind at P = 800/7, Q = 160/7 for 6514.29 € a week, and with P at 20 minutes on C the optimum falls to 6133.33 € (P = 800/9, Q = 320/9). `billmaterial.mod` holds the general program, with the bill of materials as a small table in the model.

`billmaterial.mod` itself was not run here: CPLEX is not installed on this machine, so its optimum was confirmed by its PuLP twin, `check_billmaterial.py`, solved with HiGHS. Any OPL syntax that twin cannot exercise is a risk to check on Caseine.

## What is provided

- `handout/10-bill-of-materials.md` — the original Caseine statement, wording untouched
- `billmaterial.mod` — blank OPL template: data-loading section given, objective and constraints empty; completed here
- `data1.dat` — the products, machines, processing times, prices and machine-hour caps for one instance
- `configExe` — the Caseine grader config, names `billmaterial.mod` and `data1.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

To check the model without CPLEX, `solution-explained/check_billmaterial.py` builds the same program in PuLP and solves it with HiGHS: `python solution-explained/check_billmaterial.py` in the `operations_research` conda env (`../../environment.yml`).

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard, Fabien Mangione) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

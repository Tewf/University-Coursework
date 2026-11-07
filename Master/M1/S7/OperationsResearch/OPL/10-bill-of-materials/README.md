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

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

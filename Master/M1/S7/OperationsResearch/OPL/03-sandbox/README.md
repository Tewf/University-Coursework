# Free-form sandbox model

Pose and solve any model of your own, up to 30 model/data files; `configExe` names which model and data file to run, the thread count, the time limit and whether CPLEX should stop adding cuts on its own.

## State

Done: the sandbox holds a model of my choosing, the Pomme transport network with Arras's overtime tiers (TD1, exercise 2, the last question), written with its data apart in `data1.dat`, the file `configExe` already named. The PuLP twin `check_mymodel.py` reads the same `.dat` and finds 237 621 euros a day. `data1.dat` is my own file, not a provided one. The `.mod` itself was not run here (no CPLEX).

## What is provided

- `handout/03-sandbox.md` — the original Caseine statement, wording untouched
- `mymodel.mod` — an empty scaffold: pre-processing, objective and constraints blocks all blank
- `configExe` — the Caseine grader config, names `mymodel.mod` and the run options above

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).

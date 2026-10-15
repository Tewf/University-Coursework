# Free-form sandbox model

Pose and solve any model of your own, up to 30 model/data files; `configExe` names which model and data file to run, the thread count, the time limit and whether CPLEX should stop adding cuts on its own.

## State

Done: the sandbox holds a model of my choosing, the Pomme transport network with Arras's overtime tiers (TD1, exercise 2, the last question), written with its data apart in `data1.dat`, the file `configExe` already named. The PuLP twin `check_mymodel.py` reads the same `.dat` and finds 237 621 euros a day. `data1.dat` is my own file, not a provided one. The `.mod` itself was not run here (no CPLEX).

## What is provided

- `handout/03-sandbox.md` — the original Caseine statement, wording untouched
- `mymodel.mod` — an empty scaffold: pre-processing, objective and constraints blocks all blank
- `configExe` — the Caseine grader config, names `mymodel.mod` and the run options above

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `mymodel.mod` has not been run on this machine. `check_mymodel.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_mymodel.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Nicolas Catusse, Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

# Worked example from the short OPL tutorial

Save, run and evaluate the example model exactly as given, to confirm the Caseine VPL workflow works end to end, without changing anything in it.

## State

Done as far as this machine allows: `example.mod` is unchanged, as the exercise wants, and `check_example.py` solves the same model in PuLP with HiGHS: optimum 114 at x = 23, y = -32, w = -42, every constraint rechecked from the values. The `.mod` itself was not run here (no CPLEX); Save, Run and Evaluate remain to be done on Caseine.

## What is provided

- `handout/01-opl-example.md` — the original Caseine statement, wording untouched
- `example.mod` — the tutorial's own worked example: a complete three-variable model, ready to run
- `configExe` — the Caseine grader config, names `example.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `example.mod` has not been run on this machine. `check_example.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_example.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

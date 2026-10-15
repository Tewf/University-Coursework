# Jam production planning

Model, as a linear program, how many pots of rhubarb and strawberry jam to make from fixed stocks of rhubarb, strawberries and sugar, to maximise profit.

## State

Done: `confiture.mod` completed with one variable per jam and one named constraint per stock, so the sensitivity report `configExe` asks for can name them. Its PuLP twin `check_confiture.py` finds 36 euros at 2 and 6 pots. The `.mod` itself was not run here (no CPLEX), so CPLEX's sensitivity table is not reproduced; the twin measures the worth of each stock by re-solving.

## What is provided

- `handout/07-jam.md` — the original Caseine statement, wording untouched
- `confiture.mod` — blank OPL template: objective and constraints empty
- `configExe` — the Caseine grader config, names `confiture.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `confiture.mod` has not been run on this machine. `check_confiture.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_confiture.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

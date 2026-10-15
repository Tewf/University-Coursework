# Dairy product mix, question 1

Model, as a linear program, how much of three cheeses a dairy co-operative should make from its weekly milk supply and labour hours to maximise revenue, selling off whatever milk goes unused.

## State

Done: `laiterieQ1.mod` completed with one variable per cheese and one per kind of unused milk. Its PuLP twin `check_laiterieQ1.py` finds 20 119.05 euros (422 500 / 21). The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only.

## What is provided

- `handout/04-dairy-q1.md` — the original Caseine statement, wording untouched
- `laiterieQ1.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `laiterieQ1.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `laiterieQ1.mod` has not been run on this machine. `check_laiterieQ1.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_laiterieQ1.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

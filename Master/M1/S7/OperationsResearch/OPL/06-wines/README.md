# Wine production with data abstraction

Model, as a linear program with its data loaded from `InstanceA.dat`, how much of each wine a cooperative should blend from its grape stocks to maximise profit, meeting each wine's minimum demand and allowing leftover grape juice to be sold off at a fixed price.

## State

Done: `wines.mod` completed under the given data-loading lines, which are unchanged. Its PuLP twin `check_wines.py` reads the same `InstanceA.dat` and finds 48 000 euros. The `.mod` itself was not run here (no CPLEX); its result is confirmed through the twin only.

## What is provided

- `handout/06-wines.md` — the original Caseine statement, wording untouched
- `wines.mod` — OPL template with the data-loading section given; variables, objective and constraints are empty
- `InstanceA.dat` — the wine count, grape count, costs, stocks, blend proportions and demands for one instance
- `configExe` — the Caseine grader config, names `wines.mod` and `InstanceA.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `wines.mod` has not been run on this machine. `check_wines.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_wines.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

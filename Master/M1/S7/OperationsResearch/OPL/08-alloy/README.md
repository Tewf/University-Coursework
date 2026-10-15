# Steel alloy blending

Model, as a linear program, the cheapest blend of aluminium, iron and zinc that produces at least 60 tonnes of alloy within given carbon- and manganese-percentage ranges.

## State

Done: `steel.mod` completed in kilograms, following the course's video correction, with a total-alloy variable. Its PuLP twin `check_steel.py` finds 1 288 000 euros for 40 000 kg of aluminium, 16 000 of iron and 4 000 of zinc. The `.mod` itself was not run here (no CPLEX).

## What is provided

- `handout/08-alloy.md` — the original Caseine statement, wording untouched
- `steel.mod` — blank OPL template: the cost array is given, the objective and constraints are empty
- `configExe` — the Caseine grader config, names `steel.mod`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `steel.mod` has not been run on this machine. `check_steel.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_steel.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

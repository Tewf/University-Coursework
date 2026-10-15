# Water network flow management

Model, as a linear program with its data loaded from `instanceA.dat`, how to route water from sources through intermediate stations that lose a fixed percentage in transit, to destinations with fixed demand, minimising the total drawn from the sources subject to every pipe's capacity.

## State

Done: `flot.mod` completed under the given data-loading lines, which are unchanged, with a flow per pair of points and partial conservation at the stations. Its PuLP twin `check_flot.py` reads the same `instanceA.dat` and finds 547.26 litres drawn. The `.mod` itself was not run here (no CPLEX); the set-indexed sums over `deltaPlus` and `deltaMoins` are the OPL most worth watching on Caseine.

## What is provided

- `handout/09-water-network.md` — the original Caseine statement, wording untouched
- `flot.mod` — OPL template with the data-loading section given; variables, objective and constraints are empty
- `instanceA.dat` — the sources, destinations, stations, pipe capacities, supply caps, demands and station loss rates for one instance
- `configExe` — the Caseine grader config, names `flot.mod` and `instanceA.dat`

## Running it

This is a Caseine VPL exercise: the graded run happens on Caseine's own CPLEX grader, and `configExe` names the model it runs. To check a model locally, open it in IBM's free OPL/CPLEX IDE, or run it from the command line with `oplrun`, if installed.

CPLEX is not installed here, so `flot.mod` has not been run on this machine. `check_flot.py`, kept in `solution-explained/` and not handed in, is its twin: the same model in PuLP, solved by HiGHS, written line for line after the `.mod`, then re-checked by recomputing the objective and every constraint from the values. It runs in the course's `operations_research` environment (`../../environment.yml`):

```bash
conda activate operations_research
python solution-explained/check_flot.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

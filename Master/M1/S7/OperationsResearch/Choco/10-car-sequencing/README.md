# Car sequencing, several instance sizes

Solve the car-sequencing instances Caseine provides, sequencing cars on a line so that no option's per-window occupancy ratio is exceeded, comparing a reified-IfThen formulation against an Element formulation across instances from 10 up to 100 cars.

The statement points at the course's CP exercise sheet for the problem description rather than restating it here.

## State

Done: both channelings in [car_seq_solver.py](solution/car_seq_solver.py) (`get_name()` added, the driver calls it). Five instances solved and checked, ford25_5_5 proved infeasible, ford100_19_5 unsolved within 30 s and 60 s. `executable.py` reads Caseine's `lib/car_sequencing/` paths, which `solution/` keeps as Caseine laid them out.

## What is provided

- `handout/10-car-sequencing.md` — the original Caseine statement, wording untouched
- `car_seq_solver.py` — `CarSeqSolver`, the CP model class, with some methods left to fill in
- `car_seq_instance.py` — `CarSeqInstance`, reads a `.car` file and checks a candidate solution
- `executable.py` — runs the solver over the instance files, one instance uncommented by default
- `configExe` — the Caseine grader config, names `executable.py`
- `lib/car_sequencing/*.car` — seven Ford car-sequencing benchmark instances, 10 to 100 cars

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python executable.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

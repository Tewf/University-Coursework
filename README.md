# Project: TSP solver

The Travelling Salesman Problem, solved exactly and then approximately, and the
two measured against each other.

## State

In progress. The reader turns any provided instance into one
lower-triangular distance matrix, with each file's own distance function
([issue #1](https://github.com/Tewf/TSP/issues/1)); no solver exists yet.

## What the handout provides

Kept as downloaded in `provided-files/`, so the project root holds only our
work. None of it is redistributed here — see Source material below.

- `provided-files/instance_generator.py`, for making more instances
- `provided-files/check_tour.py`, which sends an instance and a tour to the
  course's checker API; it answers only from the university network or VPN
- `provided-files/TSP-instances.zip`, unpacked into
  `solution/TSP-instances/coord/` and `solution/TSP-instances/lower_diag/`,
  where the build and the tests reach them by a path that does not climb out
  of the project

`handout/` holds the subject and the TSPLIB 95 format specification it cites
(`tsplib95.pdf`), each beside a `.txt` extraction that makes it greppable.

## Running it

Not yet a solver: `TSPsolver` only reads an instance and prints its city
count, and the build script is not written. Once it is, a single `bash build-TSPsolver.sh` at the project root is
meant to produce `build/TSPsolver` — taking an instance path, an output path,
and an optional method flag — and `build/tests`.

Meanwhile the library and `TSPsolver` build from [`solution/`](solution/):

```bash
cd solution && cmake --preset debug && cmake --build --preset debug
./build/debug/TSPsolver TSP-instances/coord/burma14.tsp   # 14 cities
```

## The record of how it was built

Decisions, dated, with what was measured and what is still open:
[`report/`](report/) — `make` there builds `main.pdf`. The commits carry the
same reasoning one change at a time.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/Project - TSP Solver/Project - TSP Solver.md`.

## Done with a partner

Done with a partner; the folder is also a repository of its own, shared with them.

## Source material

The subject and the provided scripts are by E. Foussard (UGA) and are **not
redistributed here**: see [NOTICE](../../../../../NOTICE). `.publishignore`
keeps `handout/` (the subject and Reinelt's TSPLIB 95 specification),
`provided-files/` and `TSP-instances/` out of this copy. The TSPLIB instances themselves belong
to their original authors and are cited, not claimed.

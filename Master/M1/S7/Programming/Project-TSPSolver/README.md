# Project: TSP solver

The Travelling Salesman Problem, solved exactly and then approximately, and the
two measured against each other. Programming course, M1 Artificial
Intelligence, Université Grenoble Alpes. Mohamed Ali Tewfik Hamlil and Yousra
Amachat.

## State

The six methods run: Held-Karp, the exact one, up to the machine's limit;
furthest-pair insertion, our heuristic and the default of `-m`; and four to
compare against, `greedy-edge`, `nearest-neighbour`, `random` and `trivial`.
The state of each piece: [`solution/README.md`](solution/README.md).

## The instances

The fifteen instances the solver is run on come from TSPLIB 95 (G. Reinelt,
Heidelberg University), which states no terms for redistributing them, so
they are not in this repository. `bash fetch-instances.sh` downloads them from
the library into `solution/TSP-instances/coord/` and
`solution/TSP-instances/lower_diag/`, and checks each against the copy our
results were computed on. The subject, the course's helper scripts and its
challenge instances are the lecturer's and are not redistributed here.

## Running it

```bash
bash fetch-instances.sh                       # the TSPLIB instances, if they are not there
bash build-TSPsolver.sh                       # -> build/TSPsolver and build/tests
./build/TSPsolver solution/TSP-instances/coord/burma14.tsp out/burma14.tour
./build/TSPsolver solution/TSP-instances/coord/burma14.tsp out/burma14.tour -m held-karp
./build/TSPevaluate solution/TSP-instances/coord/*.tsp > out/evaluation.csv      # every method, timed
./build/TSPsolver solution/TSP-instances/coord/burma14.tsp out/tours/           # a folder: writes out/tours/burma14-trivial.tour
./build/tests
```

CMake 3.16 or later and a C++20 compiler are all it needs: Google Test is
vendored under `solution/third_party/`. `-m` picks the method; without it the
default in `solution/include/SolvingMethods.h` runs. An unknown name is refused with the list of known ones. During
development the presets in [`solution/`](solution/) build the same targets
under `solution/build/<preset>/`, with sanitizers and tests on demand.

Generated with Claude Code (Anthropic) from 2026-09-03 to 2026-11-02. DALIA D3, see the report.

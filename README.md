# Project: TSP solver

The Travelling Salesman Problem, solved exactly and then approximately, and the
two measured against each other. Programming course, M1 Artificial
Intelligence, Université Grenoble Alpes. Mohamed Ali Tewfik Hamlil and Yousra
Amachat.

## State

The six methods run: Held-Karp, the exact one, up to the machine's limit;
furthest-pair insertion, our heuristic and the default of `-m`; and four to
compare against, `greedy-edge`, `nearest-neighbour`, `random` and `trivial`.
They are measured in [`evaluation/`](evaluation/README.md). The state of each
piece: [`solution/README.md`](solution/README.md).

## What the handout provides

Kept as downloaded in `provided-files/`, so the project root holds only our
work; these files are the course's, not ours.

- `provided-files/instance_generator.py`, for making more instances
- `provided-files/check_tour.py`, which sends an instance and a tour to the
  course's checker API; it answers only from the university network or VPN
- `provided-files/TSP-instances.zip`, unpacked into
  `solution/TSP-instances/coord/` and `solution/TSP-instances/lower_diag/`,
  where the program reads them by a path inside the project
- `provided-files/CHALL.zip`, the five challenge instances, `CHALL1` to
  `CHALL5`, of 50 to 250 cities
- `provided-files/leaderboard.py`, which submits a tour for a challenge and
  shows the standings; like the checker, it answers only from the university
  network or VPN

`handout/` holds the subject and the TSPLIB 95 format specification it cites
(`tsplib95.pdf`), each beside a `.txt` extraction that makes it greppable.

## Running it

```bash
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

## Beyond the subject

`solution/` is what the subject asks for. [`features/`](features/README.md)
holds the extras, handed in beside it: the visualization page, which draws an
instance and its tours in a browser. `solution/apps/TSPgraph.cpp`, which writes
the graph files the page reads, is the one extra inside `solution/`, since the
solver's build makes it.

## The report

[`report/`](report/) holds the project report the handout asks for; `make`
there builds `main.pdf`. What is handed in at each deadline, and how the
archive is made: [`handin/`](handin/).

## The defence

[`presentation/`](presentation/README.md) will hold the talk of 23 November; it stays empty until Yousra confirms the
final state of the code and the report.

## Decisions

Each choice that had alternatives has a record in
[`decisions/`](decisions/README.md), with the options that lost: the distance
of each file, the visualization page as an extra, the methods the evaluation
compares, and where an algorithm's specification lives.

## Working on it

Two of us, one repository, one branch: how each of us reaches it, and the rules, are in
[`CONTRIBUTING.md`](CONTRIBUTING.md).

Generated with Claude Code (Anthropic) from 2026-09-03 to 2026-11-02. DALIA D3, see the report.

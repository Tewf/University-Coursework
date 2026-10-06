# The solver

The C++ project: a static library in `src/` with its headers in `include/`,
one program per file in `apps/`, Google Test in `tests/`. C++20, compiled
under `-Wall -Wextra -Wpedantic -Werror`. Started from the course's
`C++/template/`; [cmake/](cmake/) holds the build, one file per concern.

## State

The reader compiles and handles every instance in the archive: explicit
weights and the EUC_2D, GEO and ATT distances, all as integers per TSPLIB 95
([issue #1](https://github.com/Tewf/TSP/issues/1)). `TSPsolver` takes the
command line of the subject, runs the method `-m` names and writes the tour
file. Of the methods, only `trivial` is implemented; `held-karp` is declared
with its contract and planned in pseudocode in its header, and throws until
planned in its header. 29 tests cover the data structures, the reader, the
writer and the method table.

## Layout

| Path | Role |
|---|---|
| `CMakeLists.txt` | names the project, declares the options, picks the pieces |
| `CMakePresets.json` | includes `cmake/base-presets.json`: `debug`, `asan`, `release` |
| `cmake/` | the targets, the compiler flags and each optional dependency |
| `include/` | public headers; every function's comment says what it returns and, as pseudocode, how; `src/` mirrors its folders |
| `include/DataStructures/` | `Graph`, any undirected weighted graph, in Boost's vocabulary; `Tour`, every method's result; `Subset`, TP5's class, for the sets of cities the subset methods walk |
| `include/DataStructures/Graph/` | `CompleteGraph`, the subclass that is complete by construction and refuses to become otherwise; the storages: `AdjacencyListGraph` (any graph, n + m), `CompleteMatrixGraph` (explicit weights, n²), `CoordinatesGraph` (cities, distances on demand, n), `SubgraphView` (a subset of another graph, k) |
| `include/InstanceReaderWriter/` | `.tsp` in, `.tour` out |
| `include/SolvingMethods.h` | the method table behind `-m`, and the signature every method shares |
| `include/SolvingMethods/` | one header per method, `Exact/` or `Heuristics/` by what it guarantees |
| `src/` | the library, one `.cpp` per header; a method not yet written throws until its header's pseudocode becomes code |
| `apps/` | one `.cpp` per program: `apps/TSPsolver.cpp` builds `TSPsolver` |
| `tests/` | Google Test, one file per unit under test |
| `TSP-instances/` | the provided instances, `coord/` and `lower_diag/` |
| `build/<preset>/` | generated, never committed |

A file added to `src/`, `apps/` or `tests/` needs no CMake edit: the next
build finds it. A header sits beside the folder it introduces
(`SolvingMethods.h` next to `SolvingMethods/`), the way Boost lays out
`graph.hpp` and `graph/`.

A method is added in three places: its header under `SolvingMethods/`, its
`.cpp` under `src/SolvingMethods/`, and one row of the table in
`src/SolvingMethods.cpp`. `Graph` and `CompleteGraph` follow TP4, with the
Boost Graph Library's method set, and `Subset` is TP5's class copied in; the
C++ practicals are the toolbox. The reader returns the cheapest storage for
the file, and a solver that will read every weight many times copies it into
a `CompleteMatrixGraph` first. Every graph has `copy()` and a constructor
from any other graph.

## Build, run, test

| Want | Run |
|---|---|
| Debug build with tests | `cmake --preset debug`, then `cmake --build --preset debug` |
| Run | `./build/debug/<program>`, one per file in `apps/` |
| Tests | `ctest --preset debug`, or `./build/debug/tests` for Google Test's report |
| Release (`-O3`) | the same with `release`; output in `build/release/` |
| Memory errors | `cmake --preset asan`, then build and test as above |

Timing measurements are taken from the `release` build; the `debug` one is
unoptimised and its numbers mean nothing.

## What the code must look like

Every public declaration carries a comment that says what it takes, what it
returns and what it guarantees, then the steps as pseudocode, so the header
alone reads as the design. No instance-specific constant inside `src/`. A
test for anything meant to be reused.

Why a design is the way it is does not belong here: that is what
[`../report/`](../report/) is for, and the commits that go with it.

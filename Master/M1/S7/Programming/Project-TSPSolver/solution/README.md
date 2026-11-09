# The solver, in `solution/`

The C++ project: a static library in `src/` with its headers in `include/`,
one program per file in `apps/`, Google Test in `tests/`. C++20, compiled
under `-Wall -Wextra -Wpedantic -Werror`. [cmake/](cmake/) holds the build, one file per concern; the choices behind the layout are below.

## State

The reader compiles and handles every instance in the archive: explicit
weights and the EUC_2D, GEO and ATT distances, all as integers per TSPLIB 95.
The choice was made with the teacher ([decision 0001](../decisions/0001-each-file-declares-its-distance.md)). `TSPsolver` takes the
command line of the subject, runs the method `-m` names and writes the tour
file. The six methods of the table are written: `held-karp`, exact up to
`heldKarpMaxCities()`; `furthest-pair-insertion`, our heuristic and the
default; `greedy-edge`, `nearest-neighbour`, `random` and `trivial`. Tests
cover the data structures, the reader, the writer, the method table, each
method on the examples of its header, Held-Karp on two published optima, and
every method against brute force on random small instances.

## Layout

| Path | Role |
|---|---|
| `CMakeLists.txt` | names the project, declares the options, picks the pieces |
| `CMakePresets.json` | includes `cmake/base-presets.json`: `debug`, `asan`, `release` |
| [`cmake/`](cmake/) | the targets, the compiler flags and each optional dependency |
| [`include/`](include/) | the public headers: the design, contract and pseudocode |
| [`src/`](src/) | the library, one `.cpp` per header |
| [`apps/`](apps/) | one `.cpp` per program: `TSPsolver` |
| [`tests/`](tests/) | Google Test, one file per unit under test |
| [`third_party/`](third_party/googletest/) | Google Test, vendored so the build needs no network and no package |
| `TSP-instances/` | the provided instances, `coord/` and `lower_diag/` |
| `build/<preset>/` | generated, never committed |

Each folder's README lists what it holds, one line per file. The hand-in archive leaves out the presets, `TSP-instances/` and the build folders; how to put the instances back is in the archive's root `README.md` (`handin/archive-README.md` in the repository). A file added to
`src/`, `apps/` or `tests/` needs no CMake edit: the next build finds it.

## Layout choices

| Choice | Why |
|---|---|
| one program per file in `apps/`, no `main` in the library | tests and other programs link the library unchanged |
| `CMakeLists.txt` plus `cmake/`, one file per concern | a flag, a dependency or a target is edited in one place |
| the warning flags on an INTERFACE target linked to our code only | a compiler upgrade cannot break the build inside code that is not ours, such as a fetched Google Test |
| presets `debug`, `asan`, `release` | the same build on both machines, sanitizers by name |
| sources found by folder, re-read at each build | `include/` and `src/` mirror the design's tree, and a file added is built at the next build |

`Graph` and its storages follow the Boost Graph Library's concepts in this
project's names. The reader returns the cheapest storage for the file, and a
solver that will read every weight many times copies it into a
`CompleteMatrixGraph` first.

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
alone reads as the design; how a header is written, and when its `.cpp` may
follow, is in [`include/`](include/). No instance-specific constant inside
`src/`. A test for anything meant to be reused.

Why a design is the way it is does not belong here: that is what
[the report](../report/main.pdf) is for.

Generated with Claude Code (Anthropic) from 2026-09-21 to 2026-11-02. DALIA D3, see the report.

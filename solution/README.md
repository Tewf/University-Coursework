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
it is written.
Tests cover the data structures, the reader, the
writer and the method table.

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
| [`TSP-instances/`](TSP-instances/) | the provided instances, `coord/` and `lower_diag/` |
| `build/<preset>/` | generated, never committed |

Each folder's README lists what it holds, one line per file. A file added to
`src/`, `apps/` or `tests/` needs no CMake edit: the next build finds it.

`Graph` and `CompleteGraph` follow TP4, with the Boost Graph Library's method
set, and `Subset` is TP5's class copied in; the C++ practicals are the
toolbox. The reader returns the cheapest storage for the file, and a solver
that will read every weight many times copies it into a `CompleteMatrixGraph`
first.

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

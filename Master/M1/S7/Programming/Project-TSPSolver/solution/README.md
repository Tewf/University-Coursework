# The solver

The C++ project: a static library in `src/` with its headers in `include/`,
one program per file in `apps/`, Google Test in `tests/`. C++20, compiled
under `-Wall -Wextra -Wpedantic -Werror`. Started from the course's
`C++/template/`; [cmake/](cmake/) holds the build, one file per concern.

## State

The reader compiles and handles every instance in the archive: explicit
weights and the EUC_2D, GEO and ATT distances, all as integers per TSPLIB 95
([issue #1](https://github.com/Tewf/TSP/issues/1)). `apps/TSPsolver.cpp`
builds `TSPsolver`, which reads one instance and prints its city count; no
solving method exists yet. Nothing in `tests/` exists, so there is no `tests`
program.

## Layout

| Path | Role |
|---|---|
| `CMakeLists.txt` | names the project, declares the options, picks the pieces |
| `CMakePresets.json` | includes `cmake/base-presets.json`: `debug`, `asan`, `release` |
| `cmake/` | the targets, the compiler flags and each optional dependency |
| `include/` | public headers, a contract comment on every declaration |
| `src/` | the library: reading an instance into a `DistanceMatrix` struct |
| `apps/` | one `.cpp` per program — `apps/TSPsolver.cpp` will build `TSPsolver` |
| `tests/` | Google Test, one file per unit under test |
| `TSP-instances/` | the provided instances, `coord/` and `lower_diag/` |
| `build/<preset>/` | generated, never committed |

A file added to `src/`, `apps/` or `tests/` needs no CMake edit: the next
build finds it.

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

A contract comment on every public declaration — what it takes, what it
returns, what it guarantees, never how it works. No instance-specific
constant inside `src/`. A test for anything meant to be reused.

Why a design is the way it is does not belong here: that is what
[`../report/`](../report/) is for, and the commits that go with it.

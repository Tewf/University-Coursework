# C++ TP4: Objects and graphs

Abstract base classes, inheritance, weighted and complete graphs, multiple inheritance, path finding.

## State

All sixteen questions are done and run. The library is seven headers: the
abstract `Graph`, `WeightedGraph` and `CompleteGraph`, the two matrix
storages, `CoordinatesGraph` (both parents, through virtual inheritance), and
`Point` with its two distances. Every class uses `std::invalid_argument` for a
vertex that does not exist. The debug build is warning-free under `-Wall
-Wextra -Wpedantic -Werror`, and the 22 tests pass in the debug and ASan
builds. The tests and the four programs run under valgrind with no error and
no leak. The questions that ask "what happens" (10, the diamond without
`virtual`) were answered by compiling that state and quoting the compiler,
on the step pages.

| Program in `apps/` | Question |
|---|---|
| `social-network` | 3: who follows whom, and each user's followers |
| `tram-network` | 8: travel times on a made-up line of Grenoble stop names |
| `geographic-map` | 12 and 13: distances and a route, Euclidean then Manhattan |
| `find-paths` | 16: `find_path` and `path_weight` on all three graphs |

The example data in `apps/` are invented for the demonstrations, as each
program's comment says.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # 22 tests
./build/debug/find-paths                               # one program per file in apps/
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP4 - OOP and Graphs.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

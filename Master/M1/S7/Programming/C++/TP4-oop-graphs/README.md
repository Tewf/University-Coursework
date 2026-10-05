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
no leak. The questions that ask "what happens" (5, the abstract class; 10 and
11, the diamond without and with `virtual`) are answered by compiling that
state and quoting the compiler, in the notebook.

| Program in `apps/` | Question |
|---|---|
| `social-network` | 3: who follows whom, and each user's followers |
| `tram-network` | 8: travel times on a made-up line of Grenoble stop names |
| `geographic-map` | 12 and 13: distances and a route, Euclidean then Manhattan |
| `find-paths` | 16: `find_path` and `path_weight` on all three graphs |

The example data in `apps/` are invented for the demonstrations, as each
program's comment says.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the library in `include/` and `src/`, the four programs in `apps/`, and Google Test in `tests/`. Nothing was provided but the subject ([`solution/from-provided-files.md`](solution/from-provided-files.md)).
- `solution-explained/` holds the step-by-step notebook, [`TP4-oop-graphs-explained.ipynb`](solution-explained/TP4-oop-graphs-explained.ipynb): per question, what was asked, what was done and why, the code of `solution/` shown where it answers it, and its run. Its C++ cells use the classes directly; the states the solution has left behind (the diamond before `virtual`) are rebuilt in `build/` so the compiler can answer.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/include/graph.hpp`, `weighted_graph.hpp`, `complete_graph.hpp` | the three abstract classes (Q4 to Q6, Q9, Q14, Q15) |
| `solution/include/adjacence_matrix_graph.hpp`, `adjacence_matrix_weighted_graph.hpp` | the two matrix storages (Q2, Q7) |
| `solution/include/coordinates_graph.hpp`, `point.hpp` | the map and its two distances (Q10 to Q13) |
| `solution/apps/` | the four programs of the table above |
| `solution/tests/` | 22 cases over the five graph classes and the path search |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # 22 tests
./build/debug/find-paths                               # one program per file in apps/
```

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP4-oop-graphs-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP4 - OOP and Graphs.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

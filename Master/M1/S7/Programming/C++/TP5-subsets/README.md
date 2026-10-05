# C++ TP5: Subsets and iterators

A Subset class and its iterators, written to the STL's iterator contract.

## State

All fourteen questions are answered, the two optional STL ones included. The
class and its two constructors (Q1, Q2) and the contracts of the one-element
`contains`, `add` and `minus` are Mohamed's, kept as written; the rest was added
in the same style. 24 Google Test cases pass under the `debug`, `release` and
`asan` presets, built with `-Wall -Wextra -Wpedantic -Werror`. Not done: the
optional extra of making the element iterator a forward iterator.

TP8's last questions reuse this library: `include/subset.hpp` and
`src/subset.cpp` are copied there unchanged.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the one unit `subset.hpp` / `subset.cpp` in `include/` and `src/`, the demo in `apps/`, and Google Test in `tests/`. Nothing was provided but the subject ([`solution/from-provided-files.md`](solution/from-provided-files.md)).
- `solution-explained/` holds the step-by-step notebook, [`TP5-subsets-explained.ipynb`](solution-explained/TP5-subsets-explained.ipynb): per question, what was asked, what was done and why, the code of `solution/` shown where it answers it, and its run. Its C++ cells use the classes directly; the two traps (the shift by 64, Gosper's hack at the 64-bit edge) are reproduced in the cells.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/include/subset.hpp`, `solution/src/subset.cpp` | `Subset` (Q1 to Q5), `ElementsIterator` (Q6 to Q10), `SubsetIterator` (Q11 to Q14) |
| `solution/apps/main.cpp` | a tour: {0,3}, then every 3-subset of {0..4}, then C(20,10) through `std::for_each` |
| `solution/tests/` | 24 cases, one file per class |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # the 24 tests
./build/debug/main                                     # a tour: {0,3}, then every 3-subset of {0..4}
```

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP5-subsets-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP5 - Subsets and Iterators.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

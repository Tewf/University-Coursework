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

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # the 24 tests
./build/debug/main                                     # a tour: {0,3}, then every 3-subset of {0..4}
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP5 - Subsets and Iterators.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

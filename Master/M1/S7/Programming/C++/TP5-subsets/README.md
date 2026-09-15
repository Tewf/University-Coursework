# C++ TP5: Subsets and iterators

A Subset class and its iterators, written to the STL's iterator contract.

## State

Not started; `solution/` is the blank template. TP8's last questions reuse this library, so it is written as one: `include/` and `src/` there are what gets copied.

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
ctest --preset debug                                   # once tests/ has a file
./build/debug/main                                     # one program per file in apps/
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP5 - Subsets and Iterators.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

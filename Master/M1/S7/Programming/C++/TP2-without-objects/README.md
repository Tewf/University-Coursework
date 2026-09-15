# C++ TP2: C++ without objects

A 2D vector written as free functions: parameters, references, const, operator overloading, file streams and exceptions.

## State

Not started. The build stops on the stubs in `src/vector2D.cpp`, whose unused parameters are errors under `-Werror` until they are written; Q1 allows relaxing that meanwhile, which here is `-Wno-error=unused-parameter` added in `cmake/compiler-options.cmake` and removed at the end.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## What the handout provides

- the course skeleton with `include/vector2D.hpp`, `src/vector2D.cpp` (stubs that throw), `src/main.cpp`, `tests/tests_vector2D.cpp`

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # once tests/ has a file
./build/debug/main                                     # one program per file in apps/
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP2 - C++ Without Objects.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy, with `provided-files/` and the files `solution/` uses unchanged.
What it provides is listed above; the files the exercise completes are here as
derived work, credited in NOTICE.

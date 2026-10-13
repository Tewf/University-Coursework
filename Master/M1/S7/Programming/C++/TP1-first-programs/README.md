# C++ TP1: First programs, CMake and tests

Compiling and running with CMake, the course's warning flags, Boost, and Google Test.

## State

All nine questions are answered. A clean debug build is warning-free under `-Wall -Wextra -Wpedantic -Werror`, and the 10 tests pass. The `gcd` Mohamed had written was kept and corrected for negative numbers. The calculator of Q8 and Q9 is built by the preset like every other program, now that `libboost-program-options-dev` (Boost 1.83) is installed; before that, CMake left it out and it had been compiled by hand to check the code.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the library in `include/` and `src/`, one program per file in `apps/`, and Google Test in `tests/`. [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed.
- `solution-explained/` holds the explained Quarto book, [`solution-explained/`](solution-explained/), a lesson per question: what is asked taken apart, the plan, each step with the keywords it needs, the code of `solution/` shown and run.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/include/`, `solution/src/` | `gcd` and `lcm` (Q5, Q6), the circle formulas (Q2 to Q4) |
| `solution/apps/` | `hello-world` (Q1), `compute-circle` (Q2 to Q4), `main` (Q5), `compute-lcm` (Q6), `calculator` (Q8, Q9) |
| `solution/tests/` | the Google Test cases (Q7) |

## What the handout provides

- `hello-world/`: a program and its three-line CMake file
- `compute-circle/`: a skeleton to complete
- `calculator/`: the library project (`include/`, `src/`, `tests/`) on the course skeleton
- `other-files/calculator.cpp`: the Boost command-line program of Q8

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug
./build/debug/hello-world
./build/debug/compute-circle 1.5
echo "12 18" | ./build/debug/main                       # gcd
echo "4 6" | ./build/debug/compute-lcm
./build/debug/calculator lcm 4 6
```

The book runs the same commands and builds into `solution/build/`: render it with `quarto render` from `solution-explained/`; its cells run on the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), and its output `_book/` is committed and served by the site.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP1 - First Programs, CMake and Tests.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy, with `provided-files/` and the files `solution/` uses unchanged.
What it provides is listed above; the files the exercise completes are here as
derived work, credited in NOTICE.

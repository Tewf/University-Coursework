# C++ TP1: First programs, CMake and tests

Compiling and running with CMake, the course's warning flags, Boost, and Google Test.

## State

All nine questions are answered. A clean debug build is warning-free under `-Wall -Wextra -Wpedantic -Werror`, and the 10 tests pass. The `gcd` Mohamed had written was kept and corrected for negative numbers. One gap is on the machine, not in the code: `libboost-program-options-dev` is not installed, so CMake leaves `calculator` out of the build. It was compiled by hand against the installed Boost 1.83 runtime under the same flags and runs; once the package is installed, the preset builds it with no edit.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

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
./build/debug/calculator lcm 4 6                        # needs libboost-program-options-dev
```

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

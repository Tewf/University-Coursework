# C++ TP1: First programs, CMake and tests

Compiling and running with CMake, the course's warning flags, Boost, and Google Test.

## State

Not started. The build stops on `compute-circle.cpp`, whose unused `argc` and `argv` are errors under `-Werror` until Q2 is written, and `calculator` needs `libboost-program-options-dev` on the machine; until it is installed, CMake warns and leaves that one program out of the build.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp`) |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## What the handout provides

- `hello-world/`: a program and its three-line CMake file
- `compute-circle/`: a skeleton to complete
- `calculator/`: the library project (`include/`, `src/`, `tests/`) on the course skeleton
- `other-files/calculator.cpp`: the Boost command-line program of Q8

## How the provided files were laid out in `solution/`

The general recipe is the template's [From a handout's provided files](../template/cpp/README.md#from-a-handouts-provided-files); here, file by file:

| From `provided-files/` | To `solution/` | Why |
|---|---|---|
| `hello-world/hello-world.cpp` | `apps/hello-world.cpp` | used unchanged, withheld from the public copy |
| `compute-circle/compute-circle.cpp` | `apps/compute-circle.cpp` | completed in Q2 to Q4 |
| `calculator/include/utils.hpp`, `calculator/src/utils.cpp` | `include/`, `src/` | the library; `gcd` (Q5) is already written, `lcm` is Q6 and Q9 |
| `calculator/src/main.cpp` | `apps/main.cpp` | the program of Q5 |
| `other-files/calculator.cpp` | `apps/calculator.cpp` | Q8; Boost is linked to this one target in `cmake/targets.cmake` |
| `calculator/tests/tests.cpp` | `tests/tests.cpp` | extended in Q7 |
| the three `CMakeLists.txt`, the `.vscode/` folders | nowhere | the template's files cover them: C++20 (Q4) is on, and Q6's `compute-lcm` is one file dropped in `apps/` |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # once tests/ has a file
./build/debug/main                                     # one program per file in apps/
./build/debug/hello-world
./build/debug/calculator gcd 12 18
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

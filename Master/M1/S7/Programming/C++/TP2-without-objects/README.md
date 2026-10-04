# C++ TP2: C++ without objects

A 2D vector written as free functions: parameters, references, const, operator overloading, file streams and exceptions.

## State

All fourteen questions are answered; the build is warning-free under `-Wall -Wextra -Wpedantic -Werror`, with no flag relaxed at any point, and the 26 tests pass. Mohamed's first four functions were kept; one was corrected (`print_vector` lacked `const`, so it did not link from other files). Q9 is `solution/Doxyfile`: running `doxygen` in `solution/` writes the pages to `solution/docs/` (git-ignored), where every function of `vector2D.hpp` appears with its description; Graphviz is not installed, so the include graphs are switched off. The file functions of the second part sit beside the vectors as `src/file_tools.cpp` and the program `file-tools`.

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
ctest --preset debug
./build/debug/main                                     # the vector operations
./build/debug/file-tools <file> <word> [text-to-append]
doxygen                                                # the documentation, in docs/html/index.html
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

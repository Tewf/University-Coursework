# C++ TP2: C++ without objects

A 2D vector written as free functions: parameters, references, const, operator overloading, file streams and exceptions.

## State

All fourteen questions are answered; the build is warning-free under `-Wall -Wextra -Wpedantic -Werror`, with no flag relaxed at any point, and the 26 tests pass. Mohamed's first four functions were kept; one was corrected (`print_vector` lacked `const`, so it did not link from other files). Q9 is `solution/Doxyfile`: running `doxygen` in `solution/` writes the pages to `solution/docs/` (git-ignored), where every function of `vector2D.hpp` appears with its description; Graphviz is not installed, so the include graphs are switched off. The file functions of the second part sit beside the vectors as `src/file_tools.cpp` and the program `file-tools`.

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the library in `include/` and `src/`, one program per part in `apps/`, Google Test in `tests/`, and the `Doxyfile` of Q9. [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed.
- `solution-explained/` holds the step-by-step notebook, [`TP2-without-objects-explained.ipynb`](solution-explained/TP2-without-objects-explained.ipynb): per question, what was asked, what was done and why, the code of `solution/` shown where it answers it, and its run. Its C++ cells call the library's own functions; where a question is about a wrong version (by value, a missing `const`), the cell writes that version and lets the compiler answer.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/include/vector2D.hpp`, `solution/src/vector2D.cpp` | the vector functions and operators (Q1 to Q8) |
| `solution/include/file_tools.hpp`, `solution/src/file_tools.cpp` | the file functions (Q10 to Q14) |
| `solution/apps/` | `main` (the vectors), `file-tools` (the files) |
| `solution/tests/` | the 12 provided cases, 6 more for the vectors, 8 for the files |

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

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP2-without-objects-explained.ipynb` from `solution-explained/`.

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

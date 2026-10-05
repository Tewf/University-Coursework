# C++ TP3: The same vector, now a class

Attributes, constructors, destructor, copy semantics, resizing and smart pointers.

## State

All fourteen questions are done, the optional `operator[]` included, and run.
Two classes sit side by side because question 13 compares them: `RawVector`
(raw `int*`, questions 2 to 8, kept as the specimen of a shallow copy) and
`Vector` (`std::unique_ptr`, questions 9 to 14, the one to reuse). The debug
build is warning-free under `-Wall -Wextra -Wpedantic -Werror`, and the 17
tests pass in the debug and ASan builds and under valgrind with no error.
Valgrind found 40 bytes lost before the destructor existed and none after.
`shallow-copy-raw-vector` ends in a double free on purpose: it is question
13's demonstration, not a bug left in.

| Program in `apps/` | Question |
|---|---|
| `ten-element-vector` | 7 and 8, run under valgrind |
| `growing-vector` | 10 to 12: capacity doubling, `pop_back`, `insert`, `remove` |
| `shallow-copy-raw-vector` | 13, the compiler's copy of `RawVector` (aborts by design) |
| `copying-vectors` | 13 and 14: refused by the compiler until the deep copy existed |

## Layout

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp`), with the two classes in `include/` and `src/`, the four programs in `apps/`, and Google Test in `tests/`. Nothing was provided but the subject ([`solution/from-provided-files.md`](solution/from-provided-files.md)).
- `solution-explained/` holds the step-by-step notebook, [`TP3-custom-vectors-explained.ipynb`](solution-explained/TP3-custom-vectors-explained.ipynb): per question, what was asked, what was done and why, the code of `solution/` shown where it answers it, and its run. Its C++ cells use the classes directly; the memory questions run the programs under valgrind, and the states the solution has left behind (no destructor, no copy constructor) are rebuilt in `build/` so valgrind and the compiler can answer.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `solution/include/raw_vector.hpp`, `solution/src/raw_vector.cpp` | `RawVector` (Q2 to Q8) |
| `solution/include/vector.hpp`, `solution/src/vector.cpp` | `Vector` (Q9 to Q14) |
| `solution/apps/` | the four programs of the table above |
| `solution/tests/` | 4 cases on `RawVector`, 13 on `Vector` |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # 17 tests
./build/debug/growing-vector                           # one program per file in apps/
valgrind --leak-check=full ./build/debug/ten-element-vector
```

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "C++20" (xeus-cpp, from the course's `environment.yml`), or execute it with `jupyter nbconvert --to notebook --execute --inplace TP3-custom-vectors-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP3 - Custom Vector Class.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. Nothing but the subject was provided.

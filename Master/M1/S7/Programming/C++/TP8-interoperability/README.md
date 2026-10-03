# C++ TP8: Binding C++ to Python

pybind11: exposing constants, functions, a class with operator overloads, and an iterator.

## State

All eleven questions are answered. Three modules build under `-Werror` with the
course environment's pybind11 3.1.0 and import from Python 3.11: `my_math`
(Q1 to Q3), `fractions_lib` (Q4 to Q7) and `subset_iterator_binder` (Q8 to Q11,
on a copy of TP5's library). 5 Google Test cases and 16 pytest cases pass. The
provided `as_float` was corrected (it divided two ints). The handout's
`pybind11` clone was not made: the environment's copy is used, as the template
decided.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp-python`); [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## What the handout provides

- `module.cpp`: a self-contained module, `my_math`, to complete (Q1 to Q3)
- `fractions.cpp`: a self-contained module with the `Fraction` class inside (Q4, Q5)
- `pybind_cmake_project.zip`, unpacked beside them: the class split into header and source, a demo program, one test, an empty binding file, and the course skeleton with the pybind11 option (Q6, Q7)

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # the C++ tests
./build/debug/main                                     # the provided fractions demo
conda activate m1ai-programming
cmake --preset python && cmake --build --preset python
PYTHONPATH=build/python python -m pytest tests -q      # the Python side of all three modules
cd build/python && python -c 'import my_math; print(my_math.gcd(12, 18))'
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - C++/TP8 - Binding C++ to Python.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy, with `provided-files/` and the files `solution/` uses unchanged.
What it provides is listed above; the files the exercise completes are here as
derived work, credited in NOTICE.

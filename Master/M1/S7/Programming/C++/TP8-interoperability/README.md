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

Two folders hold the work:

- `solution/` holds what the handout asks for: a project started from [`../template/`](../template/) (`cpp-python`), with the library in `include/` and `src/`, one binding file per module in `bindings/`, the provided demo in `apps/`, Google Test in `tests/*.cpp` and pytest in `tests/*.py`. [`solution/from-provided-files.md`](solution/from-provided-files.md) says how the provided files were placed in it and what changed.
- `solution-explained/` holds the step-by-step notebook, [`TP8-interoperability-explained.ipynb`](solution-explained/TP8-interoperability-explained.ipynb): per question, what was asked, what was done and why, the binding code of `solution/` shown where it answers it, and the module used from Python. It runs on the Python kernel of the course environment, since what each question shows is the module imported and called; it builds both presets at the top.

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/bindings/my_math.cpp` | the provided module, completed (Q1 to Q3) |
| `solution/bindings/fractions_lib.cpp` | the `Fraction` class bound (Q4 to Q7) |
| `solution/bindings/subset_iterator_binder.cpp` | TP5's `Subset` and its iterators bound (Q8 to Q11) |
| `solution/include/`, `solution/src/` | `Fraction` (provided, `as_float` corrected) and TP5's `Subset`, copied unchanged |
| `solution/tests/` | 5 Google Test cases and 16 pytest cases, one Python file per module |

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

The notebook runs the same commands and builds into `solution/build/`: open it with the kernel "Python (m1ai-programming)", or execute it with `jupyter nbconvert --to notebook --execute --inplace TP8-interoperability-explained.ipynb` from `solution-explained/`.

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

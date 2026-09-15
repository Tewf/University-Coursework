# C++ TP8: Binding C++ to Python

pybind11: exposing constants, functions, a class with operator overloads, and an iterator.

## State

Not started. The C++ side builds and its one test passes; `my_math` builds and imports; `fractions_lib` builds but cannot be imported until its `PYBIND11_MODULE` is written, which is Q7. Started from `cpp-python`.

## Layout

| Path | Holds |
|---|---|
| `handout/` | the subject: the PDF and a `.txt` extraction that makes it greppable |
| `provided-files.zip`, `provided-files/` | the handout's code as downloaded, and unpacked untouched |
| `solution/` | the work: a project started from [`../template/`](../template/) (`cpp-python`) |
| `steps.json`, `steps/` | the walkthrough, one page per question |

## What the handout provides

- `module.cpp`: a self-contained module, `my_math`, to complete (Q1 to Q3)
- `fractions.cpp`: a self-contained module with the `Fraction` class inside (Q4, Q5)
- `pybind_cmake_project.zip`, unpacked beside them: the class split into header and source, a demo program, one test, an empty binding file, and the course skeleton with the pybind11 option (Q6, Q7)

## How the provided files were laid out in `solution/`

The general recipe is the template's [From a handout's provided files](../template/cpp/README.md#from-a-handouts-provided-files); here, file by file:

| From `provided-files/` | To `solution/` | Why |
|---|---|---|
| `pybind_cmake_project/include/fractions.hpp`, `src/fractions.cpp` | `include/`, `src/` | the library; used unchanged, withheld from the public copy |
| `pybind_cmake_project/src/main.cpp` | `apps/main.cpp` | the demo; unchanged, withheld |
| `pybind_cmake_project/tests/tests.cpp` | `tests/tests.cpp` | unchanged, withheld |
| `pybind_cmake_project/src/fractions_binding_module.cpp` | `bindings/fractions_lib.cpp` | the empty stub, named as the provided CMake named the module; Q7 |
| `module.cpp` | `bindings/my_math.cpp` | Q1 to Q3; `gcd` and `lcm` live in the file, the module needs nothing from the library |
| `fractions.cpp` | nowhere | its class is the library's, line for line; Q4 and Q5 are written straight into `bindings/fractions_lib.cpp` |
| `pybind_cmake_project/CMakeLists.txt`, the pybind11 clone Q7 asks for | nowhere | `cmake/pybind11.cmake` uses the course env's pybind11 and the `python` preset replaces `-DBUILD_PYTHON_LIB=ON` |

## Running it

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug                                   # once tests/ has a file
./build/debug/main                                     # one program per file in apps/
conda activate m1ai-programming
cmake --preset python && cmake --build --preset python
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

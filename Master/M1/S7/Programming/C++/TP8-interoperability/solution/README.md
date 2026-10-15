# TP8 solution: binding C++ to Python

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
three pybind11 modules importable from Python, over a `Fraction` class and
over TP5's `Subset` library.
[from-provided-files.md](from-provided-files.md) says where each provided
file went.

## Contents

| Path | Holds |
|---|---|
| `bindings/my_math.cpp` | the module `my_math`: the provided module, completed (Q1 to Q3) |
| `bindings/fractions_lib.cpp` | the module `fractions_lib`: the `Fraction` class bound (Q4 to Q7) |
| `bindings/subset_iterator_binder.cpp` | the module `subset_iterator_binder`: `Subset` and its iterators bound (Q8 to Q11) |
| `include/`, `src/` | `Fraction` (provided, `as_float` corrected) and TP5's `Subset`, copied unchanged |
| `apps/main.cpp` | the provided fractions demo |
| `tests/*.cpp` | 5 Google Test cases on `Fraction` |
| `tests/*.py` | 16 pytest cases, one file per module |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/`, `tests/` and `bindings/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it. The
modules are built for the Python that is active when CMake configures, with
that environment's pybind11 (or a downloaded one), so activate it first.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug                                 # the 5 C++ tests
./build/debug/main

conda activate m1ai-programming
cmake --preset python && cmake --build --preset python   # modules in build/python/
PYTHONPATH=build/python python -m pytest tests -q        # the 16 Python tests
cd build/python && python -c 'import my_math; print(my_math.gcd(12, 18))'
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |
| `python` | `release` plus the three modules, output in `build/python/` |

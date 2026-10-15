# TP6 solution: templates

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
a header-only library of function and class templates, one header per topic,
all in the namespace `generic`.

## Contents

| Path | Holds |
|---|---|
| `include/maximum.hpp` | `max` of two values (Q1) and of any number of them (Q9) |
| `include/arithmetic.hpp` | `add` and its `std::vector<int>` specialisation (Q2, Q3), `average` (Q4) |
| `include/map.hpp` | `map` over a function pointer (Q5) |
| `include/pair.hpp` | `Pair<T1, T2>` (Q6) |
| `include/vector.hpp` | `Vector<T>`, TP3's vector made generic (Q7) |
| `include/matrix.hpp` | `Matrix<Rows, Cols>` (Q8) |
| `include/print.hpp` | the variadic `print` (Q10) |
| `apps/main.cpp` | the program `main`: every question once |
| `tests/` | 26 Google Test cases, one file per header |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: `src/` is empty, so the library is header-only; every `.cpp` in `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug          # the 26 tests
./build/debug/main
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

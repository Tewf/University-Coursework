# TP3 solution: the vector as a class

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
two growable vector classes side by side, `RawVector` on a raw `int*` and
`Vector` on a `std::unique_ptr` with a deep copy, so that the shallow copy of
the first can be compared with the second.

## Contents

| Path | Holds |
|---|---|
| `include/raw_vector.hpp`, `src/raw_vector.cpp` | `RawVector` (Q2 to Q8) |
| `include/vector.hpp`, `src/vector.cpp` | `Vector` (Q9 to Q14) |
| `apps/ten-element-vector.cpp` | Q7, Q8: ten elements, meant to be run under valgrind |
| `apps/growing-vector.cpp` | Q10 to Q12: capacity doubling, `pop_back`, `insert`, `remove` |
| `apps/shallow-copy-raw-vector.cpp` | Q13: the compiler's copy of `RawVector`; it ends in a double free on purpose |
| `apps/copying-vectors.cpp` | Q13, Q14: copies of `Vector` that stay independent |
| `tests/` | 17 Google Test cases: 4 on `RawVector`, 13 on `Vector` |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug                                      # the 17 tests
./build/debug/growing-vector
valgrind --leak-check=full ./build/debug/ten-element-vector
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

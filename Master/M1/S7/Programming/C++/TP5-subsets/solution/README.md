# TP5 solution: subsets and iterators

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
a `Subset` class over `{0, ..., n-1}` with an iterator over its elements and
an iterator over all subsets of a given size, both usable with STL algorithms.

## Contents

| Path | Holds |
|---|---|
| `include/subset.hpp`, `src/subset.cpp` | `Subset`, `ElementsIterator`, `SubsetIterator`: the library |
| `apps/main.cpp` | the program `main`: {0,3}, every 3-subset of {0..4}, then C(20,10) counted with `std::for_each` |
| `tests/` | 24 Google Test cases, one file per class |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug          # the 24 tests
./build/debug/main
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

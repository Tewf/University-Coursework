# TP2 solution: C++ without objects

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
a 2D vector written as a struct and free functions with operators, then
functions that read, search and append to a text file.
[from-provided-files.md](from-provided-files.md) says where each provided
file went.

## Contents

| Path | Holds |
|---|---|
| `include/vector2D.hpp`, `src/vector2D.cpp` | the vector functions and operators (Q1 to Q8) |
| `include/file_tools.hpp`, `src/file_tools.cpp` | the file functions (Q10 to Q14) |
| `apps/main.cpp` | the program `main`: the vector operations |
| `apps/file-tools.cpp` | the program `file-tools`: the four file functions on one file |
| `tests/` | 26 Google Test cases: the 12 provided, 6 more on vectors, 8 on files |
| `Doxyfile` | Q9: the documentation, written by `doxygen` into `docs/` (not committed) |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug                                  # the 26 tests
./build/debug/main
./build/debug/file-tools <file> <word> [text-to-append]
doxygen                                               # then open docs/html/index.html
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

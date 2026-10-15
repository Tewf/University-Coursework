# TP1 solution: first programs, CMake and tests

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
the practical's small programs, a library holding `gcd`, `lcm` and the circle
formulas, and its Google Test cases.
[from-provided-files.md](from-provided-files.md) says where each provided
file went.

## Contents

| Path | Holds |
|---|---|
| `include/`, `src/` | `utils` (`gcd`, `lcm`) and `circle` (`circle_area`, `circle_circumference`): the library |
| `apps/hello-world.cpp` | Q1 |
| `apps/compute-circle.cpp` | Q2 to Q4: area and circumference of a circle whose radius is the argument |
| `apps/main.cpp` | Q5: the gcd of two integers read on standard input |
| `apps/compute-lcm.cpp` | Q6: the lcm of two integers read on standard input |
| `apps/calculator.cpp` | Q8, Q9: a command-line calculator parsed with Boost.program_options |
| `tests/` | Q7: 10 Google Test cases |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.
`calculator` needs `libboost-program-options-dev`; without it CMake warns and
builds everything else.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug                     # the 10 tests
./build/debug/hello-world
./build/debug/compute-circle 1.5
echo "12 18" | ./build/debug/main
echo "4 6" | ./build/debug/compute-lcm
./build/debug/calculator lcm 4 6
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

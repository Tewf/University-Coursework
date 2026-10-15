# TP7 solution: concurrent programming

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
threads, a shared counter protected three ways, a buffer that refuses when
full or empty, a monitor buffer with condition variables, and the timing of
each approach.

## Contents

| Path | Holds |
|---|---|
| `include/counting.hpp`, `src/counting.cpp` | the shared counter: unprotected, behind a mutex, atomic (Q4, Q5, Q9, Q10) |
| `include/throwing_buffer.hpp`, `src/throwing_buffer.cpp` | the buffer that throws when it cannot serve (Q6, Q7) |
| `include/buffer.hpp`, `src/buffer.cpp` | the monitor buffer, which waits instead (Q8) |
| `include/producer_consumer.hpp` | the producer and consumer templates (Q6) |
| `apps/` | one program per stage: `hello_threads` (Q1), `ten_threads` (Q2, Q3), `race` (Q4, Q5), `producer_consumer_throwing` (Q6, Q7), `producer_consumer` (Q8), `timing` (Q9, Q10) |
| `tests/` | 15 Google Test cases, one file per unit; they check totals, never an ordering |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it. Run
the programs from the `debug` build: the subject asks for no optimisation,
timings included.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug          # the 15 tests
./build/debug/race            # one program per file in apps/
./build/debug/timing
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

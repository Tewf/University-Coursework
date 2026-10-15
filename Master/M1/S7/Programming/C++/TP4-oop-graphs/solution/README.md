# TP4 solution: objects and graphs

A CMake project in C++20, compiled under `-Wall -Wextra -Wpedantic -Werror`:
a small graph library built on abstract base classes, with adjacency-matrix
storage, weights, a complete graph of points with two distances, and a path
search.

## Contents

| Path | Holds |
|---|---|
| `include/graph.hpp`, `weighted_graph.hpp`, `complete_graph.hpp` | the three abstract classes (Q4 to Q6, Q9, Q14, Q15) |
| `include/adjacence_matrix_graph.hpp`, `adjacence_matrix_weighted_graph.hpp` | the two matrix storages (Q2, Q7) |
| `include/coordinates_graph.hpp`, `point.hpp` | the map of points and its Euclidean and Manhattan distances (Q10 to Q13) |
| `src/` | one source per header |
| `apps/social-network.cpp` | Q3: who follows whom |
| `apps/tram-network.cpp` | Q8: travel times on an invented tram line |
| `apps/geographic-map.cpp` | Q12, Q13: distances and a route on a map |
| `apps/find-paths.cpp` | Q16: `find_path` and `path_weight` on the three graphs |
| `tests/` | 22 Google Test cases over the graph classes and the path search |
| `CMakeLists.txt`, `CMakePresets.json`, `cmake/` | the build: every `.cpp` in `src/`, `apps/` and `tests/` is picked up without editing CMake |

## Build, run, test

Needs CMake 3.25 or later and a C++20 compiler. Google Test is the system
package (`libgtest-dev`) when installed, otherwise CMake downloads it.

```bash
cmake --preset debug && cmake --build --preset debug
ctest --preset debug          # the 22 tests
./build/debug/find-paths      # one program per file in apps/
```

| Preset | Gives |
|---|---|
| `debug` | `-g`, tests on, output in `build/debug/` |
| `release` | `-O3 -DNDEBUG`, tests on, output in `build/release/` |
| `asan` | `debug` plus AddressSanitizer and UBSan, output in `build/asan/` |

Without presets, `cmake -S . -B build && cmake --build build` makes a Release
build without the tests.

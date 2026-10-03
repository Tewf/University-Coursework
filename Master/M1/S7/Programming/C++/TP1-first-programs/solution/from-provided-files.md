# How the provided files became this project

`../provided-files/` is the handout's code as it was unpacked, untouched. This folder is a project started from the template on 2026-09-15 (`../../template/new-project.sh cpp solution TP1-first-programs`) with those files copied in. The general recipe is the template's [From a handout's provided files](../../template/cpp/README.md#from-a-handouts-provided-files).

## Where each file went

| From `../provided-files/` | To here | Why |
|---|---|---|
| `hello-world/hello-world.cpp` | `apps/hello-world.cpp` | used unchanged, withheld from the public copy |
| `compute-circle/compute-circle.cpp` | `apps/compute-circle.cpp` | completed in Q2 to Q4 |
| `calculator/include/utils.hpp`, `calculator/src/utils.cpp` | `include/`, `src/` | the library; `gcd` (Q5) is already written, `lcm` is Q6 and Q9 |
| `calculator/src/main.cpp` | `apps/main.cpp` | the program of Q5 |
| `other-files/calculator.cpp` | `apps/calculator.cpp` | Q8; Boost is linked to this one target |
| `calculator/tests/tests.cpp` | `tests/tests.cpp` | extended in Q7 |
| the three `CMakeLists.txt`, the `.vscode/` folders | nowhere | replaced by the template's files, see below |

## What changed on the CMake side

Three CMake files came with TP1: `hello-world/` (three lines), `compute-circle/` (flags, build types, C++20 commented out) and `calculator/` (the course skeleton). Each of their settings now lives in one of the template's files:

| The provided file had | It is now |
|---|---|
| `set(CMAKE_CXX_FLAGS "-Wall -Wextra -Wpedantic -Werror")`, global | `cmake/compiler-options.cmake`: the same four flags on the `project_warnings` target, linked by our targets only, so fetched code never sees `-Werror` |
| `set(CMAKE_CXX_STANDARD 20)` and the Debug `-g` / Release `-O3` lines | `cmake/targets.cmake` sets C++20; `-g` and `-O3 -DNDEBUG` are CMake's own defaults, chosen by the `debug` and `release` presets |
| `file(GLOB SOURCES src/*.cpp)` then `list(REMOVE_ITEM ... main.cpp)` | `cmake/targets.cmake`: `src/` is the library, `apps/` the programs, both globbed with `CONFIGURE_DEPENDS`, so a new file needs no edit |
| `add_library(${PROJECT_NAME} STATIC ...)` and `add_executable(main src/main.cpp)` | the library target is `project_library` (archive `lib<project>.a`); one executable per file in `apps/` |
| `option(BUILD_TESTS)`, `FetchContent` of googletest v1.17.0, `add_test(NAME tests ...)` | `cmake/googletest.cmake`: the system package first, the same release fetched otherwise; `gtest_discover_tests` registers each test; the presets set `BUILD_TESTS=ON` |
| `.vscode/settings.json` passing `-DBUILD_TESTS=ON -DCMAKE_EXPORT_COMPILE_COMMANDS=ON` | `CMakePresets.json`, read by the command line and by VS Code alike; `compile_commands.json` is always exported |
| `add_executable(hello-world hello-world.cpp)`, `cmake_minimum_required(VERSION 3.5)` | the `apps/` loop; the template needs CMake 3.24 for `FIND_PACKAGE_ARGS` |
| `# set(CMAKE_CXX_STANDARD 20)` to uncomment in Q4 | already on: `std::numbers::pi` compiles from the start |
| `-Weffc++` in `compute-circle/` and `calculator/` | the `WARN_EFFCXX` option, off: the GCC manual itself says the standard headers do not follow all of its rules |
| `# find_package(Boost ...)` and `Boost::boost` on the library, to uncomment in Q8 | `cmake/targets.cmake`, External dependencies: `Boost::program_options` on the `calculator` target alone, and optional, so the rest builds without the development package |

## What changed in the sources

`apps/hello-world.cpp` is still byte for byte the provided file. Every other provided file was completed:

| File | Change |
|---|---|
| `apps/compute-circle.cpp` | written (Q2 to Q4); the formulas moved to `src/circle.cpp` |
| `src/utils.cpp`, `include/utils.hpp` | Mohamed's `gcd` kept, made non-negative with `std::abs` (Q5); `lcm` added (Q6) |
| `apps/main.cpp` | written (Q5) |
| `apps/calculator.cpp` | the `lcm` method (Q9), a check that both numbers were given, `": "` in the parse error |
| `tests/tests.cpp` | the provided cases kept, gcd and lcm cases added (Q7) |

New files, not from the handout: `apps/compute-lcm.cpp` (Q6), `include/circle.hpp`, `src/circle.cpp`, `tests/test_circle.cpp`.

To recheck, from this folder:

```bash
diff ../provided-files/hello-world/hello-world.cpp apps/hello-world.cpp   # no output: identical
diff ../provided-files/other-files/calculator.cpp apps/calculator.cpp
```

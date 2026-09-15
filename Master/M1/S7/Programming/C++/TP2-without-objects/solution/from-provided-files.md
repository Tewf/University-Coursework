# How the provided files became this project

`../provided-files/` is the handout's code as it was unpacked, untouched. This folder is a project started from the template on 2026-09-15 (`../../template/new-project.sh cpp solution TP2-without-objects`) with those files copied in. The general recipe is the template's [From a handout's provided files](../../template/cpp/README.md#from-a-handouts-provided-files).

## Where each file went

| From `../provided-files/` | To here | Why |
|---|---|---|
| `include/vector2D.hpp` | `include/vector2D.hpp` | used unchanged, withheld from the public copy |
| `src/vector2D.cpp` | `src/vector2D.cpp` | the stubs the whole practical fills |
| `src/main.cpp` | `apps/main.cpp` | the program |
| `tests/tests_vector2D.cpp` | `tests/tests_vector2D.cpp` | given tests; withheld until a test of mine is added |
| `CMakeLists.txt` | nowhere | replaced by the template's files, see below |

## What changed on the CMake side

The provided `CMakeLists.txt` is the course skeleton, line for line. Each of its settings now lives in one of the template's files:

| The provided file had | It is now |
|---|---|
| `set(CMAKE_CXX_FLAGS "-Wall -Wextra -Wpedantic -Werror")`, global | `cmake/compiler-options.cmake`: the same four flags on the `project_warnings` target, linked by our targets only, so fetched code never sees `-Werror` |
| `set(CMAKE_CXX_STANDARD 20)` and the Debug `-g` / Release `-O3` lines | `cmake/targets.cmake` sets C++20; `-g` and `-O3 -DNDEBUG` are CMake's own defaults, chosen by the `debug` and `release` presets |
| `file(GLOB SOURCES src/*.cpp)` then `list(REMOVE_ITEM ... main.cpp)` | `cmake/targets.cmake`: `src/` is the library, `apps/` the programs, both globbed with `CONFIGURE_DEPENDS`, so a new file needs no edit |
| `add_library(${PROJECT_NAME} STATIC ...)` and `add_executable(main src/main.cpp)` | the library target is `project_library` (archive `lib<project>.a`); one executable per file in `apps/` |
| `option(BUILD_TESTS)`, `FetchContent` of googletest v1.17.0, `add_test(NAME tests ...)` | `cmake/googletest.cmake`: the system package first, the same release fetched otherwise; `gtest_discover_tests` registers each test; the presets set `BUILD_TESTS=ON` |
| `.vscode/settings.json` passing `-DBUILD_TESTS=ON -DCMAKE_EXPORT_COMPILE_COMMANDS=ON` | `CMakePresets.json`, read by the command line and by VS Code alike; `compile_commands.json` is always exported |
| nothing about `-Werror` being relaxed, which Q1 allows while the stubs are empty | add `-Wno-error=unused-parameter` to the flag line in `cmake/compiler-options.cmake`, and take it out at the end |

## What changed in the sources

One file differs from `provided-files/`: `include/vector2D.hpp` no longer carries the lecturer's email in its header comment. Every other file is byte for byte the provided one.

To recheck, from this folder:

```bash
diff ../provided-files/include/vector2D.hpp include/vector2D.hpp
diff ../provided-files/src/vector2D.cpp src/vector2D.cpp                    # no output: identical
```

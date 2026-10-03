# How the provided files became this project

`../provided-files/` is the handout's code as it was unpacked, untouched. This folder is a project started from the template on 2026-09-15 (`../../template/new-project.sh cpp-python solution TP8-interoperability`) with those files copied in. The general recipe is the template's [From a handout's provided files](../../template/cpp/README.md#from-a-handouts-provided-files).

## Where each file went

| From `../provided-files/` | To here | Why |
|---|---|---|
| `pybind_cmake_project/include/fractions.hpp` | `include/` | the library's header; used unchanged, withheld from the public copy |
| `pybind_cmake_project/src/fractions.cpp` | `src/` | the library; `as_float` corrected (below), so it is now derived work |
| `pybind_cmake_project/src/main.cpp` | `apps/main.cpp` | the demo; unchanged, withheld |
| `pybind_cmake_project/tests/tests.cpp` | `tests/tests.cpp` | unchanged, withheld |
| `pybind_cmake_project/src/fractions_binding_module.cpp` | `bindings/fractions_lib.cpp` | the stub, named as the provided CMake named the module; holds the Q4 bindings, completed for Q5, built for Q7 |
| `module.cpp` | `bindings/my_math.cpp` | Q1 to Q3; completed with `e`, `golden_ratio` and `lcm`; the module needs nothing from the library |
| `fractions.cpp` | nowhere | its class is the library's, line for line; its bindings are in `bindings/fractions_lib.cpp`, module renamed (see that file) |
| TP5's `include/subset.hpp`, `src/subset.cpp` (not provided: the earlier practical) | `include/`, `src/` | Q8 asks for a copy; byte for byte TP5's, bound by `bindings/subset_iterator_binder.cpp` |
| `pybind_cmake_project/CMakeLists.txt`, the pybind11 clone Q7 asks for | nowhere | replaced by the template's files, see below |

## What changed on the CMake side

The provided `CMakeLists.txt` is the course skeleton plus the pybind11 block. Each of its settings now lives in one of the template's files:

| The provided file had | It is now |
|---|---|
| `set(CMAKE_CXX_FLAGS "-Wall -Wextra -Wpedantic -Werror")`, global | `cmake/compiler-options.cmake`: the same four flags on the `project_warnings` target, linked by our targets only, so fetched code never sees `-Werror` |
| `set(CMAKE_CXX_STANDARD 20)` and the Debug `-g` / Release `-O3` lines | `cmake/targets.cmake` sets C++20; `-g` and `-O3 -DNDEBUG` are CMake's own defaults, chosen by the `debug` and `release` presets |
| `file(GLOB SOURCES src/*.cpp)` then `list(REMOVE_ITEM ... main.cpp)` | `cmake/targets.cmake`: `src/` is the library, `apps/` the programs, both globbed with `CONFIGURE_DEPENDS`, so a new file needs no edit |
| `add_library(${PROJECT_NAME} STATIC ...)` and `add_executable(main src/main.cpp)` | the library target is `project_library` (archive `lib<project>.a`); one executable per file in `apps/` |
| `option(BUILD_TESTS)`, `FetchContent` of googletest v1.17.0, `add_test(NAME tests ...)` | `cmake/googletest.cmake`: the system package first, the same release fetched otherwise; `gtest_discover_tests` registers each test; the presets set `BUILD_TESTS=ON` |
| `.vscode/settings.json` passing `-DBUILD_TESTS=ON -DCMAKE_EXPORT_COMPILE_COMMANDS=ON` | `CMakePresets.json`, read by the command line and by VS Code alike; `compile_commands.json` is always exported |
| `-Weffc++` in the flag line | the `WARN_EFFCXX` option, off: the GCC manual itself says the standard headers do not follow all of its rules |
| `list(REMOVE_ITEM SOURCES ... fractions_binding_module.cpp)` | unnecessary: `bindings/` is its own folder, never part of the library |
| `set_target_properties(... POSITION_INDEPENDENT_CODE ON)` on the library | the same line in `cmake/targets.cmake`, for every project, so any library can become a module |
| `option(BUILD_PYTHON_LIB)`, `add_subdirectory(pybind11)`, `pybind11_add_module(fractions_lib src/fractions_binding_module.cpp)` | `cmake/pybind11.cmake`: the course env's pybind11 through `python -m pybind11 --cmakedir`, a pinned release fetched otherwise, one module per file in `bindings/`; the `python` preset sets the option |
| the handout's hand-written `g++ -shared -fPIC $(python3-config --includes) ...` for the single-file modules of Q2 and Q4 | the same module built by the `python` preset: `bindings/my_math.cpp` is `module.cpp` as is |

## What changed in the sources

- `src/fractions.cpp`: `as_float` divided two ints, so `Fraction(2, 3).as_float()` was 0. It now converts to float first; the comment there quotes the old line. Its `.publishignore` line has to go before it is committed.
- `bindings/my_math.cpp`: the TODO replaced by the two constants and the function it asked for, and a contract comment.
- `bindings/fractions_lib.cpp`, `bindings/subset_iterator_binder.cpp`: written for Q4 to Q11.
- `tests/test_fractions.cpp` (C++) and `tests/test_*.py` (pytest, one per module) are new; `tests/tests.cpp` is unchanged.

`include/fractions.hpp`, `apps/main.cpp` and `tests/tests.cpp` are byte for byte the provided ones. To recheck, from this folder:

```bash
diff ../provided-files/pybind_cmake_project/include/fractions.hpp include/fractions.hpp   # no output
diff ../provided-files/pybind_cmake_project/src/fractions.cpp src/fractions.cpp           # the as_float fix
diff ../../TP5-subsets/solution/src/subset.cpp src/subset.cpp                             # no output
diff ../provided-files/module.cpp bindings/my_math.cpp                                    # the Q3 additions
```

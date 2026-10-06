# cmake/

The build, one file per concern, included by `../CMakeLists.txt`.

| File | Concern |
|---|---|
| `targets.cmake` | the library from `src/`, one executable per file in `apps/` |
| `compiler-options.cmake` | the warning flags, `-Wall -Wextra -Wpedantic -Werror`, for our code only |
| `googletest.cmake` | Google Test (the system package, else a pinned release) and the `tests` program |
| `base-presets.json` | the `debug`, `asan` and `release` presets that `../CMakePresets.json` includes |

# cmake/

The build, one file per concern, included by `../CMakeLists.txt`.

| File | Concern |
|---|---|
| `targets.cmake` | the library from `src/`, one executable per file in `apps/` |
| `compiler-options.cmake` | the warning flags, `-Wall -Wextra -Wpedantic -Werror`, for our code only |
| `googletest.cmake` | Google Test from `../third_party/`, and the `tests` program |
| `base-presets.json` | the `debug`, `asan` and `release` presets that `../CMakePresets.json` includes |

Generated with Claude Code (Anthropic) on 2026-10-06 and 2026-10-18. DALIA D3, see the report.

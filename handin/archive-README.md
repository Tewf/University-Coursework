# TSP solver: the final submission

The Travelling Salesman Problem, solved exactly with Held-Karp and approximately with our heuristic, farthest
insertion from the two furthest cities, and measured against three published baselines. Programming course, M1
Artificial Intelligence, Université Grenoble Alpes. Mohamed Ali Tewfik Hamlil and Yousra Amachat, 15 November 2026.

The report is handed in beside this archive, as its own PDF.

## What the archive holds

| Path | Holds |
|---|---|
| `build-TSPsolver.sh` | builds the solver and its tests into `build/` |
| [`solution/`](solution/README.md) | the solver: headers in `include/`, the library in `src/`, one program per file in `apps/`, Google Test in `tests/` and vendored in `third_party/` |
| [`features/`](features/README.md) | the extras beyond the subject: the visualization page |

Every folder has a `README.md` that lists its files, one line each.

## Build, run, test

```bash
bash build-TSPsolver.sh                                     # -> build/TSPsolver, build/tests, build/TSPevaluate
./build/TSPsolver <instance_path> <output_path> -m held-karp
./build/TSPsolver <instance_path> <output_path>             # the default: furthest-pair-insertion
./build/tests                                               # 82 tests
```

CMake 3.16 or later and a C++20 compiler are all the build needs. `-m` takes `trivial`, `held-karp`,
`furthest-pair-insertion`, `random`, `nearest-neighbour` or `greedy-edge`; an unknown name is refused with this list.

## Not in the archive

The provided files are the course's, so they are left out. The page's checks need them, with this step first:

| To run | Put back first |
|---|---|
| the checks of `features/visualization/` | the provided `TSP-instances.zip`, unpacked into `solution/TSP-instances/`, so that `coord/` and `lower_diag/` sit there |

The development presets (`CMakePresets.json`) are left out too: the build script does not read them. The evaluation's instances and results, the design records and the machine the times were measured on stay in our working repository: using the code needs none of them, and the report gives the figures.

Generated with Claude Code (Anthropic) on 2026-11-02 and 2026-11-10. DALIA D3, see the report.

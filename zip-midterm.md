# Packing the mid-term hand-in

> **Not part of the report.** `zip-midterm.sh` and this page are tooling for
> handing the code in, not work on the solver. The report leaves them out of
> its chronology, its features and its design, and the commits that add or
> change them are not gathered into it.

## What the checkpoint wants

By 18 October: one `.zip` or `.tar.gz` of code that builds with
`bash build-TSPsolver.sh` and solves an instance with the trivial method. No
report is due at this stage; it comes with the final submission.

## Making the archive

```bash
bash zip-midterm.sh                          # in a clone of TSP: packs HEAD
git fetch tsp && bash zip-midterm.sh tsp/main  # in the coursework clone: packs the shared trunk
```

It writes `TSPsolver-midterm.zip` at the project root, ignored by git. The
files sit at the top of the archive, with no enclosing folder, so
`build-TSPsolver.sh` is at its root. Commit first: only committed files are
packed.

In the coursework clone, pack `tsp/main` rather than `HEAD`, so the teacher
receives exactly what both of us have on the trunk.

## What goes in, and what stays out

| In (44 files today) | Out |
|---|---|
| `build-TSPsolver.sh` | `report/`: due at the final submission |
| `solution/CMakeLists.txt` | `handout/`, `provided-files/`: the teacher's own |
| `solution/cmake/*.cmake` | `solution/TSP-instances/`: the tests do not read them |
| `solution/apps/`, `include/`, `src/`, `tests/` sources | every `README.md`, `CMakePresets.json`, `.vscode/`, dotfiles |

CMake finds sources by folder, so `apps/`, `include/`, `src/` and `tests/`
go whole: leaving out one `.cpp` would change what is built, not shrink it.

## How it checks itself

Before writing the archive, the script unpacks it into a temporary folder,
runs `build-TSPsolver.sh` there and then `./build/tests`. If either fails,
nothing is written and the logs are kept for reading. In a clone that sets
`git config scrub.pattern`, an archive holding anything the pattern matches
is refused too.

It needs `git`, `unzip`, CMake 3.24 or later and a C++20 compiler. The build
also needs network access to fetch GoogleTest, unless GTest is installed.

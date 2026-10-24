# The mid-term checkpoint, 18 October 2026

> Tooling, not work on the solver. The report's section on the code
> structure describes the archive; this page is the working note behind it.

## What the checkpoint wants

One `.zip` or `.tar.gz` of code that builds with `bash build-TSPsolver.sh`
and solves an instance with the trivial method. No report is due at this
stage; it comes with the final submission.

## Making the archive

```bash
bash handin/pack.sh midterm            # in a clone of TSP: packs HEAD
bash handin/pack.sh midterm tsp/main   # in the coursework clone: packs the trunk
```

It writes `TSPsolver-midterm.zip` at the project root, ignored by git. The
files sit at the top of the archive, with no enclosing folder, so
`build-TSPsolver.sh` is at its root. Commit first: only committed files are
packed, and pack from `main`, so the teacher receives exactly the trunk.

## What goes in, and what stays out

| In (87 files) | Out |
|---|---|
| `build-TSPsolver.sh` | `report/`: due at the final submission |
| `solution/CMakeLists.txt` | `handout/`, `provided-files/`: the teacher's own |
| `solution/cmake/*.cmake` | `solution/TSP-instances/`: the tests do not read them |
| `solution/apps/`, `include/`, `src/`, `tests/` sources | every `README.md`, `CMakePresets.json`, `.vscode/`, dotfiles |
| `solution/third_party/googletest/`, with its licence | |

CMake finds sources by folder, so `apps/`, `include/`, `src/` and `tests/`
go whole: leaving out one `.cpp` would change what is built, not shrink it.

## How it checks itself

Before writing the archive, the script unpacks it into a temporary folder,
runs `build-TSPsolver.sh` there and then `./build/tests`. If either fails,
nothing is written and the logs are kept for reading. In a clone that sets
`git config scrub.pattern`, an archive holding anything the pattern matches
is refused too.

It needs `git`, `unzip`, CMake 3.16 or later and a C++20 compiler. Google
Test is vendored, so the build needs neither network nor a package.

Generated with Claude Code (Anthropic) from 2026-10-14 to 2026-10-18. DALIA D3, see the report.

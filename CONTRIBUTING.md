# Working on this project, two of us

The trunk is `main` on `Tewf/TSP`, private. Everything lands there, and it is
the only place both of us can see each other's work.

## We reach it from two different directions

**Yousra** clones the repository and works in it normally, on `main`. The
project is the repository: `README.md`, `solution/` and `report/` sit at
the root.

```bash
git clone git@github.com:Tewf/TSP.git
cd TSP
git pull                      # at the start of each session
```

**Mohamed** has this folder as a *subtree* inside a larger private repository
of coursework, so the same files live under a long prefix and ordinary
`git push` would send the wrong thing. His subtree syncs with `main`. Two
commands do it, both run from the root of the coursework repository:

```bash
PREFIX=Master/M1/S7/Programming/Project-TSPSolver

git subtree pull --prefix=$PREFIX tsp main -m "Merge the TSP solver's main"
git subtree push --rejoin -m "Merge the split pushed to main" --prefix=$PREFIX tsp main
```

Commits arrive on `main` with their messages and authors intact.
`--rejoin` records what was pushed in the coursework history; without it,
the next pull merges from an older point and every line changed since the
push conflicts with its own older copy (it happened on 24 October). The
`-m` gives that record a subject the `commit-msg` hook accepts; git-subtree
still appends the lines it finds the record by.

## Pull before you push

A subtree push replays local history onto the remote, so it is refused
outright if the remote has moved ahead. So: **pull at the start of a session,
push at the end of it.**

Never force-push `main`. The subtree machinery cannot recover from a rewritten
remote history, and the other side's clone would have to be thrown away.

## One branch

Since 10 November, with the project finished, `main` is the only branch:
what is on it is the project. The hand-in is not a branch but an archive,
packed from `main` by `handin/pack.sh`, which takes only what using the code
needs (decision 0006). The working branches of the two months are kept as
tags, so their history stays readable:

| Tag | What it keeps |
|---|---|
| `history/tewfik` | Mohamed's working branch: `main` plus the tooling that synced the two |
| `history/yousra` | Yousra's working branch |
| `history/visualization` | the visualization page's whole history, the record of how the AI made it (decision 0002) |

## Commits

One commit is one subject: the thing you could title without an "and".
Subject line 72 characters or fewer, then a blank line, then **why** it
changed — the diff already shows what. The reasoning in the commits is the project's record; on `main` the logbook in
`report/` tells the same steps in dated entries without naming a commit,
since the jury reads `main` without the repository.

Never commit build output, generated tours or editor state. `.gitignore` at
this level covers the project's own output; `solution/.gitignore` covers the
CMake trees and `report/.gitignore` the LaTeX droppings.

## What is where

| Path | What it is |
|---|---|
| `solution/` | the C++ project: library in `src/`, programs in `apps/`, tests in `tests/` |
| `features/` | the extras beyond the subject: the visualization page; handed in beside `solution/` |
| `report/` | the logbook, one folder per entry — `make` builds `main.pdf` |
| `handout/` | the subject and the TSPLIB 95 format specification, each with a greppable `.txt` |
| `provided-files/` | what the course gave, as downloaded: the instances archive, the generator, the tour checker |
| `solution/TSP-instances/` | the provided instances, unpacked where the code reads them |
| `reference-machines.md` | the machines we measured on, and the limits the solver computes on each |
| `handin/` | one page per deadline saying what the teacher receives, and `pack.sh`, which packs and checks it |

Open questions are issues on the repository rather than remarks in a commit,
so that the answer arrives somewhere both of us will find it.

Generated with Claude Code (Anthropic) from 2026-09-21 to 2026-10-24. DALIA D3, see the report.

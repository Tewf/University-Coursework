# Working on this project, two of us

The trunk is `main` on `Tewf/TSP`, private. Everything lands there, and it is
the only place both of us can see each other's work.

## We reach it from two different directions

That asymmetry is the one thing worth understanding before pushing anything.

**Yousra** clones the repository and works in it normally, on her branch
`yousra`. The project is the repository: `README.md`, `solution/` and
`report/` sit at the root.

```bash
git clone git@github.com:Tewf/TSP.git
cd TSP
git switch yousra
```

**Mohamed** has this folder as a *subtree* inside a larger private repository
of coursework, so the same files live under a long prefix and ordinary
`git push` would send the wrong thing. His subtree syncs with his branch
`tewfik`, never with `main`. Two commands do it, both run from the root of
the coursework repository:

```bash
PREFIX=Master/M1/S7/Programming/Project-TSPSolver

git subtree pull --prefix=$PREFIX tsp tewfik -m "Merge the TSP solver's branch"
git subtree push --rejoin -m "Merge the split pushed to tewfik" --prefix=$PREFIX tsp tewfik
```

Commits arrive on `tewfik` with their messages and authors intact.
`--rejoin` records what was pushed in the coursework history; without it,
the next pull merges from an older point and every line changed since the
push conflicts with its own older copy (it happened on 24 October). The
`-m` gives that record a subject the `commit-msg` hook accepts; git-subtree
still appends the lines it finds the record by.

## Pull before you push — this is the rule that keeps it painless

A subtree push replays local history onto the remote, so it is refused
outright if the remote has moved ahead. Recovering means pulling, resolving,
and pushing again, which is a merge nobody enjoys doing at 2 a.m. before a
deadline.

So: **pull at the start of a session, push at the end of it, and keep the two
sides within a few commits of each other.** Long-lived divergence is what
makes subtree merges ugly; short ones are invisible.

Mohamed's session, in full, from the root of the coursework tree:

| When | Command | Why |
|---|---|---|
| start | `git subtree pull --prefix=$PREFIX tsp tewfik` | take what is on `tewfik`, Yousra's merges included |
| end | `git subtree push --rejoin -m "Merge the split pushed to tewfik" --prefix=$PREFIX tsp tewfik` | send the session, and record what was sent |
| end, when something is for the teacher | `bash $PREFIX/workbench/sync-to-main.sh` | carry it to `main`, then record `main` as merged into `tewfik` |
| after a sync | `git subtree pull --prefix=$PREFIX tsp tewfik` | take that record back, so the two sides agree |

Yousra, after each sync: `git switch yousra && git merge origin/main`, then
work and push as usual.

Never force-push `main`. The subtree machinery cannot recover from a rewritten
remote history, and the other side's clone would have to be thrown away.

## Three branches, one job each

- **`main` is the hand-in**: what the teacher receives, as it is, at each
  deadline. Nothing lands on it that is not meant for the jury: no note to
  each other, no hash in the report, no half-done method. It always builds,
  and it only moves by a fast-forward or a merge from a working branch.
- **`tewfik`** is Mohamed's working branch: `main` plus what is held back
  from the hand-in (the heuristic's files) plus `workbench/`, his tooling,
  which `main` ignores. His subtree syncs with it.
- **`yousra`** is Yousra's working branch; anything goes there.

Work reaches `main` through `workbench/sync-to-main.sh`, which cherry-picks
every commit of `tewfik` that touches no held-back path and pushes `main`;
keep held-back work in commits of its own. `main` comes back into `tewfik`
by a merge, or by the subtree pull in the coursework tree.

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

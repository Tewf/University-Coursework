# Working on this project, two of us

The trunk is `main` on `Tewf/TSP`, private. Everything lands there, and it is
the only place both of us can see each other's work.

## We reach it from two different directions

That asymmetry is the one thing worth understanding before pushing anything.

**Yousra** clones the repository and works in it normally. The project is the
repository: `README.md`, `solution/` and `report/` sit at the root.

```bash
git clone git@github.com:Tewf/TSP.git
cd TSP
```

**Mohamed** has this folder as a *subtree* inside a larger private repository
of coursework, so the same files live under a long prefix and ordinary
`git push` would send the wrong thing. Two commands do the syncing, both run
from the root of the coursework repository:

```bash
PREFIX=Master/M1/S7/Programming/Project-TSPSolver

git subtree pull --prefix=$PREFIX tsp main -m "Merge the partner's work on the TSP solver"
git subtree push --prefix=$PREFIX tsp main
```

The net effect is identical from Yousra's side: commits arrive on `main` with
their messages and authors intact.

## Pull before you push — this is the rule that keeps it painless

A subtree push replays local history onto the remote, so it is refused
outright if the remote has moved ahead. Recovering means pulling, resolving,
and pushing again, which is a merge nobody enjoys doing at 2 a.m. before a
deadline.

So: **pull at the start of a session, push at the end of it, and keep the two
sides within a few commits of each other.** Long-lived divergence is what
makes subtree merges ugly; short ones are invisible.

Never force-push `main`. The subtree machinery cannot recover from a rewritten
remote history, and the other side's clone would have to be thrown away.

## Branches

`main` is the hand-in: what the teacher receives, as it is, at each deadline.
Nothing lands on it that is not meant for the jury: no note to each other,
no hash in the report, no half-done method. It always builds.

Everything else lives on one branch per person, `tewfik` and `yousra`, where
anything goes. `main` is merged into it when `main` moves, and a finished
piece is merged back into `main`. Yousra opens and pushes hers directly;
Mohamed pushes his by naming it in place of `main` in the subtree push.

## Commits

One commit is one subject: the thing you could title without an "and".
Subject line 72 characters or fewer, then a blank line, then **why** it
changed — the diff already shows what. The reasoning in the commits is the project's record; the logbook in
`report/` tells the same steps in dated entries without naming a commit,
since the jury reads `main` without the repository.

Never commit build output, generated tours or editor state. `.gitignore` at
this level covers the project's own output; `solution/.gitignore` covers the
CMake trees and `report/.gitignore` the LaTeX droppings.

## What is where

| Path | What it is |
|---|---|
| `solution/` | the C++ project: library in `src/`, programs in `apps/`, tests in `tests/` |
| `report/` | the logbook, one folder per entry — `make` builds `main.pdf` |
| `handout/` | the subject and the TSPLIB 95 format specification, each with a greppable `.txt` |
| `provided-files/` | what the course gave, as downloaded: the instances archive, the generator, the tour checker |
| `solution/TSP-instances/` | the provided instances, unpacked where the code reads them |
| `reference-machines.md` | the machines we measured on, and the limits the solver computes on each |
| `zip-midterm.sh` | packs the mid-term hand-in; [`zip-midterm.md`](zip-midterm.md) says what and how, and why the report leaves it out |

Open questions are issues on the repository rather than remarks in a commit,
so that the answer arrives somewhere both of us will find it.

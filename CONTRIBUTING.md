# Working on this project, two of us

The trunk is `main` on `Tewf/AlpesAdvisor`, private. `main` is the hand-in:
what is on it at the deadline is what we submit. Each of us works on a branch
named after ourselves (`tewfik`, and one for the partner) and merges into
`main` when a part runs.

## We reach it from two different directions

**The partner** clones the repository and works in it normally. The project
is the repository: `README.md`, `handout/` and `solution/` sit at the root.

```bash
git clone git@github.com:Tewf/AlpesAdvisor.git
cd AlpesAdvisor
git switch -c <your-name>       # once; then git switch <your-name>
```

**Mohamed** has this folder as a *subtree* of a larger private repository of
coursework, under the prefix `Master/M1/S7/Logic/Project`, so a plain
`git push` would send the wrong thing. His subtree syncs with his branch
`tewfik`. Two commands do it, from the root of that repository:

```bash
PREFIX=Master/M1/S7/Logic/Project

git subtree pull --prefix=$PREFIX alpes tewfik -m "Merge the Logic project's branch"
git subtree push --rejoin -m "Merge the split pushed to tewfik" --prefix=$PREFIX alpes tewfik
```

`--rejoin` records what was pushed; without it, the next pull merges from an
older point and every line changed since conflicts with its own older copy
(it happened on the TSP project, 24 October).

## Pull before you push

A subtree push is refused when the remote has moved ahead, and the recovery
is a merge. So pull at the start of a session, push at the end of it, and
keep the branches within a few commits of each other.

## Before merging into main

```bash
conda activate m1ai     # or any Python 3.10+ with `pip install clingo`
./check.sh
```

It runs every part with the statement's commands, on a copy of
`solution/alpes-advisor/`, and lists what is missing. `main` should never
gain a part that fails it. The extension at the defence is added to one of
our files, so one file per part, in the required tree, is not negotiable.

## Commits

One subject per commit, a subject line under 72 characters, then a blank line
and why it changed: the diff already says what.

# Working on this project, two of us

The trunk is `main` on `Tewf/AlpesAdvisor`, private. `main` is the hand-in:
what is on it at the deadline is what we submit. It is the only branch: we both
work on it, and `./check.sh` passes before anything is pushed.

## We reach it from two different directions

**Helena** clones the repository and works in it normally. The project
is the repository: `README.md`, `handout/` and `solution/` sit at the root.

```bash
git clone git@github.com:Tewf/AlpesAdvisor.git
cd AlpesAdvisor
```

**Mohamed** has this folder as a *subtree* of a larger private repository of
coursework, under the prefix `Master/M1/S7/Logic/Project`, so a plain
`git push` would send the wrong thing. His subtree syncs with
`main`. Two commands do it, from the root of that repository:

```bash
PREFIX=Master/M1/S7/Logic/Project

git subtree pull --squash --prefix=$PREFIX alpes main -m "Merge the Logic project's main"
git subtree push --rejoin --squash -m "Merge the split pushed to main" --prefix=$PREFIX alpes main
```

`--squash` brings the project in as one commit per sync rather than its whole
history: the larger repository publishes a public copy, and the project's early
commits hold lines that copy must not carry. Both commands need it; one plain
pull or rejoin brings that history back.

`--rejoin` records what was pushed; without it, the next pull merges from an
older point and every line changed since conflicts with its own older copy
(it happened on the TSP project, 24 October).

## Pull before you push

A subtree push is refused when the remote has moved ahead, and the recovery
is a merge. So pull at the start of a session, push at the end of it, and
push small commits often, so neither of us drifts far from the other.

## Before pushing

```bash
conda activate m1ai     # or any Python 3.10+ with `pip install clingo`
./check.sh
```

It runs every part with the statement's commands, on a copy of
`solution/alpes-advisor/`, and lists what is missing. `main` should never
gain a part that fails it. The extension at the defence is added to one of
our files, so one file per part, in the required tree, is not negotiable.

## Changing the hand-in

Edit `solution/alpes-advisor/`, never `submission/alpes-advisor/` directly:
`submission/pack.sh` deletes and rebuilds the submission tree from `solution/`,
so an edit made only in `submission/` is lost on the next run.

```bash
submission/pack.sh                              # rebuild the submission tree
cd submission && zip -r alpes-advisor.zip alpes-advisor
```

The two PDFs are printed from the HTML in `study/pdf-sources/`, not from the
Markdown. A change to `notebook.md` or `hand-proofs.md` goes into its HTML too,
then the PDF is printed again (`study/README.md` has the command). The notebook
PDF stays one page: the statement asks for exactly that.

Nothing in the hand-in carries a generated-by line or a note meant only for us.

## Commits

One subject per commit, a subject line under 72 characters, then a blank line
and why it changed: the diff already says what.

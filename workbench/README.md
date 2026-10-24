# workbench/: Mohamed's branch tooling

Tracked on `tewfik`, ignored on `main`: nothing here reaches the hand-in.
Because the folder is ignored, a new or changed file here is staged with
`git add -f workbench/<file>`.

## The branches

`main` is the hand-in. `tewfik` is `main` plus what is held back from it
(the heuristic's three files) plus this folder. `yousra` is Yousra's.

## On another machine

```bash
git clone git@github.com:Tewf/TSP.git && cd TSP && git switch tewfik
```

Work and commit as usual; keep the heuristic's changes in commits of their
own, since `sync-to-main.sh` refuses a commit that mixes held-back and
shared paths. Push `tewfik`, then:

```bash
bash workbench/sync-to-main.sh --dry-run   # what would be carried to main
bash workbench/sync-to-main.sh             # carry it, push main, record main in tewfik
```

To take `main`'s changes (Yousra's work): `git merge origin/main` in a clone;
in the coursework tree, from its root,
`git subtree pull --prefix=Master/M1/S7/Programming/Project-TSPSolver tsp main`.

## In the coursework tree

The same script, from the coursework root:
`bash Master/M1/S7/Programming/Project-TSPSolver/workbench/sync-to-main.sh`,
after `git subtree push --prefix=... tsp tewfik`. The remote is `tsp` there
and `origin` in a clone; the script finds either.

Generated with Claude Code (Anthropic) on 2026-10-18. DALIA D3, see the report.

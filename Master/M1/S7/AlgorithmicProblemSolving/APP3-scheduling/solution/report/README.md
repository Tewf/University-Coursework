# APP3 deliverable — LaTeX source

The fewest rooms for a day of courses with preparation times, in four pages:
team members, problem description, the proposed solution (the problem modelled
as a maximum flow, solved by Edmonds-Karp), the analysis (a minimum cut of the
same value proves the answer, shown on Instance 2), and a conclusion. Written
to be read on its own.

The APP is a group deliverable, signed by its five members: Alexandre CHOLAT,
Mohamed Ali Tewfik HAMLIL, Helena DARDHA, SHIBATA Isamu and MATSUDA Yu. The
eight-page single-author version it replaces is in the git history.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; the packages beyond a
base TeX Live are `algorithm2e`, `animate` (with `media9`, `ocgx2`, `zref`, `oberdiek`), `import`, `pgfplots` and `tcolorbox`.

## Layout

`main.tex` is a skeleton and holds no prose: it sets the title and pulls in one
folder per section with `\subimport`, in reading order. A section folder holds
its `section.tex` and the figures only that section cites. Shared setup —
packages, colours, TikZ styles, emphasis macros — lives once in `preamble.tex`.

```
main.tex  preamble.tex  Makefile
sections/01-team/          the five members, and where the code is
         02-problem/       inputs and output, the compatibility rule, the DAG, the room-slots
         03-solutions/     the model as a flow, Edmonds-Karp (Algorithm 1) and its cost
         04-analysis/      the minimum cut as the proof; Edmonds-Karp stepped in the residual graph of Instance 2 (animate)
         05-conclusion/    the answer again, standing alone
```

## Where the numbers come from

The answers on the three instances are checked by `python tests.py` in
[../implementation/](../implementation/).

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

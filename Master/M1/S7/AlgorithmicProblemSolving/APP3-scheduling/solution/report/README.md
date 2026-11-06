# APP3 deliverable — LaTeX source

The fewest rooms for a day of courses with preparation times, in five pages
under the five headings the course asks for: team members, problem
description, proposed solutions, algorithm analysis, discussion; then a
conclusion that stands alone. Written to be read on its own.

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
         03-solutions/     the model as a flow, Edmonds-Karp (Algorithm 1); first fit, Algorithm 2
         04-analysis/      Edmonds-Karp stepped in the residual graph of Instance 2 (animate), costs, the bad day for first fit
         05-discussion/    what was tried and dropped, what the results say, limits
         06-conclusion/    the answer again, standing alone
```

## Where the numbers come from

Every measurement is produced by the Python in [../implementation/](../implementation/) —
`python benchmark.py` — and every claim it makes about correctness by
`python tests.py`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

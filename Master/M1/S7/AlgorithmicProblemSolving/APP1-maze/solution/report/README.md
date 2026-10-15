# APP1 deliverable — LaTeX source

Random maze generation by recursive division, the binary tree it leaves behind,
and the way back to the exit: a lowest-common-ancestor descent on that tree,
with A* on the graph as the other lead. Nine pages with figures, under eight of
text. Five authors.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; the packages beyond a
base TeX Live are `algorithm2e`, `import`, `pgfplots` and `tcolorbox`.

## Layout

`main.tex` is a skeleton and holds no prose: it sets the title and pulls in one
folder per section with `\subimport`, in reading order. A section folder holds
its `section.tex` and the figures only that section cites, so a figure is
`\input` by bare name from the file that uses it and moving a section moves its
pictures with it. Shared setup — packages, colours, TikZ styles, emphasis
macros — lives once in `preamble.tex`.

```
main.tex  preamble.tex  references.bib  Makefile
sections/01-problem/        the problem, its model as a graph and as a tree, the plan
         02-binary/         recursive division, the tree, the LCA route, worst and average case
         03-graph-astar/    the graph, A*, measured against the tree, A* converging to the tree
         04-conclusion/     conclusion and discussion
```

## Where the numbers come from

Every measurement is produced by the C in [../implementation/c/](../implementation/c/) —
`make benchmark && ./benchmark 200` — and every claim it makes about
correctness by `make test`.

## Source material

The subject is by Nguyen Kim Thang and Enikő Kevi (UGA) and is **not
redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays with
the work on the private side, in `../../handout/`.

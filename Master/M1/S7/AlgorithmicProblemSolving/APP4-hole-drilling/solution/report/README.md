# APP4 deliverable — LaTeX source

Ordering the holes of a circuit board, in the order the practical asks for it:
the drilling order as a closed tour in the plane, the order in use shown to
have no constant factor, the nearest-hole rule shown not optimal, the minimum
spanning tree by Prim with the cut property, the double-tree order and its
proof as a 2-approximation, Christofides' matching for a factor 3/2, and the
four orders measured. Eight pages, one author (Mohamed Ali Tewfik Hamlil),
written to be read on its own.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; the packages beyond a
base TeX Live are `algorithm2e`, `import` and `tcolorbox`.

## Layout

`main.tex` is a skeleton and holds no prose: it sets the title and pulls in one
folder per section with `\subimport`, in reading order. A section folder holds
its `section.tex` and the figures only that section cites (section 6 reuses the
seven-hole macros section 5 defines). Shared setup — packages, colours, TikZ
styles, theorem environments, notation macros — lives once in `preamble.tex`.

```
main.tex  preamble.tex  Makefile
sections/01-problem/        the tour, its length, the metric, why every order cannot be tried, the plan
         02-current-order/  the row order and the two-column family: no constant factor
         03-greedy/         the nearest-hole rule and the doubling column: not optimal
         04-spanning-tree/  the MST, Prim on the complete graph, the cut property and its proof
         05-double-tree/    the walk and its shortcut, the two lemmas, the factor 2
         06-below-two/      Christofides: odd holes, the matching, the factor 3/2 in outline
         07-comparison/     the two measured tables and the conclusion
```

## Where the numbers come from

Every measurement is produced by the Python in [../implementation/](../implementation/) —
`python benchmark.py` — and every claim it makes about correctness by
`python tests.py`.

## Source material

The subject is by Nguyen Kim Thang and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

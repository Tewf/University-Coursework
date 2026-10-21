# APP3 deliverable — LaTeX source

The fewest rooms for a day of courses with preparation times, in the order
the work was done: the compatibility relation and why it is a directed acyclic
graph, the reduction to a minimum path cover and then to a maximum flow with
its two-way proof, why capacities replace one node per room-slot, the
first-fit heuristic as an approximation algorithm with its lower bound and the
family that defeats it, a measured comparison, and the complexities. Written
to be read on its own.

The APP is a group deliverable; this copy is signed by one author because the
group's other members are not recorded here.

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
its `section.tex` and the figures only that section cites. Shared setup —
packages, colours, TikZ styles, emphasis macros — lives once in `preamble.tex`.

```
main.tex  preamble.tex  Makefile
sections/01-problem/       the statement, the compatibility rule, the DAG, the room-slots
         02-reduction/     path cover, bipartite matching, maximum flow, the two-way proof
         03-capacities/    why slots of one course are interchangeable, the small network
         04-greedy/        first fit, the peak lower bound, exactness without preparation, the bad family
         05-comparison/    exact against greedy and bound, measured
         06-complexity/    the costs of every method
         07-conclusion/    what stands, what was not done
```

## Where the numbers come from

Every measurement is produced by the Python in [../implementation/](../implementation/) —
`python benchmark.py` — and every claim it makes about correctness by
`python tests.py`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

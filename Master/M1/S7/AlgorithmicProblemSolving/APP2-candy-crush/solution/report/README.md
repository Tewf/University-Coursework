# APP2 deliverable — LaTeX source

Selling the most of a candy stick, in the order the group worked it out: the
problem and its prefix balance, the Bellman equation filled as a Θ(N²) table,
the same equation as a recursion that makes exactly 2^N calls, the greedy rule
(wrong, but a proven ½-approximation), a measured comparison, and the
complexity proofs. Six pages, five authors, written to be read on its own.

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
sections/01-problem/             the statement, the prefix-balance walk, 2^(N-1) cuttings, the plan
         02-dynamic-programming/ the Bellman equation on prefixes, the table, the cuts, the proof
         03-recursion/           the plain recursion's 2^N calls, measured, and memoization
         04-greedy/              the first attempt, its counter-examples, the ½ bound
         05-comparison/          every approach side by side, measured
         06-complexity/          the proofs of the complexities and the Ω(N) lower bound
         07-conclusion/          the linear improvement, and what did not work
```

## Where the numbers come from

Every measurement is produced by the Python in [../implementation/](../implementation/) —
`python benchmark.py` — and every claim it makes about correctness by
`python tests.py`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

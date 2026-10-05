# APP2 deliverable — LaTeX source

Five exact algorithms for selling the most of a candy stick: an interval DP in
Θ(N³), two Θ(N²) formulations (last sold block, and a Bellman state graph), and
each of the two brought down to Θ(N) with a running maximum on the prefix-balance
walk. Bellman equation, pseudocode, optimality proof and complexity for each.
Twelve pages.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; the packages beyond a
base TeX Live are `algorithms`, `algorithmicx`, `import` and `needspace`.

## Layout

`main.tex` is a skeleton and holds no prose: it sets the title and pulls in one
folder per section with `\subimport`, in reading order. Shared setup —
packages, theorem environments, notation macros — lives once in
`preamble.tex`. Every method section leans on the definitions and lemmas of
`00-problem`.

```
main.tex  preamble.tex  Makefile
sections/00-problem/          the statement, notation, the structural lemmas, why not greedy
         01-cubic-interval/   Method 1: interval DP on (l, r), Θ(N³)
         02-prefix-dp/        Method 2: where the last sold block starts, Θ(N²)
         03-bellman-counter/  Method 3: state graph, table V[i][c], Θ(N²)
         04-linear-prefix/    Method 4: Method 2 in Θ(N)
         05-linear-bellman/   Method 5: Method 3 in Θ(N)
         06-summary/          the five methods side by side
```

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../handout/`.

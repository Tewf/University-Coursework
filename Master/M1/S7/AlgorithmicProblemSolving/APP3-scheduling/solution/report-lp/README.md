# APP3 deliverable, with the linear program — LaTeX source

The report of [../report/](../report/) with one more section at the end: the
problem written as a linear program, why that program is the maximum flow,
and why the minimum cut that proves the answer is its dual. Five pages.

Sections 1 to 4 and the preamble are read from `../report/` with
`\subimport`, so each exists once and a fix there reaches both reports. Only
two sections live here:

```
main.tex  Makefile
sections/05-linear-program/   the LP, the LP as the network, the dual as the cut; the LP table of Instance 2
         06-conclusion/       the answer again, with both approaches
```

## Building it

```bash
make          # -> main.pdf
make clean
```

The LP and its dual on Instance 2 (13 and 13, the dual at u1 = u2 = 1) were
checked with `scipy.optimize.linprog`.

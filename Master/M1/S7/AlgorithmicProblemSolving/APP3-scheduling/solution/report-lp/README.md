# APP3 deliverable, with the linear program — LaTeX source

The report of [../report/](../report/) with one more section at the end: the
problem written as a linear program that counts the rooms opened at each
course (as staff scheduling counts employees on the day they start), how one
substitution turns it into the maximum flow, and why its dual is the minimum
cut that proves the answer.

Sections 1 to 4 and the preamble are read from `../report/` with
`\subimport`, so each exists once and a fix there reaches both reports. Only
two sections live here:

```
main.tex  Makefile
sections/05-linear-program/   the rooms-opened LP, its substitution into the flow, the dual as the cut; the LP table of Instance 2
         06-conclusion/       the answer again, with both approaches
```

## Building it

```bash
make          # -> main.pdf
make clean
```

The LP and its dual were checked with `scipy.optimize.linprog` on the three
instances: 3, 22 and 2 both ways; on Instance 2 the primal opens
x = (10, 3, 2, 7) and the dual is p = (1, 1, 1, 1), q = (1, 1, 0, 0).

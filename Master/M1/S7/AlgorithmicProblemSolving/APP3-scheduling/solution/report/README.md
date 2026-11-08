# APP3 deliverable — LaTeX source

One source, two reports, both under the course's headings (team members,
problem description, proposed solution, algorithm analysis, discussion) and a
conclusion:

| PDF | Built from | Holds |
|---|---|---|
| `main.pdf`, 4 pages | `main.tex` | the problem modelled as a maximum flow, Edmonds-Karp, and the minimum cut that proves the answer |
| `main-lp.pdf`, 7 pages | `main-lp.tex`, which sets `\withlp` and reads `main.tex` | the same, then the linear program of rooms opened, its substitution into the flow, and its dual as the cut |

The APP is a group deliverable, signed by its five members, named once under
Team members.

## Building it

```bash
make          # -> main.pdf and main-lp.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; the packages beyond a
base TeX Live are `algorithm2e`, `animate` (with `media9`, `ocgx2`, `zref`,
`oberdiek`), `import`, `needspace`, `pgfplots`, `placeins` and `tcolorbox`.

## Layout

`main.tex` holds no prose beyond the title and the abstract: it pulls in one
folder per section with `\subimport`, and a sentence or a section that only
the LP report has is wrapped in `\iflp`. A section folder holds its
`section.tex` and the figures only that section cites. Shared setup lives once
in `preamble.tex`. `checks/judgments.toml` holds the answers to the
standard's judgment questions on this folder.

```
main.tex  main-lp.tex  preamble.tex  Makefile
sections/
  01-team/
    the five members
  02-problem/
    inputs and output, the compatibility rule and graph,
    the room-slots
  03-solutions/
    the model as a flow, Edmonds-Karp and its cost
  04-analysis/
    the minimum cut as the proof; Edmonds-Karp stepped in
    the residual graph of Instance 2
  05-discussion/
    how we reached the model, and the ideas we dropped
  06-linear-program/
    main-lp.pdf only: the rooms-opened LP, the flow it
    becomes, its dual as the cut, max flow as a case of LP
  07-conclusion/
    the method again, standing alone
```

## Where the numbers come from

The answers on the three instances are checked by `python tests.py` in
[../implementation/](../implementation/). The LP and its dual were solved with
`scipy.optimize.linprog`, and give 3, 22 and 2 both ways. On Instance 2 the
primal opens x = (10, 3, 2, 7); the dual is p = (1, 1, 1, 1), q = (1, 1, 0, 0).

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA) and is
**not redistributed here**: see [NOTICE](../../../../../../../NOTICE). It stays
with the work on the private side, in `../../handout/`.

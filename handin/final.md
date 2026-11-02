# The final submission, 15 November 2026

> The methods exist and the evaluation is run (2026-11-02); the packing is still to do.

## What the submission wants

The final version of the code and a report detailing the features of the
project (handout, section 3). The defense follows on 23 November.

## Making the archive

```bash
bash handin/pack.sh final tsp/main
```

`TSPsolver-final.zip`, built and tested the same way as the mid-term one.
`report/main.pdf` must be committed at the packed ref, rebuilt from the
sources that are handed in: the script refuses otherwise.

## What goes in, beyond the mid-term archive

| Added | Why |
|---|---|
| `report/main.pdf` | the report, as the handout asks; the PDF only, not the LaTeX |
| `solution/README.md` and the `README.md` of each folder handed in | they document the code, so the report points to them instead of repeating them |
| `features/`, with the `README.md` of each of its folders | the extras beyond the subject, apart from `solution/`: the visualization page; nothing in it is compiled |
| the six methods, Held-Karp and our heuristic among them, with their tests, and `TSPevaluate` | they are the features |
| `evaluation/`, with its instances and results, and `reference-machines.md` | section 4 of the report is computed from them, so every figure can be reproduced from the archive |

Still out: the presets (the build does not read them),
`handout/` and `provided-files/` (the teacher's own), the provided instances
(the teacher has them).

Before packing, each README handed in must name only what the archive holds.
Two do not yet: `solution/README.md` names the presets, the provided
instances, the build folders and `../report/`; `cmake/README.md` names the
presets.

The page's READMEs in `features/` name `solution/TSP-instances/` for their
checks, and the archive leaves the instances out: before packing, they must
say that the teacher has them in the provided archive.

Before packing, fix the report's live values: replace "Draft of \today" in
`report/main.tex` by the hand-in date, and rewrite the abstract's three
points for the final state.

Before packing, remove `scrub.pattern` from the clone's git config: the
heuristic is handed in at this stage, and the pattern would refuse it.

Generated with Claude Code (Anthropic) on 2026-10-18, 2026-10-24 and 2026-11-02. DALIA D3, see the report.

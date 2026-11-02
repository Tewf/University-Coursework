# The final submission, 15 November 2026

> Ready to pack (2026-11-02): the methods, the evaluation and the report are done.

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
| `decisions/`, the design choices with the options that lost | the design is graded, and its reasons are documented there |
| `evaluation/`, with its instances and results, and `reference-machines.md` | section 4 of the report is computed from them, so every figure can be reproduced from the archive |

Still out: the presets (the build does not read them),
`handout/` and `provided-files/` (the teacher's own), the provided instances
(the teacher has them).

The archive's root `README.md` is [`archive-README.md`](archive-README.md), renamed by `pack.sh`: it says
what the archive holds, how to build and run, and how to put back the provided files it leaves out. Each README
handed in names what the archive leaves out in one line, and points there.

`pack.sh final` also leaves the archive unpacked beside it, in `TSPsolver-final/`: the folder handed in.

Before packing, `scrub.pattern` (git config) must match nothing in the archive: it holds back the dropped

Generated with Claude Code (Anthropic) on 2026-10-18, 2026-10-24 and 2026-11-02. DALIA D3, see the report.

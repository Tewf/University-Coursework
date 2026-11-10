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
The report is handed in apart, as its own PDF: `report/main.pdf`, rebuilt from
its committed sources.

## What goes in, beyond the mid-term archive: what a reader needs to use the code, nothing else (decision 0006)

| Added | Why |
|---|---|
| `solution/README.md` and the `README.md` of each folder handed in | they document the code, so the report points to them instead of repeating them |
| `features/`, with the `README.md` of each of its folders | the extras beyond the subject, apart from `solution/`: the visualization page; nothing in it is compiled |
| the six methods, Held-Karp and our heuristic among them, with their tests, and `TSPevaluate` | they are the features |

Still out: the report (handed in apart), `decisions/`, `evaluation/` and `reference-machines.md` (they explain and measure the code, and using it needs none of them), the presets (the build does not read them),
`handout/` and `provided-files/` (the teacher's own), the provided instances
(the teacher has them).

The archive's root `README.md` is [`archive-README.md`](archive-README.md), renamed by `pack.sh`: it says
what the archive holds, how to build and run, and how to put back the provided files it leaves out. Each README
handed in names what the archive leaves out in one line, and points there.

`pack.sh final` also leaves the archive unpacked beside it, in `TSPsolver-final/`: the folder handed in.

Before packing, `scrub.pattern` (git config) must match nothing in the archive: it holds back the dropped

Generated with Claude Code (Anthropic) on 2026-10-18, 2026-10-24, 2026-11-02 and 2026-11-10. DALIA D3, see the report.

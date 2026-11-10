# 0006: The archive holds what using the code needs

**Decision:** the final zip holds the code, the READMEs that tell how to build, run and read it, and `features/`; the report is handed in apart, and `decisions/`, `evaluation/` and `reference-machines.md` stay in the repository.

**Status:** accepted, 2026-11-10, by Mohamed. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** no proposal.

## Context

Until now the final archive held everything the report leans on: the report itself, the design records, the evaluation's
instances, scripts and results, and the machine the times were measured on. Who opens the zip, the teacher or a later user,
opens it to build, run and test the solver. The report reaches the teacher as a PDF of its own.

## Decision

The archive holds what `bash build-TSPsolver.sh` reads, the tests, the README of each folder handed in, a root README, and
`features/`. The visualization page stays in it: it is a way to use what the solver writes, and the teacher agreed to receive
it ([0002](0002-the-visualization-page-is-a-handed-in-extra.md)). `TSPevaluate` stays too, in `solution/apps/`, so anyone can
still run an evaluation.

## Options

| Option | Consequences | Outcome |
|---|---|---|
| the code, its READMEs and `features/` | nothing in the zip but what using the code needs; the report's figures cannot be remade from the zip alone | chosen |
| everything, the report and the evaluation included, as packed on 2026-11-02 | every figure reproducible from the zip; 72 files of data and five records a user of the code never opens | rejected: noise for whoever uses the code |
| the code and its READMEs only | the smallest zip; the page the teacher agreed to receive is gone | rejected: the page is used at the defence and was agreed |
| the code with the evaluation, without the page | the figures reproducible; the extra the teacher agreed to dropped instead of the data | rejected |

## Consequences

- Good: the zip opens on what it is for, the solver, and every README in it links only to what it holds.
- Bad: the report's figures can no longer be remade from the zip alone; they are in the repository, with `evaluation/`.
- Bad: the report says the archive holds `decisions/`, `evaluation/` and the report itself; those lines must be rewritten by us.
- To keep it true: `handin/pack.sh` packs exactly this list, and a README handed in names no file the zip does not hold.

## See also

[decisions/](README.md); [handin/final.md](../handin/final.md); [0002](0002-the-visualization-page-is-a-handed-in-extra.md).

Generated with Claude Code (Anthropic) on 2026-11-10. DALIA D3, see the report.

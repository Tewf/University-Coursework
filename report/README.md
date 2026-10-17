# Project report, LaTeX source

The report the handout asks for (section 3.2): a chronological documentation of the project gathered from the git history, then the features, the design and the performance evaluation, and finally the declaration of AI use. Only the chronology and the AI declaration are written at the mid-term state; the three other sections are in place and empty until the final submission.

## The git history is the record; this gathers it

Commits are the fine-grained log. One commit is one subject, its subject line
says what changed and its body says **why**, since the diff already shows the
what. Each bubble of the chronology names the commits it stands on, so document and history
can be checked against each other. Anything with no commit behind it did not
happen, and where the two disagree the history wins.

This document adds only what a commit message has no room for: the
measurements behind a choice, and the questions that were still open when it
was made.

**Left out on purpose:** `zip-midterm.sh`, `zip-midterm.md` and the commits
that touch them. Packing the hand-in is not work on the solver; see
[`../zip-midterm.md`](../zip-midterm.md).

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; beyond a base TeX
Live, the packages used are `algorithm2e`, `float`, `import`, `pgfplots`,
`tcolorbox`, `tikz` and `listings`.

## Layout

`main.tex` holds no prose: it sets the title and pulls in one folder per section with `\subimport`, in the order the handout lists them. Shared setup, packages, colours, the callout boxes, the timeline styles and the notation, lives once in `preamble.tex`.

```
main.tex  preamble.tex  references.bib  Makefile
sections/01-chronology/   the git history as three timeline rows (timeline.tex), one subsection per bubble;
                          how we work, challenges, reflections, tools and libraries
         02-features/     the implemented features                      [empty until the final submission]
         03-design/       the design choices and the code structure     [empty until the final submission]
         04-evaluation/   the performance evaluation                    [empty until the final submission]
         05-ai-use/       the declaration of AI use, per component, on the DALIA scale
```

## Conventions inside the sections

Each bubble of the chronology carries its date and the short hashes of the commits it stands on, so the document and the history can be checked against each other. Lists of ideas are written inline, or as a numbered or bulleted list when longer than a line, never with dashes. One callout is used, and no other emphasis:

- **decision** (green): a choice made and acted on, that a later paragraph can point back to.

## Declared use of AI

Declared on the [DALIA scale](https://daliascale.org/) v1.0, per component, as the handout permits; the full statement is `sections/05-ai-use/`.

| Component | Level | |
|---|---|---|
| `solution/` (the solver) | **D2** AI-augmented | the ideas, the design and the final call are ours; the AI wrote named elements, and every file says which tool, on which dates |
| `report/` (this report) | **D3** guided creation | the outline, the sections and what each rests on are ours; the AI turned it into LaTeX and we edited the result against the history |

## Where the numbers come from

Every measurement quoted is reproducible from [`../solution/`](../solution/) and the instances in `../solution/TSP-instances/`; the build and test state quoted in the chronology was verified on 13 October 2026 with `bash build-TSPsolver.sh` and `./build/tests`. The optima the report compares against are the published TSPLIB optimal tours, which are cited and not claimed.

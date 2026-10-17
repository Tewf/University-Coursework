# Project report, LaTeX source

The report the handout asks for (section 3.2): a chronological documentation of the project in dated entries, then the features, the design and the performance evaluation, and finally the declaration of AI use. Only the chronology and the AI declaration are written at the mid-term state; the three other sections are in place and empty until the final submission.

## Dated entries that read without the repository

Each entry of the chronology is dated and tells the idea behind a step, the
challenge it met and where the result is in the code, plus what a change
alone cannot say: the measurements behind a choice and the questions still
open when it was made. No hash and no branch name appears: `main` is handed
to the teacher as it is, and the jury reads the report without the
repository.

**The hand-in is described, not the packing:** the mid-term entry says what
the archive holds; `zip-midterm.sh` and `zip-midterm.md` are tooling and not
steps of the chronology; see [`../zip-midterm.md`](../zip-midterm.md).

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
sections/01-chronology/   the project as three timeline rows (timeline.tex), one subsection per bubble;
                          how we work, challenges, reflections, tools and libraries
         02-features/     the implemented features                      [empty until the final submission]
         03-design/       the design choices and the code structure     [empty until the final submission]
         04-evaluation/   the performance evaluation                    [empty until the final submission]
         05-ai-use/       the declaration of AI use, per component, on the DALIA scale
```

## Conventions inside the sections

Each bubble of the chronology carries its date. Lists of ideas are written inline, or as a numbered or bulleted list when longer than a line, never with dashes. One callout is used; the only other emphasis is a bold lead-in to a paragraph:

- **decision** (green): a choice made and acted on, that a later paragraph can point back to.

## Declared use of AI

Declared on the [DALIA scale](https://daliascale.org/) v1.0, per component, as the scale allows; the full statement is `sections/05-ai-use/`.

| Component | Level | |
|---|---|---|
| `solution/` (the solver) | **D2** AI-augmented | the ideas, the design and the final call are ours; the AI wrote named elements, and every file says which tool, on which dates |
| `report/` (this report) | **D3** guided creation | the outline, the sections and what each rests on are ours; the AI turned it into LaTeX and we edited the result against what was actually done |

## Where the numbers come from

Every measurement quoted is reproducible from [`../solution/`](../solution/) and the instances in `../solution/TSP-instances/`; the build and test state quoted in the chronology was verified on 13 October 2026 with `bash build-TSPsolver.sh` and `./build/tests`. The optima the report compares against are the published TSPLIB optimal tours, which are cited and not claimed.

# Project report, LaTeX source

The report the handout asks for (section 3.2): an introduction, then its four parts in its order, the chronological documentation with the use of AI tools, the features, the design and the structure of the code, the performance evaluation, and a conclusion. The mid-term checkpoint is handed in; every part is written, from the run of 2 November, and the report is due on 15 November.

## Dated entries that read without the repository

Each entry of the chronology is dated and tells the idea behind a step, the
challenge it met and where the result is in the code. It adds what a change
alone cannot say: the measurements behind a choice and the questions still
open when it was made. No hash and no branch name appears: `main` is handed
to the teacher as it is, and the teacher reads the report without the
repository.

**The hand-in is described, not the packing:** section 3 lists what the
archive holds; `handin/` is tooling and not a step of the chronology.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; beyond a base TeX
Live, the packages used are `algorithm2e`, `changepage`, `float`, `import`,
`listings`, `natbib`, `needspace`, `pgfplots`, `ragged2e`, `setspace`, `tcolorbox` and
`tikz`.

## Layout

`main.tex` holds no prose but the title and the abstract: it pulls in `preamble.tex`, then one folder per section with `\subimport`. The order is that of the academic-report shape of [reader-ergonomics-academic](https://github.com/Tewf/reader-ergonomics-academic/blob/master/shapes/academic-report.md), kind PR: the introduction, the handout's four parts in its own order (section 3.2), then the conclusion.

- No contributions part, since we do not split the work between us.
- The use of AI tools is the last part of the chronology, where the handout lists it.
- One file has one role, and no file passes about eighty statements.

| File | Role |
|---|---|
| `main.tex`, `references.bib`, `Makefile` | the entry file, the bibliography and the build, described above |
| `preamble.tex` | the packages, the page, the palette, the emphasis devices, the entry skeleton, the list of decisions |
| `sections/00-introduction/` | the problem defined, the objectives with their tests, the plan |
| `sections/01-chronology/section.tex` | the opening, how to read an entry, how we work as a team, then one \input per row, the look-back, the AI use and the assessment |
| `sections/01-chronology/timeline-styles.tex` | the TikZ styles of the figure, and each row's title, written once |
| `sections/01-chronology/timeline.tex` | the figure: three rows, one bubble per subsection |
| `sections/01-chronology/row1-reader.tex` | 14 to 28 September: the plan, the skeleton, the distance question |
| `sections/01-chronology/row2-chain.tex` | 4 to 18 October: from instance file to tour file, the mid-term |
| `sections/01-chronology/row3-final.tex` | 18 October to 23 November: the feedback, the methods, the evaluation |
| `sections/01-chronology/looking-back.tex` | after row 2: challenges, reflections, tools and libraries |
| `sections/01-chronology/ai-use/` | the declaration of AI use, per component, on the DALIA scale |
| `sections/01-chronology/ai-use/section.tex` | the handout's three demands, the levels, then one \input per part |
| `sections/01-chronology/ai-use/who-writes-what.tex` | each part of the code, who writes it, what the AI does to it |
| `sections/01-chronology/ai-use/outside-reader-pass.tex` | the pass, where it is used, what it changes in the design |
| `sections/01-chronology/ai-use/figure-outside-reader-pass.tex` | its four steps, ours and the AI's |
| `sections/01-chronology/ai-use/final-call.tex` | the three checks before anything the AI touched lands |
| `sections/01-chronology/ai-use/instructions.tex` | the instruction files and the public conventions the AI works from |
| `sections/01-chronology/ai-use/this-report.tex` | how the report itself is written, and its level |
| `sections/01-chronology/assessment.tex` | last: the project against the assessment criteria |
| `sections/02-features/` | the subject's features, the six methods with a worked example, the extras |
| `sections/03-design/` | what is handed in (production) and the repository behind it (development) |
| `sections/03-design/figure-graph-storages.tex` | the Graph hierarchy, and the two storages the reader returns |
| `sections/03-design/figure-header-first.tex` | the three steps from the goal down to the lines |
| `sections/04-evaluation/` | the evaluation: gaps, times, tours, then the discussion; its data from ../evaluation/results/ |
| `sections/05-conclusion/` | the conclusion, standing alone |


A row of the figure is a file and a subsection of the chronology, each bubble
an entry under it, so a reader of the figure knows which file to open. The
look-back sits between rows 2 and 3; the AI use, then the assessment, close the section.

## Conventions inside the sections

Every entry of the chronology has the four parts the section's opening lists:
`\entrydate`, the step, a `decision` box when one was taken, and
`\wheretoseeit`. Anything enumerated or explained in parts is a list, numbered
when the order matters, or a tree when it is a layout; never a sentence of
commas. No block of prose runs past three lines.

Emphasis is bold, never italic. One callout is used, and a colour has one
meaning:

- **decision** (green): a choice made and acted on, that a later paragraph can point back to;
- **deadline** (purple, in the timeline only): a deadline of the handout.

A `decision` box also enters the list of decisions that section 3 prints, as
a table of contents does: write a decision's title once, in its box.

A line of prose holds about 72 characters, left-aligned, at one and a half
lines; figures, tables and code take the wide column (`\widebox`, `wide`).

## Declared use of AI

Declared on the [DALIA scale](https://daliascale.org/) v1.0, per component, as the scale allows; the full statement is `sections/01-chronology/ai-use/`.

| Component | Level | |
|---|---|---|
| `solution/` (the solver) and the build script | **D2** AI-augmented | the definitions, the headers and the code are ours; the AI rewrites the comments for an outside reader, corrects the code, and put the steps of Held-Karp's and our heuristic's headers into C++; those files say "AI-assisted" in their dated line |
| what the AI generates whole | **D3** guided creation | the bodies of the trivial method and the three baselines, the tests, the code of the new features (graph export, method descriptions, evaluation) and every Markdown page, written by the AI from our text; those files say "Generated" in their dated line |
| `report/` (this report) | **D3** guided creation | the template, the content, the prompts and some paragraphs are ours; the AI writes most of the text from that material, and we read every section back and change what does not match. The scale's questionnaire returned D2, but it treats a text as either the human's or the AI's; the part "This report" of the AI use says why D3 |

## Where the numbers come from

Every measurement quoted is reproducible from [`../solution/`](../solution/), the provided instances and [`../evaluation/`](../evaluation/README.md); section 4 is computed by `evaluation/run.sh` and `evaluation/summarise.py`, from the run of 2 November 2026. The optima the report compares against are the published TSPLIB optimal tours, which are cited and not claimed.

Generated with Claude Code (Anthropic) from 2026-09-21 to 2026-11-02. DALIA D3, see the report.

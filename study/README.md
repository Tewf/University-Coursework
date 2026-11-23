# Study aids for Alpes Advisor

Outside the hand-in tree on purpose: the statement fixes `solution/alpes-advisor/`, and
nothing here is submitted. These files serve the two graded parts that use the code, the
quiz (notebook and code allowed) and the 20-minute extension.

| File | What it does |
|---|---|
| `answers.sh` | reruns every number of the notebook, on both instances, from one command |
| `answers.pl` | the Prolog half of it, also the checks of Q1.1 |
| `extensions/drills.pl` | seven Prolog extensions (D1 to D7), solved, with a run that prints their results |
| `extensions/drills.lp`, `drills_quality.lp` | three ASP extensions (D8 to D10): a minimum altitude, a step in Savoie, one more inconsistency |
| `pdf-sources/` | the HTML the notebook and hand-proofs PDFs are printed from |

```bash
conda activate m1ai
study/answers.sh                     # from the Project folder; about 20 s
cd solution/alpes-advisor && swipl data/small/facts.pl prolog/rules.pl ../../study/extensions/drills.pl
```

The two PDFs, `notebook/notebook.pdf` (one page, as the statement requires) and
`resolution/hand-proofs.pdf`, are printed from the HTML in `pdf-sources/`. The HTML
holds the same text as `notebook.md` and `hand-proofs.md`, so a change to either
Markdown file must be copied into its HTML by hand. To print, from the Project folder:

```bash
chrome --headless=new --no-pdf-header-footer \
  --print-to-pdf=solution/alpes-advisor/notebook/notebook.pdf study/pdf-sources/notebook.html
chrome --headless=new --no-pdf-header-footer \
  --print-to-pdf=solution/alpes-advisor/resolution/hand-proofs.pdf study/pdf-sources/hand-proofs.html
submission/pack.sh       # rebuilds submission/alpes-advisor/ with them
```

`chrome` is Chrome or Edge (`msedge`); on Windows, give the full path to the executable
and a `file:///` URL for the HTML.

Example, the first lines `answers.sh` prints:

```
summits_in_department(haute_savoie): [aiguille_croche,arete_de_tricot,montagne_d_anterne,tete_de_la_cicle]
high_resorts(1500): [flaine,les_saisies]
Q3.2 findall: 16-[...]   Q3.2 setof: 8-[...]   Q3.2 count: 16
```

Traps the runs found, worth knowing before the quiz:
- `#project` changes nothing unless clingo gets `--project`: medium, k = 3 gives 185
  optimal answer sets for 5 distinct stays.
- `swipl file.pl -g goal` ignores the goal: options go before the first file.
- `region_of/2` (D7) answers 10 times for 6 summits: a summit in two communes reaches
  the region twice. `distinct/2` or `setof/3` when the quiz asks "how many".

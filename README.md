# Acquire, clean and mine: films released 2018-2023 on TMDB

Mohamed Ali Tewfik Hamlil and Yousra Amachat, M1 AI, Data Acquisition, Processing and Mining for AI.

One row is one film. We pull each year's 10 000 most popular films from TMDB's `/discover/movie`, clean them,
and mine how the genre mix differs between the pre-, mid- and post-pandemic eras (2018-19, 2020-21, 2022-23).
The scope is registered and does not change.

## What each milestone sends

The list is [submissions/manifest.toml](submissions/manifest.toml); `python submissions/pack.py M<n>` builds the
archive from it, and refuses the data, `.env`, an API key, or a notebook not run top to bottom.

| Milestone | Due | Sent on Moodle | State |
|---|---|---|---|
| M0, pass/fail | before the week 3 lab | the registration form: names, source, scope, accounts | done: the scope is registered |
| M1, pass/fail | before the week 4 lab | `M1_acquisition/`: `acquire_movies.py`, `acquisition_log.json`, `shapes.txt` | `M1_acquisition/as_handed_in/` holds the files of the M1 archive |
| M2, pass/fail | before the week 6 lab | `data_card.md`, `M2_exploration/exploration_notebook.ipynb`; Labs 5 and 6 add `findings.md` | the two files pass the checks; `findings.md` missing (#16); whether M2 was sent is not recorded |
| M3, /20 | defence in the week 8 lab, files one week later | `M3_pipeline/pipeline_notebook.ipynb`, `M3_report/report.pdf`, `data_card.md`, and `M1_acquisition/acquire_movies.py` | the notebook and the card pass; report missing (#13); defence: `M3_defence/` (#14) |

A missing M0, M1 or M2 costs one point of the final mark. Submission is by 20:00 the day before the lab.

## Layout

Every folder is named by the milestone it serves; what serves several sits at the root.

```
M1_acquisition/
  acquire_movies.py            the pull: films, genre names, release counts; cached, logged
  acquisition_log.json         what was asked, when, and what came back
  shapes.txt                   the shape of each Parquet file
  as_handed_in/                the M1 archive's files, unchanged
M2_exploration/
  exploration_notebook.ipynb   the EDA notebook
M3_pipeline/
  pipeline_notebook.ipynb      raw Parquet to results: cleaning, DuckDB, itemsets, k-means, the survival control
  results/tables/              the CSV tables the notebook writes
  results/figures/             the PNG figures it writes
M3_report/                     the 3 to 5 page report (to write, #13)
M3_defence/
  defence_slides.ipynb         the 5-minute deck, one course step per slide; exported to .slides.html and .pdf
  defence_script.pdf           each slide beside its speaker's words, to print (also .html and .md)
  defence_questions.md         the likely questions, with their answers and backup slides
  workflow.dot                 the course-pipeline figure, drawn by Graphviz
  build_slides.sh              rebuilds the deck, its PDF and the script (finish_deck.py, make_script.py)
  checks/                      the presentations family's deck checks, and our answers to their questions
data_card.md                   M2 and M3: one page
decisions/                     the choices that had alternatives, one record each
submissions/                   manifest.toml (what each milestone sends), pack.py and its tests
data/                          cache/, raw/, processed/: never sent, deleted by 2027-04-03 (#15)
```

## Running it

Python 3.12 with pandas, pyarrow, duckdb, scikit-learn, scipy, seaborn, jupyter and pytest.

```bash
python M1_acquisition/acquire_movies.py                               # rereads data/cache: no request, no key
jupyter nbconvert --to notebook --execute --inplace M3_pipeline/pipeline_notebook.ipynb
python submissions/pack.py M3 --check                                 # what M3 still lacks
pytest submissions/                                                   # the packer's own tests
```

A key is needed only for a page missing from `data/cache/`: from `TMDB_API_KEY`, else `.env` (copy
`.env.example`), else typed in. `.env` and `dist/` are ignored by git.

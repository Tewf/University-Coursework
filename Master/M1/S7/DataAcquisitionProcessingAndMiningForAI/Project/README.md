# Project: acquire, clean, mine

The course's graded work, done in a fixed pair and marked out of 20. One
pipeline that pulls a chosen slice of a live API, cleans and explores it, and
ends on a mining result that can be explained to someone who has not seen the
data.

## State

In progress. Source TMDB, pair fixed (with Yousra Amachat). The scope is
registered and cannot change. Whether M1 and M2 were submitted on Moodle is not
recorded here.

- **M1, acquisition: done.** `/discover/movie`, each year's 10 000 most popular
  films of 2018-2023, 60 000 rows × 10 columns, every response cached; plus the
  genre names and the count of all releases per genre and year.
- **M2: written.** `solution/M2_exploration/exploration_notebook.ipynb` and
  `solution/data_card.md`.
- **M3: ready to upload.** The pipeline is
  `solution/M3_pipeline/pipeline_notebook.ipynb`; the defence of 2026-11-13 is
  `solution/M3_defence/` (deck, PDF copy, question sheet); the 5-page report is
  `solution/M3_report/report.pdf`; the files to upload are `solution/M3_final/`,
  zipped as `solution/dist/AMACHAT_HAMLIL_M3.zip` by
  `python solution/submissions/pack.py M3`. `solution/submissions/manifest.toml` lists what each
  milestone sends.

The rework of 2026-11-11 is on the local branch `datamining-rework` and the
partner branch `tewfik-rework`, tracked by issues #1 to #14 of
`Tewf/ProjetDatamining`.

## Layout

```
solution/          the partner repository's tree, joined as a git subtree:
                   its README says which file is which milestone
  decisions/       the choices that had alternatives
handout/           the subject and the data card template
```

Never submitted: `.env` and `solution/data/`.

## Using it

```bash
conda activate m1ai                 # has pandas, pyarrow, duckdb, scikit-learn, seaborn, jupyter
cd solution
cp .env.example .env                # then put your own TMDB key after TMDB_API_KEY=
python M1_acquisition/acquire_movies.py   # rereads data/cache: no request, no key needed
jupyter nbconvert --to notebook --execute --inplace M3_pipeline/pipeline_notebook.ipynb
```

The course's own env, `datacq` in `../Setup/handout/environment.yml`, is not
installed on this machine.

## What the data shows

The findings, the cleaning decisions and the licence terms are in
`solution/data_card.md`; the three choices that had alternatives (which pull,
the survival control, k = 7) are in `solution/decisions/`. The pull this
folder held until 2026-11-11 was dropped for Yousra's (decision 0001): the two
shared 53 699 of 60 000 ids. A year holds 40 000 to 55 000 releases, so each
year's list is about a fifth of it, not half as this README used to say.

## The four submissions

| Milestone | Due | Holds | Marked |
|---|---|---|---|
| M0 | before the week 3 lab | both names, the source, the scope in a sentence, and confirmation of the accounts it needs | pass/fail |
| M1 | before the week 4 lab | a log of what was pulled, the code that pulled it, and the dimensions every Parquet file came out at — not the rows themselves | pass/fail |
| M2 | before the week 6 lab | the one-page data card and the exploratory notebook | pass/fail |
| M3 | defended in the week 8 lab, files a week later | pipeline notebook, a 3–5 page report, the updated data card | out of 20 |

These are the project handout's dates; the Lab 4 and Lab 5 notebooks give one
week later for M1 and M2 (before the week 5 and week 7 labs). Missing any of the
first three costs a point off the final mark. The scope registered at M0 may be
revised once, at M1, with a sentence in the log saying what the first real pull
showed; after that it is fixed.

## Choosing a source

Eight are on offer: Crossref, GitHub, Hacker News, Open-Meteo, TMDB, MediaWiki,
data.gouv.fr and Twitch. All but TMDB and Twitch answer an unauthenticated
browser request, so each can be inspected before it is committed to — which is
the point of looking first: how many fields come back populated, and how much
one request actually returns.

Two pairs may share a source but not a scope, so the entities, the time window
and the filters have to be pinned down precisely at M0.

## Rules that hold whichever source is picked

- **Query the API, not the page.** Scraping is demonstrated in the course, not
  used here.
- **Bulk pulls happen outside class hours.** The lab is for testing the script.
- **Credentials come from the environment**, never from a notebook cell, and
  never from a submitted file.
- **The final notebook runs top to bottom on a fresh kernel**, reading the
  cached raw Parquet rather than re-pulling.
- **Personal data is accounted for**: the report and the data card say what was
  collected, what was dropped, and why what remains is justified.

## What lives here, and what does not

The code, the writing, and the data. `solution/data/` (the 3 000 cached
responses and the raw Parquet) is committed in this private repository, so the
pull can be reread without a key, but it is never submitted, since the course
takes the shapes of the files and not the files, and `.publishignore` keeps it
out of the public copy. `.env` stays on disk only.

## Where the explanation lives

A project is homework: its README and data card
say what it does. The concepts behind it (pagination, caching, retries with backoff,
personal data) are notes in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/Web APIs/`, with the
project's own note in `Project - Acquire, Clean and Mine.md`.

## Done with a partner

Done with Yousra Amachat. This folder is also kept in sync with a repository
shared with her, joined here as a git subtree (no separate `.git` inside it).

## Source material

The project handout and the data card template are the course staff's and are
not redistributed here: see [NOTICE](../../../../../NOTICE). Both sit with the
work on the private side, in this folder's own `handout/`, which
`.publishignore` withholds from this copy.

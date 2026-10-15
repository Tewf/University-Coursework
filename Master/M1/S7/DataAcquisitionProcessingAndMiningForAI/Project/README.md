# Project: acquire, clean, mine

The course's graded work, done in a fixed pair and marked out of 20. One
pipeline that pulls a chosen slice of a live API, cleans and explores it, and
ends on a mining result that can be explained to someone who has not seen the
data.

## State

In progress. Source TMDB, pair fixed (with Yousra Amachat).

- **M1, acquisition: pulled.** `/discover/movie`, films released 2018–2023 by
  popularity, 60 000 rows × 10 columns, every response cached. The log carries
  the scope sentence. Whether M1 has been submitted on Moodle is not recorded
  here.
- **M2: started.** The data card is drafted in `solution/data_card.md`; three
  points in it are still open (the M0 scope sentence word for word, the TMDB
  terms of use, the GDPR check after cleaning). The EDA notebook is not started.
- **M3** (pipeline notebook, report, final data card): not started.

## Layout

```
solution/                    what is handed in, and everything it reads or writes
  acquire_movies.py          the pull: Lab 3's three functions, the Parquet, the log
  acquisition_log.json       M1: what was asked, when, API version, what came back, the scope
  shapes.txt                 M1: the shape of each Parquet file
  data_card.md               M2, updated at M3; drafted from the pull
  .env.example               which key to set; copy to .env (git-ignored)
  data/                      never submitted, never published
    cache/                   one JSON per API response, 3 000
    raw/                     movies_raw_dataset.parquet, as pulled, never edited
solution-explained/          a short Quarto book on what is done so far
handout/                     the subject and the data card template
```

**What to hand in for M1**: `acquire_movies.py`, `acquisition_log.json` and
`shapes.txt`. Never `.env`, and never the data. M2 is `data_card.md` and the
EDA notebook; M3 the pipeline notebook, the report and the data card again.
The notebooks go in `solution/notebooks/` when they start.

## Using it

```bash
conda activate datacq               # the course env: ../Setup/handout/environment.yml
cd solution
cp .env.example .env                # then put your own TMDB key after TMDB_API_KEY=
python acquire_movies.py            # -> data/raw/*.parquet, shapes.txt, acquisition_log.json
cd ../solution-explained && quarto render   # the book, in _book/; reads solution/, sends no request
```

The script finds its files from its own location, so it runs from any folder.
Pages already in `data/cache/` are read from disk, so a rerun sends no request
and needs no key; the key is asked for only when a page is missing. It is read
from the `TMDB_API_KEY` environment variable, else from `solution/.env`, else
typed in once, as in the labs.

The script follows Lab 3: `http_get` retries, `cached_get` keeps every
response on disk, one loop pages through each year, then the Parquet is
checked by a round trip and the log written. What is asked (years, sort,
page cap) is in the constants at its top.

## What the pull shows (2026-10-03)

| Finding | Count | What it means for cleaning or scope |
|---|---|---|
| each year stops at 500 pages | 10 000 of 20 001 reported per year | the **most popular part** of each year, at most half (the identical 20 001 for every year may be a ceiling of TMDB's count), not every film: say so, or split each year by month to stay under the cap |
| `vote_count` = 0 | 26 908 (45 %) | their `vote_average` of 0 means "no votes", not a bad film: missing, not zero |
| no genre | 8 032 (13 %) | drop from genre itemsets and clustering, or keep as their own group |
| empty `overview` | 4 704 (8 %) | only matters if text is used |
| duplicated `id` | 1 | a film moved pages between two requests: drop at cleaning |
| `adult` | 0 | `include_adult=true` returned none; the column carries nothing |
| `genre_ids` | numbers | names come from `/genre/movie/list`, one more cached call |
| `popularity` | a snapshot | TMDB's score on the pull date, not a property of the film |

No personal data beyond titles and studio-written overviews; the User-Agent
carries a university address, which is the courtesy TMDB asks for.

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

`solution-explained/` explains, as a short book, what is done so far: how the
pull is designed, what it returned, and what the data card says and still
lacks. The concepts behind it (pagination, caching, retries with backoff,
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

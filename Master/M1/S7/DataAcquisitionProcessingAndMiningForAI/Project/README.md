# Project: acquire, clean, mine

The course's graded work, done in a fixed pair and marked out of 20. One
pipeline that pulls a chosen slice of a live API, cleans and explores it, and
ends on a mining result that can be explained to someone who has not seen the
data.

## State

Source TMDB, pair fixed (with Yousra Amachat). **M1's acquisition is pulled**:
`/discover/movie`, films released 2018–2023 by popularity, 60 000 rows × 10
columns, every response cached. M1 still needs the scope sentence in the log
if it changes, and its submission. M2 is next: the data card is drafted in
[data_card.md](data_card.md), the EDA notebook not started.

## Using it

```bash
conda activate datacq                     # the course env: ../Setup/handout/environment.yml
cp .env.example .env                      # then paste your TMDB key in it (none needed to rebuild)
python acquisition/acquire_movies.py      # -> data/raw/*.parquet, shapes.txt, acquisition_log.json
```

From any folder. Pages already in `data/cache/` are read from disk, so a
rerun sends no request and needs no key; a key is used only for a page that
is missing. Every non-empty `TMDB_API_KEY…` in `.env` is used, requests
taking turns between them; a key refused with 401 is dropped with a warning,
and on a 429 the retry goes out under the next key.

Years, page cap, delays, columns and paths are in [config.toml](config.toml),
not in the code.

## Layout

```
README.md            this page
config.toml          every tunable of the pull
.env.example         which keys to set; copy to .env (ignored by git)
acquisition/         M1: the pull, and what it writes for the submission
  settings.py          config.toml and .env, read once
  tmdb_client.py       cached, retried GET, taking turns between keys
  acquire_movies.py    every page per year -> Parquet, shapes, log
  acquisition_log.json what was asked, what the API reported, what came back
  shapes.txt           the shape of each Parquet file
data/                never submitted, never published
  cache/               one JSON per API response, 3 000
  raw/                 movies_raw_dataset.parquet, as pulled, never edited
data_card.md         M2, updated at M3; drafted from the pull
handout/             the subject and the data card template
```

What each milestone submits: M1 is `acquisition/` (log, script, shapes);
M2 is `data_card.md` and the EDA notebook; M3 the pipeline notebook, the
report and the data card again. The notebooks go in `notebooks/` when they
start.

## What the pull shows (2026-10-03)

| Finding | Count | What it means for cleaning or scope |
|---|---|---|
| each year stops at 500 pages | 10 000 of 20 001 per year | the **most popular half** of each year, not every film: say so, or split each year by month to stay under the cap |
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

Missing any of the first three costs a point off the final mark. The scope
registered at M0 may be revised once, at M1, with a sentence in the log saying
what the first real pull showed; after that it is fixed.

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

The code and the writing. Not the data: the raw Parquet and the cleaned dataset
stay on disk here and `.publishignore` keeps them out of the public copy, which
is also what the course asks — the milestones take the shapes of the files, not
the files.

## Done with a partner

Done with a partner; the folder is also a repository of its own, shared with them.

## Source material

The project handout and the data card template are the course staff's and are
not redistributed here: see [NOTICE](../../../../../NOTICE). Both sit with the
work on the private side, in this folder's own `handout/`, which
`.publishignore` withholds from this copy.

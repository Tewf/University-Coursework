# Lab4: Scraping a site

A parser for listing pages into typed rows, a paginator following next-page
links, and a detail-page fetcher that joins back to the listing. Worked on
books.toscrape.com, a bookshop built to be scraped.

## State

Done: all eight exercises, the optional fifth, sixth and eighth included, in the
hand-in `solution/lab4.ipynb`, and an explained Quarto book of eight chapters.
The notebook was first run against the live site (2026-10-03), then re-executed
with `OFFLINE=1` from the staff's recorded responses, which give the same
numbers: three listing pages, 60 books at 12.84 to 57.31 £ with a flat rating
spread (mean 3.0), ten detail pages, a left join that keeps 60 rows, and a CSV
of 8 477 bytes against a Parquet file of 8 548. A renamed price class returns 20
rows priced `None` without an error, which `check_listing` catches. Nothing
left.

## Layout

- `solution/` holds the hand-in `lab4.ipynb` (the staff's notebook, every
  skeleton completed, every question answered, executed offline) and the staff's
  `fixtures/`, the recorded HTTP responses it replays. When run, it writes
  `cache/` (pages already fetched, git-ignored) and `data/` (`books.parquet`,
  `books.csv`, `details.parquet`, `acquisition_log.json`).
- `solution-explained/` holds the Quarto book: eight chapters following the
  exercises, plus `recap.json`.

## What the handout provides

`handout/` holds the subject notebook with its `...` skeletons and the bundle as
downloaded, whose `fixtures/` (fifteen recorded responses, raw bytes, so the
encoding bug reproduces) are copied unchanged into `solution/fixtures/`.

## Running it

```bash
conda activate m1ai                       # stands in for the course's datacq env, kernel name included
cd solution && OFFLINE=1 jupyter nbconvert --to notebook --execute --inplace lab4.ipynb && cd ..   # replayed, seconds
cd solution-explained && quarto render    # the book, in _book/; reads solution/data/
```

Without `OFFLINE=1` the notebook fetches the same pages from the live site, one
second apart, unless they are already in `cache/`.

## Where the explanation lives

The book explains each step in place. The concepts it needs (reading and
respecting `robots.txt`, encodings and how to fix a wrong one, HTML parsing with
CSS selectors, values kept in attributes, pagination, joining detail pages to a
listing, Parquet against CSV) are also notes in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/Scraping, Ethics and Storage/`,
with the lab's own note in `Labs/Lab 4 - Scraping a Site.md`.

## Source material

The subject notebook and the recorded responses are the course staff's and are
not redistributed here: see [NOTICE](../../../../../NOTICE). They stay on disk
in `handout/` and `solution/fixtures/`, and `.publishignore` keeps both out of
this copy.

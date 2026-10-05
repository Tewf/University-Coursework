# Lab4: Scraping a site

A parser for listing pages into typed rows, a paginator following next-page
links, and a detail-page fetcher that joins back to the listing. Worked on
books.toscrape.com, a bookshop built to be scraped.

## State

Done: all eight exercises, the optional fifth, sixth and eighth included, in
[Lab4-web-scraping-books.ipynb](solution/Lab4-web-scraping-books.ipynb), run top to
bottom in the `datacq` kernel against the live site, not the fixtures. Three
listing pages and ten detail pages were fetched; the tables and the acquisition
log it writes land in `data/`.

## What the handout provides

`handout/` holds the subject notebook, with the `...` placeholders left to fill.
`fixtures/` at the lab root holds recorded HTTP responses (raw HTML bytes)
for offline replay when `OFFLINE=1`. The notebook creates `cache/` on first
run; it is gitignored.

## Running it

The course's one conda environment, declared in the staff's `environment.yml`
in the setup bundle:

```bash
conda env create -f ../Setup/handout/environment.yml
conda activate datacq
```

Then copy the subject out of `handout/` and open the copy — the copy is what
gets committed, `handout/` never changes:

```bash
cp handout/lab4.ipynb Lab4-web-scraping-books.ipynb
jupyter lab Lab4-web-scraping-books.ipynb
```

The notebook resolves `fixtures/` and `cache/` relative to its own location;
a copy at the lab root runs unchanged. The `cache/` directory is created on
first run and holds disk-cached pages; it is gitignored.

To replay the recorded fixtures without making live requests:

```bash
OFFLINE=1 jupyter lab Lab4-web-scraping-books.ipynb
```

## Where the explanation lives

This folder holds code. The concepts it needs — reading and respecting
`robots.txt`, encoding detection and fixing it when servers report wrong
values, HTML parsing with BeautifulSoup and CSS selectors, finding data in
attributes rather than text, pagination by following next-page links,
fetching detail pages and joining them to a listing table by URL, using
regular expressions to extract numbers from text, detecting data quality
issues in parsed output — are notes in the Notes vault, one per concept.

## Source material

The subject notebook is the course staff's and is not redistributed here: see
[NOTICE](../../../../../NOTICE). It stays on disk in `handout/`, the
recorded responses it replays in `fixtures/`, and `.publishignore` keeps both
out of this copy.

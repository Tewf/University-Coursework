# Lab3: Acquiring data from a Web API

A client that retries with backoff, paginates a real API to completion, and
stores the dataset with an acquisition log. The source is Open Library,
queried for machine-learning books from 2018 to 2024, 478 works.

## State

Done: all seven exercises and the extension, in
[Lab3-web-api-open-library.ipynb](solution/Lab3-web-api-open-library.ipynb), run top to
bottom in the `datacq` kernel against the live APIs on 3 October 2026, not from
the fixtures: Open Library returned 477 works (the fixtures hold 478). Without a
`GITHUB_TOKEN`, Exercise 6 ran only its unauthenticated half; the Twitch
extension is written but was not run, for want of credentials. The run writes
`data/works.parquet`, `data/subjects.parquet` and `acquisition_log.json`.

## What the handout provides

`handout/` holds the subject notebook, with the `...` placeholders left to fill.
`fixtures/` at the lab root holds recorded HTTP responses (JSON) for offline
replay when `OFFLINE=1`. The notebook creates `cache/` on first run; it is
gitignored.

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
cp handout/lab3.ipynb Lab3-web-api-open-library.ipynb
jupyter lab Lab3-web-api-open-library.ipynb
```

The notebook resolves `fixtures/` relative to its own location; a copy at the
lab root runs unchanged. The `cache/` directory is created on first run
and holds disk-cached API responses; it is gitignored.

To replay the recorded fixtures without making live requests:

```bash
OFFLINE=1 jupyter lab Lab3-web-api-open-library.ipynb
```

The GitHub token for Exercise 6 comes from `GITHUB_TOKEN` in the environment,
or from a `getpass` prompt; it never sits in a cell.

## Where the explanation lives

This folder holds code. The concepts it needs — retries with exponential
backoff, reading Retry-After headers, pagination loops and the race condition
when data changes mid-collection, disk caching with stable keys, parsing
nested JSON into a flat table with explode, preserving and round-tripping
missing values through Parquet, writing an acquisition log to reproduce the
pull — are notes in the Notes vault, one per concept.

## Source material

The subject notebook is the course staff's and is not redistributed here: see
[NOTICE](../../../../../NOTICE). It stays on disk in `handout/`, the
recorded responses it replays in `fixtures/`, and `.publishignore` keeps both
out of this copy.

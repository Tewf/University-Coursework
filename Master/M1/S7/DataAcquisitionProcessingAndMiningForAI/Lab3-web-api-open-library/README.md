# Lab3: Acquiring data from a Web API

A client that retries with backoff, paginates a real API to completion, and
stores the dataset with an acquisition log. The source is Open Library,
queried for machine-learning books from 2018 to 2024, 478 works.

## State

Not started. Exercises 2, 4 and 7 are pending; 1, 3 and 5 come solved in the
handout; Exercise 6 (GitHub) and the Twitch extension are optional.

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

# Lab3: Acquiring data from a Web API

A dataset pulled from Open Library's search service, machine-learning books whose first edition appeared from 2018 to 2024, with everything that makes the pull dependable: a client that waits and retries on temporary failures, a disk cache keyed by request, a loop that pages through all results and checks the total, the nested JSON turned into a works table and a subjects table, GitHub's rate limits with and without a token and its `Link`-header paging, the Twitch token exchange written out, and the two tables stored as Parquet beside an acquisition log.

## State

Done: all seven exercises and the extension, in the staff's notebook completed as the hand-in, and an explained Quarto book of seven chapters. The hand-in is executed offline, on the staff's recorded answers (`OFFLINE=1`), so its outputs can be reproduced without the network: 478 works in five pages of 100, 478 distinct keys, 2 217 (work, subject) rows, 734 distinct subjects (698 once lowercased), 3 works without author and 88 without page count, all surviving the Parquet round-trip. A live run on 3 October 2026 found 477 works.

Not measured: GitHub's limit with a token (no `GITHUB_TOKEN` was set; anonymously it is 60 requests an hour), and the Twitch exchange, which is written but was never run, for want of a registered application.

## Layout

- `solution/` holds the hand-in `lab3.ipynb` (the staff's notebook, every `...` filled and every question answered, executed) and the staff's recorded answers in `fixtures/`. Running it writes `cache/`, `data/works.parquet`, `data/subjects.parquet` and `acquisition_log.json` in `solution/`; they are outputs, regenerated at each run.
- `solution-explained/` holds the Quarto book: seven chapters following the exercises, plus `recap.json`. It never sends a request: it shows the hand-in's cells with their stored outputs.

## What the handout provides

The subject as a notebook, `handout/lab3.ipynb`, with `...` left to fill, and the staff's archive `handout/as-downloaded.zip`, which also holds the ten recorded answers. Those are copied, unchanged, into `solution/fixtures/`.

## Running it

```bash
../../../environment/install-environments.sh m1ai   # once per machine; m1ai stands in for the course's datacq env
conda activate m1ai
cd solution && OFFLINE=1 jupyter nbconvert --to notebook --execute --inplace lab3.ipynb && cd ..   # the hand-in, on the recordings
cd solution-explained && quarto render                                                             # the book, in _book/
```

Without `OFFLINE=1` the notebook queries Open Library and GitHub live, about ten requests with a polite delay of one second; the numbers then follow the live catalogue. The GitHub token is read from `GITHUB_TOKEN`, or asked for with `getpass`; it never sits in a cell.

## Where the explanation lives

This folder holds code. The concepts it uses are in the Notes vault, under
`S7/Data Acquisition, Processing and Mining for AI/`: the lab note in `Labs/`,
and the concept notes of `Web APIs/` (HTTP requests and responses, retry with
backoff, caching, pagination, authentication and tokens).

## Source material

The subject notebook and the recorded answers are the course staff's and are
not redistributed here: see [NOTICE](../../../../../NOTICE). They sit in
`handout/` and `solution/fixtures/`, and `.publishignore` keeps them out of
this copy.

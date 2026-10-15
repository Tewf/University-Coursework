# Magic series

Write a CP model in pychoco that finds a magic series of a given length n — a sequence of n values between 0 and n−1 where each value i occurs exactly as many times as the sequence's i-th entry says — strong enough not to time out.

## State

Done: `MagicSeriesPychoco` in [magic_series.py](solution/magic_series.py), one `count` per value plus the two redundant sums. Its solutions match a brute force for n = 1 to 8, and n = 200 is enumerated in 0.11 s.

## What is provided

- `handout/07-magic-series.md` — the original Caseine statement, wording untouched
- `magic_series.py` — `MagicSeriesPychoco`, bare method stubs, body left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python magic_series.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

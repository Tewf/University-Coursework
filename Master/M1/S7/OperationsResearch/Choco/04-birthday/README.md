# Guess a birth year from clues

Write a CP model in pychoco for the puzzle: in 2021 a person's age equalled the sum of their birth year's digits, and they were under 100; find the possible birth years.

## State

Done. The model returns 1996 first; enumerating it gives 1996 and 2014, the same pair as a direct scan of 1922–2021.

## What is provided

- `handout/04-birthday.md` — the original Caseine statement, wording untouched
- `birthday.py` — `Birthday`, a documented skeleton, body left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python birthday.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

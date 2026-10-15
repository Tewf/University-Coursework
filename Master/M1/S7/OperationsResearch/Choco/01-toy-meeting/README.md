# Toy meeting scheduling

Look at the CP model already built for this problem in OPL, then run the given pychoco version to see the same model in pychoco's syntax: four one-hour meetings scheduled between 8h and 13h under two deadlines, one ordering constraint, and one spaced-gap constraint.

This is a worked introductory example to run and read, not a model to write from scratch.

## State

Done. `main.py` runs both classes: the model has two schedules (A and C in the first two hours, B at 10h, D at 12h), matching a scan of start hours. The extended checker now bounds the gap between B and D, and its statistics read the node count from the backend, since pychoco 0.3.0's `get_node_count` returns the time.

## What is provided

- `handout/01-toy-meeting.md` — the original Caseine statement, wording untouched
- `toy_meeting.py` — `ToyMeetingChoco`, a worked model and solve for the introductory example
- `extended_toy_meeting.py` — `ExtToyMeetingChoco`, the same model with full solution enumeration, a checker and solver statistics
- `main.py` — runs the two classes above

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python main.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.

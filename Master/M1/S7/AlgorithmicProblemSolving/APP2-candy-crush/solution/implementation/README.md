# APP2 candy stick — implementation, in Python

Every solver the report discusses, and the two scripts that produce its numbers.
Python ≥ 3.10, standard library only.

| File | Role |
|---|---|
| `candy_stick.py` | the solvers: greedy, exhaustive, plain recursion, memoized, table, linear, and the recovery of the cuts |
| `tests.py` | every exact solver against the exhaustive search on all sticks up to length 12, and against each other on random sticks |
| `benchmark.py` | the report's tables: calls, steps and times per solver, and how often and how far greedy falls short |

## Running it

```bash
python tests.py       # about ten seconds
python benchmark.py   # under half a minute; times depend on the machine, counts do not
```

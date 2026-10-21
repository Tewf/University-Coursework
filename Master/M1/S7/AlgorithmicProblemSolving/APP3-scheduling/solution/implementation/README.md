# APP3 scheduling — implementation, in Python

The exact solver the report builds, the heuristic it analyses, the oracle that
checks them, and the two scripts that produce its numbers. Python ≥ 3.10,
standard library only.

| File | Role |
|---|---|
| `max_flow.py` | a maximum flow by Edmonds-Karp on any graph, with the minimum cut read off the residual graph and an optional trace of the augmentations |
| `scheduling.py` | the problem: the input parser, the compatibility rule, the room-slots, the flow network of the reduction, the exact answer, the first-fit greedy, the lower bound, the brute force, the random generator and the family that defeats the greedy |
| `tests.py` | the three sample instances, the exact solver against the brute force on random tiny days, the greedy between the exact answer and the slot count, the flow against its cut |
| `benchmark.py` | the report's tables: times per solver, how often and how far the greedy misses, how often the lower bound is tight, and the family's ratio |

## Running it

```bash
python tests.py       # under a second
python benchmark.py   # about half a minute; times depend on the machine, counts do not
```

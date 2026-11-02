# 0003: The methods the evaluation compares

**Decision:** the evaluation compares six methods the solver runs: Held-Karp, furthest-pair insertion, greedy edge, nearest neighbour, random and trivial.

**Status:** accepted, 2026-11-02: the teacher agreed to the list. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** [issue #3](https://github.com/Tewf/TSP/issues/3).

## Context

A method's time and gap mean little alone. The evaluation can only compare what the solver runs: the same instances, the
same machine, the same tour checker. Before this decision, `-m` offered `trivial` and `held-karp`.

## Decision

Six methods, from exact to cheap, each behind `-m`:

| Method | `-m` | What it gives the comparison | Reference |
|---|---|---|---|
| Held-Karp | `held-karp` | the optimum, up to the machine's limit | Held and Karp 1962 |
| furthest-pair insertion | `furthest-pair-insertion` | our heuristic | Rosenkrantz, Stearns and Lewis 1977 |
| greedy edge | `greedy-edge` | the shortest edges first | Bentley 1992; Brecklinghaus and Hougardy 2015 |
| nearest neighbour | `nearest-neighbour` | the classic cheap construction | Rosenkrantz, Stearns and Lewis 1977 |
| random | `random` | what no method at all scores | Durstenfeld 1964 |
| trivial | `trivial` | the file's own order | the subject, 2.4.1 |

## Options

| Option | Consequences | Outcome |
|---|---|---|
| the six above | a floor, two classic baselines, ours and the optimum | chosen |
| nearest and cheapest insertion | isolate the effect of the insertion order on ours; two more methods to write | not taken: the deadline, 15 November |
| 2-opt as a pass on any tour | improves every method; changes what is compared | not taken: a local search, not a construction |
| compare with published numbers only | no code to write | rejected: other machines, other instances |

## Consequences

- Good: each heuristic is read between a floor (random) and the optimum (Held-Karp).
- Bad: four of the six are not ours, and the report must say which are.
- To keep it true: each method has its header in the algorithm-specification shape and its tests (decision 0004).

## See also

[decisions/](README.md); `solution/include/SolvingMethods/`.

Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

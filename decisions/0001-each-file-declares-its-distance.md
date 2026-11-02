# 0001: Each file declares its distance

**Decision:** an instance is read with the distance its `EDGE_WEIGHT_TYPE` names, as TSPLIB 95 defines it, every distance an integer.

**Status:** accepted, 2026-09-28. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e9ef526/shapes/decision-record.md). **Proposed in:** [issue #1](https://github.com/Tewf/TSP/issues/1).

## Context

The first subject named two layouts but no distance. The archive declares four: `EXPLICIT` (5 files), `EUC_2D` (7),
`GEO` (2) and `ATT` (1). On burma14, plain Euclidean gives 30.88 where the published optimum is 3323. The revised
subject (section 2.2) then said that `EDGE_WEIGHT_TYPE` may name another metric, defined in TSPLIB 95.

## Decision

The reader follows TSPLIB 95, section 2: `EXPLICIT` as given, `EUC_2D` rounded to the nearest integer, `GEO` as
great-circle kilometres with radius 6378.388, `ATT` as pseudo-Euclidean. For `GEO`, the degrees are the integer part,
not `nint()`: only the integer part gives the published optima (burma14 3323, ulysses16 6859).

## Options

| Option | Consequences | Outcome |
|---|---|---|
| the four types, each file's own | every instance can be checked against its published optimum | chosen |
| Euclidean in the plane only | simpler; GEO and ATT instances checked against nothing | rejected: the revised subject asks for the declared metric |
| `GEO` with `nint()` as the specification writes | burma14 3454, ulysses16 6809: neither optimum is met | rejected by the measure |

## Consequences

- Good: every method's gap is measured against a published optimum.
- Bad: the `GEO` reading departs from the letter of the specification, and must be explained.
- To keep it true: `tests/test_distance_functions.cpp` holds burma14's optimum.

## See also

[decisions/](README.md); `solution/src/DistanceFunctions.cpp`.

Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.

# 0001: Keep one raw pull, Yousra's

**Decision:** the pull in `data/raw/` and `data/cache/` is the project's only raw data; the other pull of the same query is dropped.

**Status:** proposed, 2026-11-11. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e0bc14cdae3494513c3470b4faea7c2278829311/shapes/decision-record.md). **Proposed in:** issue #2.

## Context
Each of us ran the same query (`/discover/movie`, 2018-2023, `popularity.desc`, 500 pages a year) on or before
2026-10-05. The two pulls share 53 699 of 60 000 ids; 96 % of the films that differ sit below rank 5 000. The M1
text quotes one pull (8 032 films without genre, 26 908 unrated), the data card and the pipeline the other (7 994,
26 901).

## Decision
Keep the pull in this repository. Every number in the notebook, the data card and the report is computed from it.
The other pull stays in the history of the coursework repository and is not used.

## Options
| Option | Consequences | Outcome |
|---|---|---|
| keep this pull | the cache, the Parquet, the notebook and the results already rest on it | chosen |
| keep the other pull | the M1 numbers would match, but every result would be recomputed and rechecked | rejected: more work for a few rows |
| merge the two | 66 301 films, more than 10 000 a year, so no longer "the top 10 000" of the scope | rejected: changes the scope |

## Consequences
- Good: one source for every number.
- Bad: the M1 submission quotes slightly different counts.
- To keep it true: the report says in one sentence why the M1 counts differ, and gives the overlap as a finding
  (the ranking's tail moves between pulls).

## See also
[decisions/](README.md); [the data card](../data_card.md).

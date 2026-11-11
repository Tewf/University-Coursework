# 0003: Cluster the films into seven groups

**Decision:** k-means runs with k = 7 on the genre one-hots, `log_popularity` and `log_votes`, standardised, seed 42.

**Status:** proposed, 2026-11-11. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e0bc14cdae3494513c3470b4faea7c2278829311/shapes/decision-record.md). **Proposed in:** issue #5.

## Context
The k table (2 to 8) gives its best silhouette (0.300) and stability (ARI 0.993 across two seeds) at k = 2. The
question is about genres.

## Decision
k = 7: the most stable k above 2 (ARI 0.762), with a leading genre in every cluster. Each cluster is named by its
leading genre in the notebook.

## Options
| Option | Consequences | Outcome |
|---|---|---|
| k = 2 | best scores, but it splits by audience (42 900 little-voted films against 9 106 widely voted), not genre | rejected: does not answer the question |
| k = 3 to 6 | silhouettes 0.12 to 0.17, ARI 0.44 to 0.74 | rejected: less stable than 7 |
| k = 7 | silhouette 0.190, ARI 0.762, seven named genre groups | chosen |
| k = 8 | silhouette 0.201, but ARI 0.353: two seeds disagree on half the films | rejected: unstable |

## Consequences
- Good: seven groups a reader can name, stable across seeds.
- Bad: a silhouette of 0.19 means the groups overlap; one holds 47 % of the films.
- To keep it true: if the data changes, the names are keyed by leading genre and an assertion fails when they move.

## See also
[decisions/](README.md); [the notebook](../M3_pipeline/pipeline_notebook.ipynb), section 9.

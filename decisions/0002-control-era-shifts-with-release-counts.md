# 0002: Control the era shifts with the count of all releases

**Decision:** every genre shift between eras is reported next to the same shift among all films released, counted by TMDB whatever their popularity.

**Status:** proposed, 2026-11-11. **Shape:** [decision record](https://github.com/Tewf/reader-ergonomics-software-design/blob/e0bc14cdae3494513c3470b4faea7c2278829311/shapes/decision-record.md). **Proposed in:** issue #1.

## Context
Each year's 10 000 films are ranked by popularity on the pull date, in 2026. A 2018 film is measured at age 8 and
a 2023 film at age 3, so era and age are one variable: old years keep the films that lasted. A genre share that
moves between eras may be a change in what was released, or only that selection. The registered scope cannot change.

## Decision
`acquire_movies.py` counts the films released per year and genre (`total_results` of `/discover/movie`, month
by month where a year reaches TMDB's 20 001 ceiling; 270 cached requests). The notebook compares both shares per
genre and era; a shift is reported as agreeing in direction when both move the same way,
a sign rather than a proof.

## Options
| Option | Consequences | Outcome |
|---|---|---|
| count all releases per genre and year | 270 cheap requests, same endpoint, films and years: inside the scope | chosen |
| only reword the result | free, but the pandemic question stays half answered | rejected: answers less than the scope asks |
| re-rank by vote count | votes also grow with age, so the same bias remains | rejected: does not remove the bias |
| pull every release | 84 000 to 104 000 films per era, past the 500-page cap, and a different data set | rejected: changes the scope |

## Consequences
- Good: the shifts agree in direction for 16 of 19 genres; the top lists exaggerate the growing
  genres by 0.7 to 1.1 points, and Romance, Crime and Animation flip.
- Bad: one more data file and a section to explain in five minutes. The counts measure what was released, not what
  was watched, so they separate production from selection, not from audience taste.
- To keep it true: the counts are reread from the cache, never re-pulled for the notebook.

## See also
[decisions/](README.md); [0001](0001-keep-one-raw-pull.md).

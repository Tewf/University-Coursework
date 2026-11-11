# Defence script

9 slides, 543 spoken words, about 3.9 minutes.

## Slide 1: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:20

Good afternoon. We are Mohamed and Yousra, and our source is TMDB.

Our question: did the pandemic change the genres of popular films?

Our answer: barely, and part of the little change we first saw came from how the films were selected.

## Slide 2: We ran the course pipeline end to end on TMDB

**Mohamed** · 0:30

We followed the course's pipeline in order.

[point at each box, left to right]

Acquire from the API, week 3; store as Parquet, week 1; explore, week 5; clean, week 6; query in DuckDB, week 2.

Then mine: genre itemsets, and week 7's k-means.

One row is one film, and we compare three eras.

[point at the orange box] This is a check we added; I come back to it at the end.

## Slide 3: Week 3: a cached, retrying client pulled 60 000 films

**Mohamed** · 0:35

Acquisition follows lab 3.

We call discover/movie year by year, sorted by popularity.

TMDB stops at 500 pages of 20, so each year gives its 10 000 most popular films: 60 000 rows.

[point at retry] The client retries with backoff and honours Retry-After.

[point at cache] Every response is cached as one file, so the pull reruns offline.

The key comes from a .env file, and the Parquet is checked by a round trip.

The log records what was asked, and when.

## Slide 4: Week 5: the missing values hide behind placeholders

**Yousra** · 0:30

Exploration follows lab 5.

Pandas finds no missing value, because they hide behind placeholders.

[point at the orange bar] An average of 0 means nobody voted: 45 percent of the films.

Empty genre lists and the language code xx are placeholders too.

[click] It is not random: it depends on the language and rises with the year.

So it is missing at random, given observed columns.

## Slide 5: Week 6: each finding became one logged cleaning step

**Yousra** · 0:30

Cleaning follows lab 6: each finding becomes one step, with what, why and how many rows.

The raw file is never edited.

[point at the first row] A rating with no vote becomes missing, not zero.

[point at the third row] Films with no genre and no vote are dropped: nothing is left to mine.

[click] We end with 53 276 films.

There is no target, so no label leak; but popularity is measured in 2026, not at release.

## Slide 6: Week 2 in DuckDB: one genre combination took off

**Yousra** · 0:30

Then the relational stage of lab 2.

In DuckDB we unnest the genre lists into a film-genre table, checked by anti-joins.

Self-joins count genre pairs and triples per era.

[point at the grey line] Horror and thriller go together in every era.

[point at the green line] The new one is the made-for-TV romantic comedy: under 1 percent before, 2 percent after.

[click] Its lift is 16.

## Slide 7: Week 7: seven genre clusters, and the era barely changes them

**Yousra** · 0:30

The mining step is lab 7's k-means.

The features are the 19 genres, log popularity and log votes, standardised.

k = 2 scored best, but it only splits films by audience.

So we kept k = 7, the most stable value above it, and named each cluster.

Era is not a feature: we count each era afterwards.

[point along the bars] They barely move. [click] Cramer's V is 0.036.

## Slide 8: Our check: all releases shift the same way, less than our lists

**Mohamed** · 0:35

Our check.

Popularity is measured in 2026, so a 2018 film is ranked at age 8 and a 2023 film at age 3.

Old years keep only the films that lasted.

So we counted every film released per genre and year, whatever its popularity: same endpoint, same years, same scope.

[point at a pair of bars] Blue is our lists, orange all releases.

Most shifts point the same way, so they are real, but our lists exaggerate them.

[point at Romance] Romance and animation even flip.

## Slide 9: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:20

So, the pandemic barely moved the genre mix of popular films.

[click] The real shifts are small, and part of what we first saw came from ranking by today's popularity.

Thank you; we are happy to take your questions.

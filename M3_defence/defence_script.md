# Defence script

9 slides, 546 spoken words, about 3.9 minutes.

## Slide 1: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:20

Good afternoon. We are Mohamed and Yousra, and our source is TMDB. Our question: did the pandemic change the
genres of popular films? Our answer: barely, and part of the little change we first saw came from how the films
were selected.

## Slide 2: We ran the course pipeline end to end on TMDB

**Mohamed** · 0:30

We followed the course's pipeline in order: acquire from the API, week 3; store as Parquet, week 1; explore,
week 5; clean, week 6; query in DuckDB, week 2; then mine, with genre itemsets and week 7's k-means. One row is one
film, and we compare three eras. The orange box is a check we added; I come back to it at the end.

## Slide 3: Week 3: a cached, retrying client pulled 60 000 films

**Mohamed** · 0:35

Acquisition follows lab 3. We call discover/movie year by year, sorted by popularity. TMDB stops at 500
pages of 20, so each year gives its 10 000 most popular films: 60 000 rows. The client retries with backoff and
honours Retry-After. Every response is cached as one file, so the pull reruns offline. The key comes from a .env
file. The Parquet is checked by a round trip, and the log records what was asked, and when.

## Slide 4: Week 5: the missing values hide behind placeholders

**Yousra** · 0:30

Exploration follows lab 5. Pandas finds no missing value, because they hide behind placeholders: an average
of 0 when nobody voted, empty genre lists, the language code xx. 45 percent of the films have no vote. It is not
random: it depends on the language and rises with the year, so it is missing at random given observed columns.

## Slide 5: Week 6: each finding became one logged cleaning step

**Yousra** · 0:30

Cleaning follows lab 6: each finding becomes one step, with what, why and how many rows, and the raw file
is never edited. A rating with no vote becomes missing, not zero. Films with no genre and no vote are dropped. We
end with 53 276 films. There is no target, so no label leak, but provenance matters: popularity is measured in
2026, not at release.

## Slide 6: Week 2 in DuckDB: one genre combination took off

**Yousra** · 0:30

Then the relational stage of lab 2. In DuckDB we unnest the genre lists into a film-genre table, checked by
anti-joins, and count genre pairs and triples per era with self-joins. Horror and thriller go together in every
era. The new one is the made-for-TV romantic comedy: under 1 percent before, 2 percent after, with a lift of 16.

## Slide 7: Week 7: seven genre clusters, and the era barely changes them

**Yousra** · 0:30

The mining step is lab 7's k-means. Features: the 19 genres, log popularity and log votes, standardised.
k = 2 scored best but only splits by audience, so we kept k = 7, the most stable value above it, and named each
cluster. Era is not a feature: we count each era afterwards, and the bars barely move. Cramer's V is 0.036.

## Slide 8: Our check: all releases shift the same way, less than our lists

**Mohamed** · 0:35

Our check. Popularity is measured in 2026, so a 2018 film is ranked at age 8 and a 2023 film at age 3:
old years keep only the films that lasted. So we counted every film released per genre and year, whatever its
popularity: same endpoint, same years, same scope. Blue is our lists, orange all releases. Most shifts point the
same way, so they are real, but our lists exaggerate them, and romance and animation even flip.

## Slide 9: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:20

So, the pandemic barely moved the genre mix of popular films. The real shifts are small, and part of what we
first saw came from ranking films by today's popularity. Thank you; we are happy to take your questions.

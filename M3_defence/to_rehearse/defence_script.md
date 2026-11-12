# Defence script

9 slides, 504 spoken words, about 3.6 minutes.

## Slide 1: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:15

Good afternoon. We are Mohamed and Yousra.

Our question: did the pandemic change the genres of popular films?

Our answer: barely, and part of the change we first saw came from how the films were selected.

## Slide 2: Our scope: popular TMDB films, compared across three eras

**Mohamed** · 0:30

Our source is TMDB, and this is the scope we registered.

One row is one film.

[click] For each year from 2018 to 2023, we take the 10 000 most popular films: 60 000 films.

The eras are 2018-19 before the pandemic, 2020-21 during it, and 2022-23 after.

## Slide 3: What we did: the course pipeline, end to end

**Mohamed** · 0:30

We followed the course's pipeline in its order.

[point at each box, left to right] Acquire, store, explore, clean, query in DuckDB, then mine.

The client pages through the API, retries with backoff, and caches every response, so the pull reruns offline.

The key is read from a .env file, never from the code.

Yousra presents the cleaning and the mining.

## Slide 4: Cleaning: the missing values hid behind placeholders

**Yousra** · 0:40

Pandas found no missing value, because they hide behind placeholders.

[point at the orange bar] An average of 0 means nobody voted: 45 percent of the films.

Empty genre lists and the language code xx are placeholders too.

It is not random: the unrated share depends on the language and rises with the year.

[click] Each finding became one logged step: a rating with no vote becomes missing, and films with no genre and no vote are dropped.

We keep 53 276 films.

## Slide 5: Frequent itemsets: the romantic TV comedy took off

**Yousra** · 0:35

We mine genre itemsets per era, with a support of 2 percent for pairs and 1 percent for triples.

We count them in DuckDB, and Apriori finds exactly the same itemsets and supports.

[point at the grey line] Horror and thriller go together in every era.

[point at the green line] The new one is the made-for-TV romantic comedy: under 1 percent before, 2 percent after.

[click] After the pandemic, 80 percent of comedy TV movies are romances: a lift of 8.

## Slide 6: k-means: seven genre clusters, and the era barely changes them

**Yousra** · 0:35

Then week 7's k-means, on the 19 genres, log popularity and log votes, standardised.

k = 2 scored best but only split films by audience, so we kept k = 7, the most stable value above it, and named each cluster.

Era is not a feature: we count each era's films afterwards.

[point along the bars] They barely move. [click] Cramer's V is 0.036, negligible.

## Slide 7: Our check: all releases shift the same way, less than our lists

**Mohamed** · 0:35

Popularity is measured in 2026, so a 2018 film is ranked at age 8 and a 2023 film at age 3.

Old years keep only the films that lasted.

So we counted every film released per genre and year, whatever its popularity, inside the same scope.

[point at a pair of bars] Blue is our lists, orange all releases.

[click] Most shifts point the same way, so they are real, but our lists exaggerate them.

## Slide 8: Lessons learned: data hides its gaps, and a ranking hides a selection

**Yousra** · 0:20

[click] First, missing values can look complete: check what a 0 or an empty list means.

[click] Second, with 52 000 films every test is significant, so we report the strength, not the p-value.

**Mohamed** · 0:20

[click] Third, a list ranked today is not a neutral sample of the past: compare it with the whole population.

[click] Fourth, an API's answer changes: two pulls of the same query differed by 6 301 films, so we cache everything.

## Slide 9: The pandemic barely moved the genre mix of popular films on TMDB

**Mohamed** · 0:15

So, the pandemic barely moved the genre mix of popular films, and our own selection exaggerated what moved.

Thank you.

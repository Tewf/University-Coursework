# Acquire, clean and mine: our TMDB project from scratch

> We asked whether the pandemic changed the genres of popular films. We downloaded 60 000 films from TMDB, found the
> holes hidden in the data, cleaned it, stored it as tables, looked for genres that come together, sorted the films
> into seven groups, and checked our own way of choosing films. The answer: no genre's share moved by more than 2.5
> points, and part of what we first saw came from how the films were chosen.

**Shape:** [lesson](https://github.com/Tewf/reader-ergonomics-learning/blob/682a538effd7f940e491266c86b000b56e8d4508/shapes/lesson.md).

Every part follows the same three steps: **the idea**, said the way the field says it; **like you're five**, the
same idea with toys; **what we did**, with the real numbers from our run. Each part ends with a trap and two
questions to answer from memory.

## Terms

- **API**: a door into a website that answers questions with data instead of web pages.
- **scope**: the exact slice of the world we promised to study, fixed once registered.
- **era**: one of our three periods: **pre** (2018 and 2019), **mid** (2020 and 2021), **post** (2022 and 2023).
- **placeholder**: a value that looks real but means "nothing here", like a rating of 0 for a film nobody rated.
- **itemset**: a set of genres that appear together on one film, like Horror + Thriller.
- **support**: the share of films that carry an itemset.
- **confidence**: among films with genres A, the share that also have genres B.
- **lift**: how many times more often A and B come together than if they were independent.
- **cluster**: a group of films that k-means puts together because their features are close.
- **survival bias**: what is still around today is not a fair sample of what existed back then.

## Objectives

- **O1** State our scope and say what one row of our data is.
- **O2** Explain how an API client gets 60 000 films without breaking and without asking twice.
- **O3** Find a missing value that hides behind a placeholder, and say whether it is random.
- **O4** Justify each cleaning decision with what, why and how many rows.
- **O5** Explain why a film-genre table lets us count genres per era.
- **O6** Compute and read support, confidence and lift for a genre itemset.
- **O7** Explain how k-means groups films, how we chose k, and why a tiny p-value is not a strong effect.
- **O8** Explain the survival bias of a ranking measured today, and how we checked it.

## 1. The question and the scope

**The idea.** A data project starts from a question and a scope: which entities, over which time, with which
filters. The course asks to register the scope before collecting, and lets it change only once.

**Like you're five.** Before going to the toy shop, you write on a card: "only cars, only red ones, only from this
year". Then you cannot come back with a doll and say it was the plan.

**What we did.** Our registered scope, word for word:

> Movies released between 2018 and 2023 to mine and contrast how specific genre popularities evolved across the
> pre-pandemic, mid-pandemic, and post-pandemic eras.

One row is one film. For each year we take the 10 000 most popular films on TMDB: 60 000 films, 10 columns. The
scope never changed, not even for the check of part 8, which counts films inside the same slice.

> **Trap:** we took every film released from 2018 to 2023.
> **Why not:** TMDB serves at most 500 pages of 20 films for one question, so 10 000 a year. A year actually holds
> 40 000 to 55 000 releases: our lists are its most popular fifth, and every conclusion is about popular films.

### Check yourself

1. **O1** What is one row of our data, and how many rows are there?

   <details><summary>Answer</summary>
   One row is one film, and there are 60 000 rows. TMDB stops at 500 pages of 20 films per question, so we get
   the 10 000 most popular films for each of the six years from 2018 to 2023.
   </details>

2. **O1** Which years belong to the mid era?

   <details><summary>Answer</summary>
   2020 and 2021, the two pandemic years; pre is 2018 and 2019, post is 2022 and 2023, so each era has two years
   and 20 000 films.
   </details>

## 2. Getting the data (week 3, then week 1)

![The course pipeline applied to TMDB: acquire, store, explore, clean, relate in DuckDB, then itemsets, k-means and our control.](../source/workflow.png)

**The idea.** A robust API client paginates until the end and retries failed requests with a growing wait
(exponential backoff), respecting the server's `Retry-After`. It caches every answer, reads its key from the
environment, and writes a log of what it asked and when. The result is stored as Parquet, a typed columnar file.

**Like you're five.** You ask the librarian for the list of films, one page at a time. If she says "wait", you
wait a bit longer each time. You photocopy every page you get, so you never have to ask again, and you keep your
library card in your pocket, never written on the pages.

**What we did.** `M1_acquisition/acquire_movies.py` asks `/discover/movie` for each year, sorted by popularity,
page 1 to 500: 3 000 pages, each saved as one JSON file in `data/cache/`. A second run reads them from disk, sends
no request and needs no key. The key comes from the `TMDB_API_KEY` variable, then from `.env`, then from a prompt;
it is never printed. The films become `movies_raw_dataset.parquet` (60 000 × 10), checked by reading it back, and
`acquisition_log.json` records the question, the date and what came back.

> **Trap:** caching is only a speed-up.
> **Why not:** an API's answer changes. A second pull of the very same question, made separately by the other one of us, shared only
> 53 699 of 60 000 films, the differences almost all below rank 5 000. Without the cache, the data under our
> results would move every time the notebook runs.

### Check yourself

1. **O2** What does the client do when TMDB answers 429, "too many requests"?

   <details><summary>Answer</summary>
   It waits and tries again: the number of seconds in `Retry-After` when the server gives it, otherwise a random
   wait that grows with each attempt, and it gives up after five attempts.
   </details>

2. **O2** Why can the notebook be rerun without a TMDB key?

   <details><summary>Answer</summary>
   Every API answer is saved in `data/cache/`, so a rerun reads the 3 000 pages from disk, sends no request, and
   asks for the key only when a page is missing.
   </details>

## 3. Looking at the data (week 5)

![The rating at three bin counts: a tall bar at 0, then the real ratings spread from 1 to 10.](../../M3_pipeline/results/figures/eda_vote_average_bins.png)

**The idea.** Exploratory analysis looks for missing values, impossible and extreme values, and asks why values are
missing. The mechanism has three names: missing completely at random (MCAR), missing at random given other columns
(MAR), or missing because of its own value (MNAR).

**Like you're five.** A box of crayons looks full, but some crayons are just paper wrapped around nothing. You only
find them by trying each one.

**What we did.** Pandas counts zero missing values, yet four placeholders hide them:

| Placeholder | Films | Share |
|---|---|---|
| `vote_count` = 0, so `vote_average` = 0 | 26 901 | 44.8 % |
| empty genre list | 7 994 | 13.3 % |
| blank overview | 4 668 | 7.8 % |
| language `xx` | 301 | 0.5 % |

The unrated share is not random: 62.7 % of Portuguese films against 36.5 % of French ones, and 39.7 % of 2018
films against 49.8 % of 2023 ones. It depends on observed columns, so it is MAR. Popularity and vote counts are
very skewed (median vote count 1, maximum 33 062), so we use their logarithms.

> **Trap:** an average rating of 0 means a very bad film.
> **Why not:** TMDB writes 0 when nobody voted: 26 858 of the 26 941 films averaging 0 have no vote at all. It is
> a missing rating, not a score.

### Check yourself

1. **O3** Pandas says there are no missing values. Name two places where they hide in our data.

   <details><summary>Answer</summary>
   A `vote_average` of 0 on a film with `vote_count` 0, which means no rating, and an empty `genre_ids` list,
   which means no genre: pandas sees a number and a list, both valid, so it counts nothing.
   </details>

2. **O3** Why do we call the unrated films missing at random and not completely at random?

   <details><summary>Answer</summary>
   Because the share of unrated films depends on columns we observe. It is 62.7 % for Portuguese films against
   36.5 % for French, and it rises from 39.7 % in 2018 to 49.8 % in 2023.
   </details>

## 4. Cleaning (week 6)

**The idea.** Cleaning turns each finding into one logged step: what is changed, why, and how many rows it touches.
The raw file is never edited. Leakage means a feature that reveals the answer it is meant to predict; provenance
asks when each column was written.

**Like you're five.** Tidying your room with a notebook: "put 6 broken cars in the bin, because their wheels are
gone". Mum can read the notebook and see what you did.

**What we did.** The decisions table, written by the notebook:

| Finding | Decision | Rows |
|---|---|---|
| no vote | `vote_average` set to missing, flag `is_unrated` | 26 901 |
| empty genre list | flag `no_genre`, kept out of the mining | 7 994 |
| no genre **and** no vote | dropped: nothing is left to mine | 6 724 |
| popularity past the IQR fences | flagged, kept | 5 082 |
| language `xx` | recoded `unknown` | 301 |
| genre id repeated in one film | deduplicated | 6 |
| `adult` always false | column dropped | 0 |

60 000 films become **53 276** films × 15 columns. There is no target to predict, so no label can leak; but
`popularity` was written on the day we pulled, in 2026, not at the film's release, which matters in part 8.

> **Trap:** drop every row with a missing value.
> **Why not:** almost half the films have no vote, so dropping them would keep only the films people rated, a
> different and more popular set. We drop only the 6 724 films with neither a genre nor a vote.

### Check yourself

1. **O4** Why are the films with no genre but some votes kept?

   <details><summary>Answer</summary>
   They still carry a rating and a popularity, so they stay in the data with the flag `no_genre`; they are only
   left out of the itemsets and the clusters, which need genres.
   </details>

2. **O4** What is wrong with treating `popularity` as "how popular the film was at release"?

   <details><summary>Answer</summary>
   Its provenance: TMDB computed it on the day of our pull in 2026, so it measures how much the film is looked at
   now, years after release, not when it came out.
   </details>

## 5. Tables that talk to each other (week 2)

**The idea.** A list column, like `genre_ids`, is turned into a bridge table with one row per pair (film, genre).
Joins then count per group, and anti-joins check that no row points at nothing.

**Like you're five.** Each film is a child with stickers. Instead of a bag of stickers per child, we write one line
per sticker: "child 3 has a star". Counting stars is then easy.

**What we did.** In DuckDB, `unnest(genre_ids)` builds `film_genre`. Four checks run before anything else:

- no genre id appears twice in the genre table;
- no film-genre row points at an unknown genre (an anti-join);
- no genre appears twice on one film;
- exactly 1 270 films have no genre row: the films with votes but no genre.

Then one query gives each genre's share per era.

> **Trap:** the genre shares of an era add up to 100 %.
> **Why not:** a film can carry several genres, so Drama, Comedy and Thriller can all count the same film; the
> shares of the post era add up to well over 100 %.

### Check yourself

1. **O5** What does an anti-join check in `film_genre`?

   <details><summary>Answer</summary>
   That every genre id in the film-genre table exists in the genre table, by looking for rows with no match: the
   check expects zero such rows, and finds zero.
   </details>

2. **O5** Why turn the list of genres into one row per film and genre?

   <details><summary>Answer</summary>
   So that SQL can group and join on genres: counting films per genre and era, or pairs of genres on the same film,
   becomes a plain GROUP BY or self-join.
   </details>

## 6. Genres that come together (the last course: frequent itemsets)

**The idea.** Frequent itemset mining finds the sets of items that appear together in at least a minimum share of
baskets (the support threshold); Apriori finds them level by level. A rule A → B is read with its **confidence**,
the share of baskets with A that also hold B. Its **lift** is the confidence divided by the support of B: above 1
the items attract, below 1 they avoid each other.

**Like you're five.** In lunch boxes, bread and butter come together far more often than chance. If 80 boxes in
100 with bread also have butter, the confidence is 0.80.

**What we did.** A basket is one film, its items are its genres, one analysis per era. Pairs need 2 % support,
triples 1 %. We counted them with SQL self-joins, and Apriori (mlxtend) finds the same 37 itemsets with the same
supports.

| Itemset or rule | Reading |
|---|---|
| Horror + Thriller | lift 2.1 to 2.4 in every era: a stable pair |
| Drama + Comedy | lift 0.72 in every era: they avoid each other |
| Comedy + Romance + TV Movie | support under 1 % before, 1.1 % during, 2.0 % after |
| Comedy + TV Movie → Romance | after the pandemic: confidence 0.80, lift 8 |

> **Trap:** a high confidence means a strong association.
> **Why not:** if B is in most baskets, any A has a high confidence for it. Lift corrects for that: Drama is on
> about 40 % of films, so a rule into Drama needs a confidence above 0.40 just to beat chance.

### Check yourself

1. **O6** After the pandemic, 2.0 % of films are Comedy + Romance + TV Movie. Is that the support or the confidence?

   <details><summary>Answer</summary>
   The support: it is the share of all films of the era that carry the three genres together, with no condition
   on any of them.
   </details>

2. **O6** What does "Comedy + TV Movie → Romance, confidence 0.80, lift 8" say?

   <details><summary>Answer</summary>
   That 80 % of the post-pandemic films tagged Comedy and TV Movie are also Romance. That is 8 times the share of
   Romance among all films of the era, which is what we would expect if the genres were independent.
   </details>

## 7. Grouping the films (week 7: k-means)

![Inertia and silhouette for k from 2 to 8.](../../M3_pipeline/results/figures/k_selection.png)

**The idea.** The k-means algorithm puts n points into k groups by repeating two steps: give each point to its
nearest centre, then move each centre to the mean of its points. Features are standardised first: otherwise the
distances would follow the feature with the largest unit. The number of groups is chosen with two measures. The
silhouette says how well a point sits in its group; the adjusted Rand index (ARI) says how stable the groups are
across random starts.

**Like you're five.** Children stand in a playground. Seven teachers stand somewhere; every child walks to the
nearest teacher; each teacher moves to the middle of her children; again, until nobody moves.

**What we did.** We clustered the 52 006 films that have a genre. Each has 21 features: the 19 genres as 0 or 1,
the log of popularity and the log of votes, all standardised. Two groups gave the best silhouette (0.300), but they
only split little-voted films from widely voted ones, which says nothing about genres. Seven groups are the most
stable choice above two (ARI 0.762), and each has a leading genre, so each got a name:

| Cluster | Films |
|---|---|
| Little-seen drama and comedy | 24 641 |
| Documentaries and music films | 11 243 |
| Thrillers and horror | 5 835 |
| Romantic films | 4 989 |
| Crime dramas | 2 739 |
| Family adventure and animation | 1 978 |
| War and history dramas | 581 |

The era is not a feature: we count each era's films in each cluster afterwards. The mix barely moves. The
chi-squared test gives p = 4e-23, but Cramér's V, the strength from 0 to 1, is 0.036.

> **Trap:** p = 4e-23, so the era changes the clusters a lot.
> **Why not:** a p-value only says the difference is not zero; with 52 006 films even a tiny difference is
> significant. Cramér's V measures how big it is, and 0.036 is negligible.

### Check yourself

1. **O7** Why not keep k = 2, which has the best silhouette?

   <details><summary>Answer</summary>
   Because it splits films by audience, 42 900 little-voted against 9 106 widely voted, while our question is about
   genres. Seven is the most stable choice above two, and each of its seven groups has a leading genre.
   </details>

2. **O7** Why is the era kept out of the features?

   <details><summary>Answer</summary>
   Because we want to test whether the eras differ. With the era inside, the clusters would split on it by
   construction, so we cluster without it and count each era's films in each cluster afterwards.
   </details>

## 8. Checking our own choice of films

![Each genre's change after the pandemic in our top lists against all releases; on the dashed line the two agree.](../../M3_pipeline/results/figures/survival_control.png)

**The idea.** Survival bias: a sample selected by what survives today misrepresents the past. A ranking measured
once mixes the era of a film with its age, so a comparison over time needs a control that does not depend on that
ranking.

**Like you're five.** In grandma's attic you find only the toys that were never thrown away. You would think every
child loved teddy bears, because the broken plastic toys are gone.

**What we did.** Popularity was measured in 2026: a 2018 film is ranked at age 8, a 2023 film at age 3, so the old
years keep only the films that lasted. We asked TMDB how many films of each genre were released each year, whatever
their popularity: 270 cached requests, same endpoint, same years, same scope. Then we compared each genre's change
in our lists with its change among all releases.

- The two changes agree in direction for 16 of 19 genres, with a correlation of 0.88: the shifts agree in
  direction, a sign rather than a proof.
- Our lists exaggerate the growing genres (Thriller, Comedy, Drama, Horror) by 0.7 to 1.1 points.
- Romance, Crime and Animation flip sign: for them, our first result was the selection.
- Among all releases, documentaries (32.9 %) and animation (9.1 %) peak during the pandemic.

> **Trap:** counting all releases changes our scope.
> **Why not:** the scope fixes the films, the years and the source; the count asks the same endpoint about the
> same years and films, and only reads TMDB's total, so it measures our scope rather than widening it.

### Check yourself

1. **O8** Why does a ranking taken in 2026 favour certain genres in old years?

   <details><summary>Answer</summary>
   Because a 2018 film had eight years to be forgotten, so only genres that keep an audience stay in the 2026 top
   list. A 2023 film can still be there from its release, so era and age are mixed.
   </details>

2. **O8** Name one genre whose result flipped once all releases were counted.

   <details><summary>Answer</summary>
   Romance: it grows by 0.20 points in our top lists but falls by 0.76 among all releases, so its growth came from
   which films are still popular, not from what was released.
   </details>

## 9. What we learned

1. **Data hides its gaps.** Pandas saw no missing value; there were 26 901. Check what a 0 or an empty list means.
2. **With a lot of data, everything is significant.** Report the strength (V = 0.036), not only the p-value.
3. **A list ranked today is not a fair sample of the past.** Compare it with the whole population.
4. **An API's answer changes.** Two pulls of the same question differed by 6 301 films: cache everything.

## Key points

- You can state our scope word for word, and say that one row is one film, 60 000 in all (O1).
- You can explain pagination, retries with backoff, the cache and the key in `.env` (O2).
- You can find the four placeholders and say why the unrated films are missing at random (O3).
- You can justify each cleaning decision with its rows, from 60 000 films to 53 276 (O4).
- You can explain the film-genre table and its anti-join checks (O5).
- You can read support, confidence and lift on "Comedy + TV Movie → Romance, 0.80, lift 8" (O6).
- You can explain k = 7, the seven names, and why V = 0.036 matters more than p = 4e-23 (O7).
- You can explain the survival bias and what the count of all releases showed (O8).

## See also

- [The script of the defence](defence_script.pdf), slide by slide, and [the likely questions](../defence_questions.md).
- [The pipeline notebook](../../M3_pipeline/pipeline_notebook.ipynb), where every number here is computed.
- [The data card](../../data_card.md) and [the decisions](../../decisions/README.md).

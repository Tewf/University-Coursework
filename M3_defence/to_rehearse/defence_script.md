# Defence script

Ten slides, five minutes:

- Mohamed opens with slide 1;
- Yousra presents the scope, the datasets and the cleaning (slides 2 to 5) in her own words, about 2 minutes;
- Mohamed presents the rest (slides 6 to 10), about 2 minutes 35 at 140 words a minute.

A line in [brackets] is a gesture, not said.

## Slide 1: Genre popularity before, during and after the pandemic

**Mohamed** · 0:15

The opening of slide 1 in [defence_script_reworked.md](defence_script_reworked.md). The slide shows the title, both names and the course; the subtitle carries the claim with its number:
no genre's share moved by more than 2.5 points.

## Slide 2: Scope

**Yousra** · 0:25

Her own words. The slide shows the registered scope: films released 2018 to 2023, mined to contrast the pre-, mid- and
post-pandemic eras.

## Slide 3: Datasets

**Yousra** · 0:30

Her own words. The slide shows the main table: the 10 000 most popular films per year, 60 000 rows, 10 columns.
Beside it are the two helpers: TMDB's 19 genres, and the release counts per genre and year (126 rows).

## Slide 4: Cleaning: what the raw table hides

**Yousra** · 0:25

Her own words. The slide shows the placeholders pandas misses: 7 994 empty genre lists, 26 901 films with no vote,
4 668 blank overviews, 301 films in language `xx`, and 6 films with a repeated genre id.

## Slide 5: Cleaning: the steps

**Yousra** · 0:25

Her own words. The slide shows the logged steps (duplicates, release dates, outliers flagged, films with no genre and
no vote dropped, logs of the skewed counts) and the clean shape: 53 276 films, 15 columns.

## Slide 6: Frequent itemsets

**Mohamed** · 0:40

With the clean table, we mine.

A frequent itemset is a set of genres that appear together on many films.

We counted them per era in DuckDB, with a support of 2 percent for pairs and 1 percent for triples. Apriori finds
exactly the same 37 itemsets.

[point at the brown line] Horror and thriller go together in every era.

[point at the orange line] The new one is the romantic TV comedy: 0.35 percent of films before the pandemic, 2
percent after.

[point at the hollow dot] Before the pandemic it is under the 1 percent floor, so it is not listed in that era.

[point at the box] After the pandemic, 80 percent of comedy TV movies are also romances: a lift of 8, eight times what
chance would give.

## Slide 7: k-means on genres, popularity and votes

**Mohamed** · 0:35

Our second method is the week 7 k-means.

Each film is described by its 19 genres, its log popularity and its log votes, standardised.

k = 2 scored best but only split films by audience, so we kept k = 7 and named each cluster after its genres.

The era is not a feature: we count each era's films afterwards.

[point along the three bars] The bars barely move. Only thrillers and horror grow, from 10 to 13 percent.

Cramér's V is 0.036: negligible.

Popularity and votes grow with a film's age, so the cluster names carry part of the age effect.

## Slide 8: Our check

**Mohamed** · 0:40

Then we checked our own selection.

[point at the projector] Popularity is measured today, in 2026. A 2018 film is ranked at age 8, a 2023 film at age 3.
Old years keep only the films that lasted.

So we counted every film released per genre and year, whatever its popularity, inside the same scope.

[point at Thriller] Orange is our lists, brown is all releases.

16 of 19 genres shift the same way in both, so the shifts agree in direction, but our lists exaggerate them. [point at
Romance, Crime and Animation] For these three the sign flips.

## Slide 9: Lessons learned

**Mohamed** · 0:35

Four lessons.

First, a complete table can hide its gaps: an average of 0 meant that nobody voted.

Second, with 52 000 films every test is significant, so we report the strength, not the p-value.

Third, a list ranked today is not a sample of the past: compare it with all releases.

Fourth, an API's answer changes: two pulls of the same query differed by 6 301 films, so we cache every response.

## Slide 10: Conclusion

**Mohamed** · 0:15

So between 2018-19 and 2022-23, no genre's share among the most popular films moved by more than 2.5 points. The
romantic TV comedy grew almost six times, and our own selection exaggerated the shifts.

Thank you. We are happy to take your question.

## Where each number of slides 6 to 10 comes from

| Number | Source |
|---|---|
| supports 2 % and 1 %, the 37 itemsets, Apriori | `itemsets_by_era.csv` has 37 rows (10, 10, 17 per era); the notebook asserts Apriori's itemsets equal them |
| 0.35 %, 1.07 %, 1.99 % | `itemsets_by_era.csv`; 0.35 % recomputed from the cleaned Parquet, under the threshold |
| confidence 0.80, lift 8 | `association_rules_by_era.csv`, post, Comedy + TV Movie -> Romance (0.803, 8.024) |
| 10 % to 13 % | `cluster_by_era.csv`, Thrillers and horror (0.104 to 0.127) |
| k = 2, k = 7 | `k_selection.csv` (silhouette 0.300 and 0.190) |
| Cramér's V 0.036 | `pipeline_notebook.ipynb`, the cluster-by-era test |
| the paired bars, 16 of 19, the 3 flips | `survival_control.csv`: signs agree for 16 genres; Romance +0.20 against -0.76, Crime -0.10 against +0.25, Animation -0.54 against +0.32 |
| 2.5 points at most | `survival_control.csv`, `top_change_pp`: Thriller +2.52, the largest |
| almost six times | 0.35 % to 1.99 % (`itemsets_by_era.csv` and the recomputed 0.35 %) |
| 52 000 films | films with at least one genre: 17 330 + 17 113 + 17 563 |
| 6 301 films | `decisions/0001-keep-one-raw-pull.md`: merging the two pulls gives 66 301 films, 6 301 more than one pull |

# Defence script, reworked deck

Nine slides, about four minutes. Yousra presents slides 1 to 4, a draft of 213 words for her to change as she likes,
about 1 minute 30; Mohamed presents slides 5 to 9, 359 words, about 2 minutes 35. A line in [brackets] is a gesture, not
said. The original deck and its script are `to_present/defence_deck.pdf` and `defence_script.md`.

## Slide 1: Genre popularity before, during and after the pandemic

**Yousra** · 0:15

Good afternoon. We are Yousra and Mohamed.

Our question: did the pandemic change the genres of popular films on TMDB?

Our answer: no genre's share moved by more than 2.5 points, and part of what moved came from how the films were
selected.

## Slide 2: Scope and data: TMDB's most popular films, in three eras

**Yousra** · 0:35

Our scope, as registered: films released from 2018 to 2023, one row per film.

[point at the three boxes] We compare three eras: before, during and after the pandemic.

[point at the main table] For each year we take the 10 000 most popular films: 60 000 films.

[point at the two other tables] Two helpers: TMDB's 19 genres, and how many films were released per genre and year,
whatever their popularity. Mohamed uses that one at the end.

## Slide 3: What we did: the course pipeline, end to end

**Yousra** · 0:30

We followed the course's pipeline in its order.

[point along the boxes] Acquire from the API, store as Parquet, explore, clean, relate the tables in DuckDB, then mine
with itemsets and k-means.

[point at the orange box] The orange box is the check we added on our own selection.

Every response is cached, so the pull reruns offline, and the key stays in a .env file.

## Slide 4: Cleaning: the gaps hid behind placeholders

**Yousra** · 0:45

Pandas found no missing value, because they hide behind placeholders.

[point at the top bar] An average of 0 means nobody voted: 26 901 films, 45 percent. Their rating becomes missing.

[point at the brown bars] An empty genre list and a popularity outlier are flagged, not removed.

[point at the dark bar] Only films with no genre and no vote are dropped: nothing is left to mine. We keep 53 276
films.

## Slides 5 to 9: Mohamed

Unchanged: the words of slides 6 to 10 in [defence_script.md](defence_script.md), which also says where each number
comes from. Slide 4's numbers are in `M3_pipeline/results/tables/cleaning_decisions.csv`.

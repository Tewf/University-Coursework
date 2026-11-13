# Defence script, reworked deck

Nine slides, in the order of the professor's mail of 9 November:

- the scope and dataset: slide 2;
- what has been done, cleaning and mining: slides 3 to 7, cleaning first, then the pipeline that leads to the mining;
- the lessons learned: slide 8.

Each of those slides names its part, top left. The slot is exactly 5 minutes; the words take about four, the rest is
pointing and the hand-over.

| Who | Slides | Words | Time |
|---|---|---|---|
| Yousra | 2 scope and data, 3 cleaning | a draft of 144, hers to change | about 1:01 |
| Mohamed | 1 title, 4 pipeline, 5 to 9 | 506 | about 3:36 |

A line in [brackets] is a gesture, not said. The original deck and its script are `to_present/defence_deck.pdf` and
`defence_script.md`.

## Slide 1: Genre popularity before, during and after the pandemic

**Mohamed** · 0:15

Good afternoon. We are Mohamed and Yousra.

Our question: did the pandemic change the genres of popular films on TMDB?

Our answer: no genre's share moved by more than 2.5 points, and part of what moved came from how the films were
selected. Yousra presents our scope and our data.

## Slide 2: Scope and data: TMDB's most popular films, in three eras

**Yousra** · 0:35

Our scope, as registered: films released from 2018 to 2023, one row per film.

[point at the three boxes] We compare three eras: before, during and after the pandemic.

[point at the main table] For each year we take the 10 000 most popular films: 60 000 films.

[point at the two other tables] Two helpers: TMDB's 19 genres, and how many films were released per genre and year,
whatever their popularity. Mohamed uses that one at the end.

## Slide 3: Cleaning: the gaps hid behind placeholders

**Yousra** · 0:45

Pandas found no missing value, because TMDB writes 0, an empty list or 'xx' where nothing is known.

[point at the first row] An average of 0 with no vote means nobody voted: 26 901 films. We set it to NaN.

[point at the next two rows] The language 'xx' becomes 'unknown', and a genre listed twice is kept once.

[point at the brown bars] An empty genre list and a popularity outlier are flagged, not removed.

[point at the dark bar] Only films with no genre and no vote are dropped: nothing is left to mine. We keep 53 276
films.

## Slide 4: What we did: the course pipeline, end to end

**Mohamed** · 0:25

Thank you, Yousra.

[point at the first four boxes] What Yousra showed is the first half of the course's pipeline: acquire, store,
explore, clean.

[point at DuckDB] Then we relate the tables in DuckDB and mine them, with itemsets and k-means.

[point at the orange box] And we check our own selection.

## Slides 5 to 9: Mohamed

Unchanged: the words of slides 6 to 10 in [defence_script.md](defence_script.md), which also says where each number
comes from. Slide 4's numbers are in `M3_pipeline/results/tables/cleaning_decisions.csv`.

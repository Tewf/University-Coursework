# Defence: who says what, and the likely questions

For both of us. Friday 13 November, room F109: the last course (frequent itemset mining) at 13:30, the presentations
from 14:45, in the order the professor sent. We present from the Canva deck; its copy here is
`to_present/defence_deck.pdf` (rebuild with `bash M3_defence/build/build_deck.sh`).

Every term used here is defined in [the explanation of the project](to_rehearse/project_explained.md).

**What the professor asks:** exactly 5 minutes; the scope and dataset, what was done (cleaning, mining), the lessons
learned; both of us present; then at most **one question**, answered **within one minute**.

**The point, said first and last:** between 2018-19 and 2022-23, no genre's share among TMDB's most popular films
moved by more than 2.5 points. Part of what moved is only which films are still watched in 2026.

## The five minutes

- **The script:** [defence_script.pdf](to_rehearse/defence_script.pdf), each slide beside its speaker's words and
  time, with pointing cues in grey brackets; the text is [defence_script.md](to_rehearse/defence_script.md).
- **Yousra:** the scope, the dataset and the cleaning.
- **Mohamed:** the rest: the opening, the pipeline, frequent itemsets, k-means, our check, the lessons, the conclusion.
- **Which slides:** in the reworked deck Yousra has slides 2 and 3; in the original deck, slides 2 to 5.
- **Short of time:** shorten the k-means slide, never the check or the lessons.

## Likely questions

One question at most, one minute to answer: repeat it, give the first sentence below, add the number, stop. Whoever
presented that part answers. The deck has no backup slide: the answers stand on their own.

| Question | Answer in one or two sentences |
|---|---|
| Why k = 7, when k = 2 scores better? | k = 2 splits films by audience (42 900 little-voted against 9 106 widely voted), not by genre, which is our question; 7 is the most stable k above 2 (ARI 0.762) and every cluster has a leading genre. |
| Your silhouette is 0.19: are the clusters real? | They overlap: they are regions of a continuum, not islands. They are stable across seeds, and each is named by its leading genre, which is what we use them for. |
| Why is era not a feature? | We want to know whether eras differ, so we cluster without the era and count each era's films in each cluster afterwards; with era inside, the clusters would split on it by construction. |
| p = 4e-23: so the era matters? | With 52 000 films any difference is significant; Cramér's V, the strength, is 0.036, which is negligible. |
| What do you mean by survival? | Popularity is measured on one day in 2026, so a 2018 film is ranked at age 8 and a 2023 film at age 3: era and age are one variable, and old years keep only the films that lasted. |
| How do you know the shifts are not only that? | We counted every film released per genre and year, whatever its popularity: the shifts agree in direction for 16 of 19 genres, but our lists exaggerate the growing ones by 0.7 to 1.1 points. |
| Isn't that a change of scope? | No: same endpoint, same films, same years; only TMDB's count, `total_results`. The registered scope is unchanged. |
| Why treat a rating of 0 as missing? | TMDB writes an average of 0 when nobody voted: 26 858 of the 26 941 films averaging 0 have no vote. We key on `vote_count` = 0, not on the average, because 43 films with no vote still carry an average (some even 10), a source inconsistency; 83 films averaging 0 with votes are kept. |
| Is the missingness random? | Missing at random given observed columns: the unrated share depends on language (62.7 % of Portuguese films, 36.5 % of French) and rises with the year. |
| Why drop the 6 724 films? | No genre and no votes: nothing is left to mine but a popularity score. Films with only one of the two are kept and flagged. |
| Why only 10 000 a year? | TMDB serves 500 pages of 20 per query; a year holds 40 000 to 55 000 releases, so we have its most popular fifth, and say so. |
| Is the pull reproducible? | Every response is cached, so the notebook reruns offline. A second pull of the same query shared 53 699 of 60 000 films, the differences below rank 5 000; we keep one. |
| How are the itemsets computed? | Self-joins in DuckDB on the film-genre table, per era, with a minimum support of 2 % for pairs and 1 % for triples. |
| Why not Apriori? | We checked: mlxtend's Apriori finds the same 37 itemsets with the same supports, in all three eras. With 19 genres and itemsets of 2 or 3, the self-joins are exact and cheap. |
| What does the 0.80 mean? | Confidence: after the pandemic, 80 % of films tagged Comedy and TV Movie are also Romance; lift 8 means 8 times more than if the genres were independent. |
| Personal data? | None: no accounts, reviews or tracking; titles and overviews are dropped at cleaning. |
| Does TMDB allow this? | Non-commercial use only; caches kept at most 6 months, so ours go by 2027-04-03. The terms forbid ML or AI based applications; we build none, and we ask you to confirm that reading. |

## Before the lab

- Run the talk once aloud, timed, in front of each other: it fits in 5 minutes with margin.
- Point at each part of a figure as you name it; say the sentence, the screen keeps only its terms.
- Open the Canva deck once on the laptop we present from. With no internet, present `to_present/defence_deck.pdf`.

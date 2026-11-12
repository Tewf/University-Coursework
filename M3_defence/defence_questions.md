# Defence: who says what, and the likely questions

For both of us. Friday 13 November, room F109: the last course (frequent itemset mining) at 13:30, the presentations
from 14:45, in the order the professor sent. The deck is `to_present/defence_slides.slides.html` (rebuild it with
`bash M3_defence/build/build_slides.sh`); press **S** in it for the speaker notes, **→** to reveal the next point.

Every term used here is defined in [the explanation of the project](to_rehearse/project_explained.md).

**What the professor asks:** exactly 5 minutes; the scope and dataset, what was done (cleaning, mining), the lessons
learned; both of us present; then at most **one question**, answered **within one minute**.

**The point, said first and last:** the pandemic barely moved the genre mix of popular films on TMDB, and part of
what moved is only which films are still watched in 2026.

## The five minutes

- **The script:** [defence_script.pdf](to_rehearse/defence_script.pdf), five A4 pages, each slide beside its speaker's
  words and time, with pointing cues in grey brackets; also [the HTML](to_rehearse/defence_script.html) and
  [the text](to_rehearse/defence_script.md). All three come from the deck's notes, so they match it.
- **Mohamed:** the opening, the scope and dataset, the pipeline, the control, lessons 3 and 4, the close.
- **Yousra:** cleaning, frequent itemsets, k-means, lessons 1 and 2.
- **Short of time:** shorten the itemsets slide, never the control or the lessons.

## Likely questions

One question at most, one minute to answer: repeat it, give the first sentence below, add the number, stop. Whoever
presented that part answers. The backup slides follow the Questions slide.

| Question | Answer in one or two sentences | Backup |
|---|---|---|
| Why k = 7, when k = 2 scores better? | k = 2 splits films by audience (42 900 little-voted against 9 106 widely voted), not by genre, which is our question; 7 is the most stable k above 2 (ARI 0.762) and every cluster has a leading genre. | k = 7 |
| Your silhouette is 0.19: are the clusters real? | They overlap: they are regions of a continuum, not islands. They are stable across seeds, and each is named by its leading genre, which is what we use them for. | k = 7 |
| Why is era not a feature? | We want to know whether eras differ, so we cluster without the era and count each era's films in each cluster afterwards; with era inside, the clusters would split on it by construction. | |
| p = 4e-23: so the era matters? | With 52 000 films any difference is significant; Cramér's V, the strength, is 0.036, which is negligible. | |
| What do you mean by survival? | Popularity is measured on one day in 2026, so a 2018 film is ranked at age 8 and a 2023 film at age 3: era and age are one variable, and old years keep only the films that lasted. | snapshot |
| How do you know the shifts are not only that? | We counted every film released per genre and year, whatever its popularity: the shifts agree in direction for 16 of 19 genres, but our lists exaggerate the growing ones by 0.7 to 1.1 points. | |
| Isn't that a change of scope? | No: same endpoint, same films, same years; only TMDB's count, `total_results`. The registered scope is unchanged. | |
| Why treat a rating of 0 as missing? | TMDB writes an average of 0 when nobody voted: 26 858 of the 26 941 films averaging 0 have no vote. We key on `vote_count` = 0, not on the average, because 43 films with no vote still carry an average (some even 10), a source inconsistency; 83 films averaging 0 with votes are kept. | |
| Is the missingness random? | Missing at random given observed columns: the unrated share depends on language (62.7 % of Portuguese films, 36.5 % of French) and rises with the year. | MAR |
| Why drop the 6 724 films? | No genre and no votes: nothing is left to mine but a popularity score. Films with only one of the two are kept and flagged. | |
| Why only 10 000 a year? | TMDB serves 500 pages of 20 per query; a year holds 40 000 to 55 000 releases, so we have its most popular fifth, and say so. | snapshot |
| Is the pull reproducible? | Every response is cached, so the notebook reruns offline. A second pull of the same query shared 53 699 of 60 000 films, the differences below rank 5 000; we keep one. | two pulls |
| How are the itemsets computed? | Self-joins in DuckDB on the film-genre table, per era, with a minimum support of 2 % for pairs and 1 % for triples. | Apriori |
| Why not Apriori? | We checked: mlxtend's Apriori finds the same 37 itemsets with the same supports, in all three eras. With 19 genres and itemsets of 2 or 3, the self-joins are exact and cheap. | Apriori |
| What does the 0.80 mean? | Confidence: after the pandemic, 80 % of films tagged Comedy and TV Movie are also Romance; lift 8 means 8 times more than if the genres were independent. | Apriori |
| Personal data? | None: no accounts, reviews or tracking; titles and overviews are dropped at cleaning. | terms |
| Does TMDB allow this? | Non-commercial use only; caches kept at most 6 months, so ours go by 2027-04-03. The terms forbid ML or AI based applications; we build none, and we ask you to confirm that reading. | terms |

## Before the lab

- Run the talk once aloud, timed, in front of each other: it fits in 5 minutes with margin.
- Point at each part of a figure as you name it; say the sentence, the screen keeps only its terms.
- Open the HTML once on the lab machine or a laptop with internet: reveal.js loads from a CDN. With no internet,
  present `to_present/defence_slides.pdf`: one page per reveal step.

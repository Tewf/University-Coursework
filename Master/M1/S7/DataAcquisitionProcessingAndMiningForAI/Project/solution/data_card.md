# Data card: film releases on TMDB, 2018-2023

Authors: Mohamed Ali Tewfik Hamlil, Yousra Amachat  
Scope: Movies released between 2018 and 2023 to mine and contrast how specific genre popularities evolved across the pre-pandemic, mid-pandemic, and post-pandemic eras.

## Source
TMDB API v3: `/discover/movie` (films, release counts), `/genre/movie/list` (19 genre names).

## Collection method & dates
Each year is paged by `popularity.desc`, up to TMDB's 500 pages of 20: films pulled by 2026-10-05. Release counts (2026-11-11): `total_results` per year and genre, by month above TMDB's 20 001 ceiling.

## Scope & size
One row is one film: each year's 10 000 most popular on the pull date, 60 000 × 10, cleaned to 53 276 × 15. They are 19 to 24 % of the 84 000 to 104 000 releases TMDB counts per era. The counts cover the same years and genres.

## Schema
| Column | Data type | Meaning |
|---|---|---|
| `id` | int64 | TMDB's unique identifier of the film. |
| `title` | string (object) | Title of the film as TMDB shows it. |
| `adult` | boolean | TMDB's adult-content flag; false for all 60 000 films. |
| `genre_ids` | object (list of int) | The film's TMDB genre ids, possibly none; names from `/genre/movie/list`. |
| `original_language` | string (object) | ISO 639-1 code of the original language; `xx` where TMDB has none (301 films). |
| `release_date` | string (object) | Primary release date, `YYYY-MM-DD`; its year sets the era. |
| `overview` | string (object) | Plot synopsis; may be empty. |
| `popularity` | float64 | TMDB's score on the pull date, from the day's votes, views, favourites and watchlist additions, the release date, the total votes and the previous score. |
| `vote_average` | float64 | Mean user rating from 0 to 10; 0 when there is no vote. |
| `vote_count` | int64 | Number of user votes. |

Cleaned: adds `year`, `era` (pre 2018-19, mid 2020-21, post 2022-23), logs and four flags; drops the text.

| Finding | Decision | Rows |
|---|---|---|
| 0 votes (44.8 %): an average of 0 means none | `vote_average` missing, flagged | 26 901 |
| empty genre list (13.3 %) | flagged; out of itemsets, clusters | 7 994 |
| no genre and no votes | dropped: nothing to mine | 6 724 |
| popularity past the IQR fences | flagged, kept | 5 082 |
| `xx` language; repeated genre id; `adult` constant | `unknown`; deduplicated; dropped | 301; 6 |

Mining: genre one-hots, `log_popularity`, `log_votes`, standardised; k-means, k = 7, seed 42.

## Known biases & limitations
- **Survival.** Ranked by 2026 popularity, old years keep the films that lasted. Against all releases, shifts agree in direction for 16 of 19 genres, but the top lists exaggerate the growing ones by 0.7 to 1.1 points. The tail is unstable: a second pull shared 53 699 of 60 000 ids.
- **Ratings, language.** Unrated films rise steadily, 39.7 % (2018) to 49.8 % (2023), with no 2020-21 bump; 50.7 % are English.

## License / ToS
TMDB API Terms of Use (2023-10-20): non-commercial only (§2.A); no cache past 6 months (§1.C): data deleted by 2027-04-03; no ML or AI based application (§1.C): none is built. "This project uses TMDB and the TMDB APIs but is not endorsed, certified, or otherwise approved by TMDB."

## GDPR note
No personal data: no accounts, reviews or tracking, ratings are aggregates; titles and overviews (public work only) are dropped at cleaning.

# Data card — film releases on TMDB, 2018–2023

Pair: Mohamed Ali Tewfik Hamlil, Yousra Amachat · Source: TMDB API ·
Registered scope : We choose to work on movies and we will work with these features : the id, title of movies, adult status, movie’s genre, original language, release date, overview and popularity indices, and user voting metrics of major movies released between 2018 and 2023 to mine and contrast how specific genre popularities evolved across the pre-pandemic, mid-pandemic, and post-pandemic eras.

## Source

TMDB, endpoint `GET /3/discover/movie` (API v3, key authentication). Genre
names will come from `GET /3/genre/movie/list`.

## Collection method & dates

[`acquire_movies.py`](acquire_movies.py) with
`requests`: one query per release year, sorted by popularity, paginated
page by page up to TMDB's limit of 500 pages, every response cached in
`data/cache/`, retried with backoff on 429 and 5xx. API v3. Pulled on
2026-10-03, finished by 12:17;
the counts and what the API reported per year are in
[`acquisition_log.json`](acquisition_log.json).

## Scope & size

Films with a primary release year from 2018 to 2023, adult content
requested. 60 000 records × 10 columns: the 10 000 most popular films of each
year, which is the page cap, not the number of films, the API reports
20 001 for each year. 

## Schema

| Column | Type | Meaning |
|---|---|---|
| `id` | int | TMDB film id (one appears twice) |
| `title` | text | title in the query's language |
| `adult` | bool | adult flag; false on every row |
| `genre_ids` | list of int | TMDB genre ids, empty for 13 % of rows |
| `original_language` | text | ISO 639-1 code; `en` for half the rows |
| `release_date` | text | `YYYY-MM-DD` |
| `overview` | text | synopsis; empty for 8 % of rows |
| `popularity` | float | TMDB's popularity score on the pull date |
| `vote_average` | float | mean user rating, 0–10; 0 when there are no votes |
| `vote_count` | int | number of user ratings; 0 for 45 % of rows |

## Known biases & limitations

- **Popularity cut**: each year keeps its 10 000 most popular films out of
  more than 20 000, so obscure releases are under-represented, and any
  conclusion is about popular films.
- **Popularity is a snapshot** from the pull date: recent years are favoured
  by recency, older ones by accumulated attention.
- **Ratings are mostly missing**: 45 % of films have no vote, so
  `vote_average` is undefined for them, not 0.
- **Language**: English-language films are half the data.
- **Pagination drift**: the order shifts while it is paged through; one film
  was returned twice.

## License / ToS

TMDB API terms of use: *to check against the current terms and quote here
what they permit for a non-commercial university project, and the
attribution TMDB asks for.* The data is not redistributed: the course
receives only shapes and code, and the raw files stay on our machines.

## GDPR note

No user data is collected: no accounts, reviews or reviewer names, and vote
counts and averages are aggregates. Titles and synopses may name public
figures (directors, actors) in their professional capacity; no field
identifies a private individual. *Confirm after cleaning that no text field
is kept beyond what the mining step uses.*

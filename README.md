# Acquire, clean and mine: films released 2018-2023 on TMDB

Mohamed Ali Tewfik Hamlil and Yousra Amachat, M1 AI, Data Acquisition, Processing and Mining for AI.

One row is one film. We pull each year's 10 000 most popular films from TMDB's `/discover/movie`, clean them,
and mine how the genre mix differs between the pre-, mid- and post-pandemic eras (2018-19, 2020-21, 2022-23).

## Layout

| File | Role | Milestone |
|---|---|---|
| `acquire_movies.py` | the pull: paging, retries, one cached JSON per response, the Parquet files and the log; also the genre names and the count of all releases per genre and year | M1 |
| `acquisition_log.json` | what was asked, when, and what came back | M1 |
| `shapes.txt` | the shape of each Parquet file | M1 |
| `notebooks/eda_m2.ipynb` | exploratory notebook | M2 |
| `data_card.md` | one-page data card | M2, M3 |
| `notebooks/pipeline.ipynb` | raw Parquet to results: cleaning, DuckDB, itemsets, k-means | M3 |
| `results/` | tables and figures written by `notebooks/pipeline.ipynb` | M3 |
| `submissions/M1/` | the files handed in for M1, as handed in | M1 |
| `decisions/` | the choices that had alternatives, one record each | |
| `data/cache/`, `data/raw/`, `data/processed/` | API responses, raw Parquet, cleaned Parquet: never submitted | |

## Running it

Python 3.12 with pandas, pyarrow, duckdb, scikit-learn, scipy, seaborn and jupyter (the course's `environment.yml`).

```bash
python acquire_movies.py          # rereads data/cache; asks for a key only if a page is missing
jupyter nbconvert --to notebook --execute --inplace notebooks/pipeline.ipynb   # or Run All
```

A key is needed only for a page missing from `data/cache/`. It is read from `TMDB_API_KEY`, else from `.env`
(copy `.env.example`), else typed in. `.env` is ignored by git.

The notebooks find the project root themselves, from `notebooks/` or from here.

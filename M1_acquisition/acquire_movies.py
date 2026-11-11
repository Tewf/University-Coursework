"""M1 acquisition: films released 2018-2023, from TMDB's /discover/movie.

Follows Lab 3: three functions -- `http_get` (retries with backoff),
`cached_get` (one JSON file per response on disk) and one paginating loop,
`movies_extraction` -- then the raw Parquet, a round-trip check, its shape
and the acquisition log.

Usage, from any folder:

    python M1_acquisition/acquire_movies.py

The key is read from the TMDB_API_KEY environment variable, else from the
project's .env file (see .env.example), else typed in once. It is needed only
for a page missing from data/cache: a rerun on a full cache sends no request
and asks for no key.

Outputs: data/raw/movies_raw_dataset.parquet, data/raw/genres.parquet,
data/raw/genre_year_counts.parquet (the control: films released per year and
genre, whatever their popularity), shapes.txt, acquisition_log.json.
"""

import getpass
import hashlib
import json
import os
import random
import time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

# What is asked. Changing any of these changes the cache names, so the pull
# would start again from page 1.
BASE_URL = "https://api.themoviedb.org/3/discover/movie"
GENRE_URL = "https://api.themoviedb.org/3/genre/movie/list"
N_GENRES = 19  # TMDB's movie genre list
COUNT_CAP = 20_000  # TMDB reports at most 20 001 results for one query: count by month above it
API_VERSION = "3"
YEARS = range(2018, 2024)
SORT_BY = "popularity.desc"
INCLUDE_ADULT = "true"
MAX_PAGES = 500  # TMDB serves no page beyond 500 for one query

POLITE_DELAY = 0.3  # seconds, after each request that really went out
USER_AGENT = "M1-AI-MovieTrends-Project (yousra.amachat@etu.univ-grenoble-alpes.fr)"
HEADERS = {"User-Agent": USER_AGENT, "Accept": "application/json"}

COLUMNS = ["id", "title", "adult", "genre_ids", "original_language",
           "release_date", "overview", "popularity", "vote_average", "vote_count"]

SCOPE = ("Our dataset collects the 10,000 most popular movies for each year "
         "from 2018 to 2023. We download this data by requesting 500 pages of "
         "20 movies per page from TMDB. The search includes adult films, but "
         "none were returned in our results.")

HERE = Path(__file__).resolve().parent          # M1_acquisition/: the script, its log and shapes
PROJECT = HERE.parent                            # the project root: .env and data/
ENV_FILE = PROJECT / ".env"
CACHE = PROJECT / "data" / "cache"
OUTPUT_FILE = PROJECT / "data" / "raw" / "movies_raw_dataset.parquet"
GENRES_FILE = PROJECT / "data" / "raw" / "genres.parquet"
COUNTS_FILE = PROJECT / "data" / "raw" / "genre_year_counts.parquet"
SHAPES_FILE = HERE / "shapes.txt"
LOG_FILE = HERE / "acquisition_log.json"

requests_made = 0
_api_key = None


def read_env_file(path=ENV_FILE):
    """Return the NAME=value pairs of a .env file as a dict.

    Blank lines and lines starting with # are skipped, and quotes around a
    value are removed. Returns {} if the file does not exist.
    """
    values = {}
    if path.exists():
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                name, value = line.split("=", 1)
                values[name.strip()] = value.strip().strip("'\"")
    return values


def api_key():
    """Return the TMDB API key, looked up once and only when first needed.

    Looked for in this order: the TMDB_API_KEY environment variable, the
    project's .env file, then typed in without echo (as in the labs). The key
    is never printed and never written to any file.
    """
    global _api_key
    if _api_key is None:
        _api_key = (os.environ.get("TMDB_API_KEY")
                    or read_env_file().get("TMDB_API_KEY")
                    or getpass.getpass("TMDB API key: "))
    return _api_key


def cache_key(url, params=None):
    """Return a short, stable file name for one (url, params) pair.

    The API key is not part of params, so a page fetched with one partner's
    key is found in the cache by the other.
    """
    payload = url + "|" + json.dumps(params or {}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def http_get(url, params, attempts=5):
    """GET url with params and the API key; return the parsed JSON body.

    Retries on network errors, 429 and 5xx: it waits Retry-After seconds when
    the server gives it, otherwise a random time up to 2**k seconds. Any other
    status raises at once. Raises RuntimeError after `attempts` failures.
    Messages never contain the URL, because the URL contains the key.
    """
    for k in range(attempts):
        try:
            r = requests.get(url, params={**params, "api_key": api_key()},
                             headers=HEADERS, timeout=10)
        except requests.RequestException as exc:
            status, retry_after = type(exc).__name__, 0
        else:
            if r.status_code == 200:
                return r.json()
            if r.status_code not in (429, 500, 502, 503, 504):
                raise RuntimeError(f"TMDB answered {r.status_code} {r.reason}")
            status = r.status_code
            try:
                retry_after = int(r.headers.get("Retry-After", 0))
            except ValueError:
                retry_after = 0

        if k + 1 < attempts:  # no sleep after the last attempt
            wait = retry_after if retry_after > 0 else random.uniform(0.5, 2 ** k)
            print(f"  {status} on attempt {k + 1}, sleeping {wait:.1f}s")
            time.sleep(wait)
    raise RuntimeError(f"gave up after {attempts} attempts on {url}")


def cached_get(url, params=None):
    """Return the JSON body for (url, params), from data/cache if it is there.

    A cache file that is not valid JSON is deleted and fetched again.
    Otherwise fetches it with http_get, saves it to the cache, counts it in
    requests_made, and waits POLITE_DELAY seconds -- only after a real request.
    """
    global requests_made
    path = CACHE / f"{cache_key(url, params)}.json"
    if path.exists():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:  # a pull cut off mid-write: fetch it again
            print(f"Removing corrupted cache file: {path.name}")
            path.unlink()

    requests_made += 1
    body = http_get(url, params)
    path.write_text(json.dumps(body))
    time.sleep(POLITE_DELAY)
    return body


def movies_extraction():
    """Page through every year in YEARS; return (films, per_year).

    films is the list of every result, in page order. per_year maps each year
    to the pages read, the films kept, and the totals TMDB reported. A year
    stops at an empty page, at its last page, or at MAX_PAGES.
    """
    all_movies, per_year = [], {}

    for year in YEARS:
        print(f"-> release year {year}")
        page, before = 1, len(all_movies)
        while True:
            params = {"primary_release_year": year, "sort_by": SORT_BY,
                      "page": page, "include_adult": INCLUDE_ADULT}
            data = cached_get(BASE_URL, params)
            results = data.get("results", [])
            if not results:
                break
            all_movies.extend(results)
            if page >= MAX_PAGES or page >= data.get("total_pages", 1):
                break
            page += 1

        per_year[str(year)] = {"pages_read": page,
                               "films": len(all_movies) - before,
                               "api_total_results": data.get("total_results"),
                               "api_total_pages": data.get("total_pages")}
    return all_movies, per_year


def genre_names():
    """Return TMDB's movie genres as a DataFrame of (id, name), one cached call.

    genre_ids in the films are numbers; this list gives their names.
    """
    body = cached_get(GENRE_URL, {"language": "en-US"})
    genres = pd.DataFrame(body["genres"])[["id", "name"]]
    assert len(genres) == N_GENRES, f"expected {N_GENRES} genres, got {len(genres)}"
    return genres


def count_films(year, with_genres=None):
    """Return (films released in year, split) as TMDB counts them, any popularity.

    One cached page-1 request reads total_results; with_genres filters on one
    genre id, or several joined by "|" (any of them). When the year's count
    reaches COUNT_CAP, the year is counted month by month and split is "month".
    """
    def total(params):
        params = {**params, "include_adult": INCLUDE_ADULT, "page": 1}
        if with_genres is not None:
            params["with_genres"] = with_genres
        return cached_get(BASE_URL, params)["total_results"]

    n = total({"primary_release_year": year})
    if n < COUNT_CAP:
        return n, "year"
    months = pd.date_range(f"{year}-01-01", periods=12, freq="MS")
    counts = [total({"primary_release_date.gte": m.strftime("%Y-%m-%d"),
                     "primary_release_date.lte": (m + pd.offsets.MonthEnd(0)).strftime("%Y-%m-%d")})
              for m in months]
    assert max(counts) < COUNT_CAP, f"a month of {year} reaches the count cap"
    return sum(counts), "month"


def genre_year_counts(genres):
    """Return the films released per year and genre, whatever their popularity.

    The control for the top-10 000 lists: their genre shares depend on 2026
    popularity, these counts do not. One row per (year, group), where group
    is a genre id, "any_genre" (films with at least one genre) or "all".
    """
    any_genre = "|".join(str(g) for g in genres["id"])
    rows = []
    for year in YEARS:
        print(f"-> counts {year}")
        groups = [(str(g), g) for g in genres["id"]] + [("any_genre", any_genre), ("all", None)]
        for group, with_genres in groups:
            n, split = count_films(year, with_genres)
            rows.append({"year": year, "group": group, "films": n, "counted_by": split})
    return pd.DataFrame(rows)


def retrieved_at(new_requests, *keys):
    """Return when one part of the data was fetched, as an ISO timestamp.

    Now, if that part sent new_requests > 0. Otherwise its data is the cache's,
    so the date already in the log under keys is kept (None if there is none).
    """
    if new_requests > 0 or not LOG_FILE.exists():
        return datetime.now(timezone.utc).isoformat(timespec="seconds")
    value = json.loads(LOG_FILE.read_text())
    for key in keys:
        value = value.get(key, {}) if isinstance(value, dict) else {}
    return value or None


def check_round_trip(df):
    """Read OUTPUT_FILE back and assert it matches df (Lab 3, exercise 7):
    same shape, the genre_ids lists intact, the same missing counts."""
    back = pd.read_parquet(OUTPUT_FILE)
    same_shape = back.shape == df.shape
    same_lists = all(list(a) == list(b) for a, b in zip(df["genre_ids"], back["genre_ids"]))
    same_missing = df.isna().sum().equals(back.isna().sum())
    print("shape round-trips   :", same_shape)
    print("list values survive :", same_lists)
    print("missing before/after:", same_missing)
    assert same_shape and same_lists and same_missing


def write_log(df, per_year, genres, counts, requests):
    """Write acquisition_log.json: what was asked, when, which API version,
    what came back, and the scope it amounts to. requests maps each part
    (films, genres, counts) to the requests it sent in this run."""
    log = {
        "source": BASE_URL,
        "api_version": API_VERSION,
        "asked": {"primary_release_year": f"{YEARS.start}-{YEARS.stop - 1}",
                  "sort_by": SORT_BY, "include_adult": INCLUDE_ADULT,
                  "pages_per_year": f"1-{MAX_PAGES}"},
        "retrieved_at": retrieved_at(requests["films"], "retrieved_at"),
        "requests_made_this_run": requests_made,
        "per_year": per_year,
        "collected": {"file": str(OUTPUT_FILE.relative_to(PROJECT)),
                      "rows": df.shape[0], "columns": df.shape[1],
                      "duplicate_ids": int(df["id"].duplicated().sum())},
        "genres": {"source": GENRE_URL,
                   "file": str(GENRES_FILE.relative_to(PROJECT)),
                   "rows": len(genres),
                   "retrieved_at": retrieved_at(requests["genres"], "genres", "retrieved_at")},
        "genre_year_counts": {
            "source": BASE_URL,
            "asked": "total_results of page 1, per release year and genre id, "
                     "with_genres=<id>, all ids joined by | (any_genre), or none (all); "
                     f"by month when a year reaches {COUNT_CAP}",
            "file": str(COUNTS_FILE.relative_to(PROJECT)),
            "rows": len(counts),
            "counted_by_month": sorted({f"{r.year}/{r.group}" for r in counts.itertuples()
                                        if r.counted_by == "month"}),
            "retrieved_at": retrieved_at(requests["counts"], "genre_year_counts", "retrieved_at")},
        "scope": SCOPE,
    }
    LOG_FILE.write_text(json.dumps(log, indent=2) + "\n")


def main():
    """Pull (or reread) the films, the genre list and the counts; write the Parquet files, their shapes and the log."""
    CACHE.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    movies, per_year = movies_extraction()
    requests = {"films": requests_made}
    df = pd.json_normalize(movies)[COLUMNS]
    df.to_parquet(OUTPUT_FILE, index=False, compression="zstd")
    check_round_trip(df)

    genres = genre_names()
    requests["genres"] = requests_made - requests["films"]
    genres.to_parquet(GENRES_FILE, index=False)

    before = requests_made
    counts = genre_year_counts(genres)
    requests["counts"] = requests_made - before
    counts.to_parquet(COUNTS_FILE, index=False)

    shapes = [f"{path.relative_to(PROJECT)}: {frame.shape[0]} rows x {frame.shape[1]} columns"
              for path, frame in ((OUTPUT_FILE, df), (GENRES_FILE, genres), (COUNTS_FILE, counts))]
    SHAPES_FILE.write_text("\n".join(shapes) + "\n")
    write_log(df, per_year, genres, counts, requests)
    print("\n".join(shapes), f"\n({requests_made} requests made)")


if __name__ == "__main__":
    main()

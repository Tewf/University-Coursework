"""M1 acquisition: films released 2018-2023, from TMDB's /discover/movie.

Lab 3's three functions -- http_get (retries), cached_get (disk cache) and one
paginating loop -- then the Parquet, its shape, and the acquisition log.
Pages already in data/cache are read from disk: a rerun sends no request and
asks for no key.

    set -a; source .env; set +a     # TMDB_API_KEY, see .env.example
    python acquire_movies.py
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

SCOPE = ("The 10,000 most popular films of each primary release year from 2018 "
         "to 2023, as ranked by TMDB when pulled: TMDB serves 500 pages of 20 "
         "per query and reports 20,001 films per year. Adult titles were "
         "requested and none were returned.")

PROJECT = Path(__file__).resolve().parent
CACHE = PROJECT / "data" / "cache"
OUTPUT_FILE = PROJECT / "data" / "raw" / "movies_raw_dataset.parquet"
SHAPES_FILE = PROJECT / "shapes.txt"
LOG_FILE = PROJECT / "acquisition_log.json"

requests_made = 0
_api_key = None


def api_key():
    """From the environment, else typed in -- asked once, only when a request
    has to go out. Never printed, never written to a file."""
    global _api_key
    if _api_key is None:
        _api_key = os.environ.get("TMDB_API_KEY") or getpass.getpass("TMDB API key: ")
    return _api_key


def cache_key(url, params=None):
    """A short, stable name for one (url, params) pair. The key is not in
    params, so the cache does not depend on whose key fetched it."""
    payload = url + "|" + json.dumps(params or {}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def http_get(url, params, attempts=5):
    for k in range(attempts):
        try:
            r = requests.get(url, params={**params, "api_key": api_key()},
                             headers=HEADERS, timeout=10)
        except requests.RequestException as exc:
            # The type only: the full message holds the URL, and so the key.
            status, retry_after = type(exc).__name__, 0
        else:
            if r.status_code == 200:
                return r.json()
            if r.status_code not in (429, 500, 502, 503, 504):
                # Not raise_for_status(): its message holds the URL, and so the key.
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
    raise RuntimeError(f"gave up after {attempts} attempts: {url}")


def cached_get(url, params=None):
    global requests_made
    path = CACHE / f"{cache_key(url, params)}.json"
    if path.exists():
        return json.loads(path.read_text())

    requests_made += 1
    body = http_get(url, params)
    path.write_text(json.dumps(body))
    time.sleep(POLITE_DELAY)
    return body


def movies_extraction():
    """Every page of every year. Returns the films, and per year what the API
    reported and what was read."""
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


def retrieved_at():
    """When the data was fetched: now if this run sent requests, else the
    date already in the log, since the cache is what was fetched then."""
    if requests_made > 0 or not LOG_FILE.exists():
        return datetime.now(timezone.utc).isoformat(timespec="seconds")
    return json.loads(LOG_FILE.read_text()).get("retrieved_at")


def check_round_trip(df):
    """Lab 3, exercise 7: what was written is what comes back."""
    back = pd.read_parquet(OUTPUT_FILE)
    same_shape = back.shape == df.shape
    same_lists = all(list(a) == list(b) for a, b in zip(df["genre_ids"], back["genre_ids"]))
    same_missing = df.isna().sum().equals(back.isna().sum())
    print("shape round-trips   :", same_shape)
    print("list values survive :", same_lists)
    print("missing before/after:", same_missing)
    assert same_shape and same_lists and same_missing


if __name__ == "__main__":
    CACHE.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    movies, per_year = movies_extraction()
    df = pd.json_normalize(movies)[COLUMNS]
    df.to_parquet(OUTPUT_FILE, index=False, compression="zstd")
    check_round_trip(df)

    shape = f"{OUTPUT_FILE.relative_to(PROJECT)}: {df.shape[0]} rows x {df.shape[1]} columns"
    SHAPES_FILE.write_text(shape + "\n")

    log = {
        "source": BASE_URL,
        "api_version": API_VERSION,
        "asked": {"primary_release_year": f"{YEARS.start}-{YEARS.stop - 1}",
                  "sort_by": SORT_BY, "include_adult": INCLUDE_ADULT,
                  "pages_per_year": f"1-{MAX_PAGES}"},
        "retrieved_at": retrieved_at(),
        "requests_made_this_run": requests_made,
        "per_year": per_year,
        "collected": {"file": str(OUTPUT_FILE.relative_to(PROJECT)),
                      "rows": df.shape[0], "columns": df.shape[1],
                      "duplicate_ids": int(df["id"].duplicated().sum())},
        "scope": SCOPE,
    }
    LOG_FILE.write_text(json.dumps(log, indent=2) + "\n")
    print(shape, f"({requests_made} requests made)")

"""M1 acquisition: TMDB /discover/movie, released 2018-2023, by popularity.

Pulls every page the API serves for each year, caches each response on disk,
and writes the raw Parquet, its shape (shapes.txt) and acquisition_log.json.
A second run reads only the cache: no request is sent and no key is asked for.

    TMDB_API_KEY=... python src/acquire_movies.py
"""

import os
import time
import json
import random
import hashlib
import getpass
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

PROJECT = Path(__file__).resolve().parent.parent
CACHE_DIR = PROJECT / "data" / "cache"
OUTPUT_FILE = PROJECT / "data" / "raw" / "movies_raw_dataset.parquet"
SHAPES_FILE = PROJECT / "shapes.txt"
LOG_FILE = PROJECT / "acquisition_log.json"

BASE_URL = "https://api.themoviedb.org/3/discover/movie"
YEARS = range(2018, 2024)
MAX_PAGES = 500  # TMDB serves no page beyond 500 for one query
POLITE_DELAY = 0.3

USER_AGENT = "M1-AI-MovieTrends-Project (yousra.amachat@etu.univ-grenoble-alpes.fr)"
HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "application/json"
}

TARGET_COLUMNS = ["id", "title", "adult", "genre_ids", "original_language",
                  "release_date", "overview", "popularity", "vote_average", "vote_count"]

_api_key = None


def api_key():
    """Asked for once, and only when a request actually has to be sent."""
    global _api_key
    if _api_key is None:
        _api_key = os.environ.get("TMDB_API_KEY") or getpass.getpass("TMDB API Key: ")
        if not _api_key:
            raise ValueError("TMDB_API_KEY is missing.")
    return _api_key


def cache_key(url, params):
    """A short, stable name for one (url, params) pair. The key is not part of
    the params, so the cache is shared by everyone whatever key they hold."""
    payload = url + "|" + json.dumps(params or {}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def http_get(url, params, attempts=5):
    for k in range(attempts):
        try:
            r = requests.get(url, params={**params, "api_key": api_key()},
                             headers=HEADERS, timeout=10)
        except requests.RequestException as err:
            status_desc, retry_after = repr(err), 0
        else:
            if r.status_code == 200:
                return r.json()
            elif r.status_code not in (429, 500, 502, 503, 504):
                r.raise_for_status()
            else:
                status_desc = r.status_code
                try:
                    retry_after = int(r.headers.get("Retry-After", 0))
                except ValueError:
                    retry_after = 0

        if k + 1 < attempts:
            wait_time = float(retry_after) if retry_after > 0 else random.uniform(0.5, 2 ** k)
            print(f" [Status {status_desc}] Attempt {k + 1} failed. Retrying in {wait_time:.2f}s...")
            time.sleep(wait_time)

    raise RuntimeError(f"Gave up after {attempts} attempts: {url}")


def cached_get(url, params=None):
    """Returns (body, came_from_cache)."""
    path = CACHE_DIR / f"{cache_key(url, params)}.json"
    if path.exists():
        return json.loads(path.read_text()), True

    body = http_get(url, params)
    path.write_text(json.dumps(body))
    time.sleep(POLITE_DELAY)
    return body, False


def movies_extraction():
    """Loops through years and pages; returns the movies and, per year, what
    the API reported and what was actually fetched."""
    all_movies, per_year = [], {}

    for year in YEARS:
        print(f"-> Extracting records for release year: {year}")
        page, fetched, reported = 1, 0, {}
        before = len(all_movies)

        while True:
            query_params = {
                "primary_release_year": year,
                "sort_by": "popularity.desc",
                "page": page,
                "include_adult": "true"
            }

            data, from_cache = cached_get(BASE_URL, query_params)
            fetched += not from_cache
            reported = {"total_pages": data.get("total_pages"),
                        "total_results": data.get("total_results")}
            results = data.get("results", [])

            if not results:
                break

            all_movies.extend(results)

            if page >= MAX_PAGES or page >= data.get("total_pages", 1):
                break
            page += 1

        per_year[str(year)] = {"pages_read": page, "pages_fetched_now": fetched,
                               "records": len(all_movies) - before,
                               "api_reported": reported,
                               "truncated_by_page_cap": reported["total_pages"] > MAX_PAGES}
    return all_movies, per_year


def write_log(df, per_year):
    log = {
        "written_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source": BASE_URL,
        "query": {"primary_release_year": f"{YEARS.start}-{YEARS.stop - 1}",
                  "sort_by": "popularity.desc", "include_adult": "true",
                  "pages": f"1-{MAX_PAGES} per year"},
        "per_year": per_year,
        "output": {"file": str(OUTPUT_FILE.relative_to(PROJECT)),
                   "rows": int(df.shape[0]), "columns": int(df.shape[1]),
                   "duplicate_ids": int(df["id"].duplicated().sum())},
        "scope_note": None,  # one sentence if the M0 scope is revised here
    }
    LOG_FILE.write_text(json.dumps(log, indent=2) + "\n")


if __name__ == "__main__":
    print("Initializing acquisition phase...")
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    raw_movie_list, per_year = movies_extraction()

    df = pd.json_normalize(raw_movie_list)[TARGET_COLUMNS]
    df.to_parquet(OUTPUT_FILE, index=False, compression="zstd")
    SHAPES_FILE.write_text(f"{OUTPUT_FILE.relative_to(PROJECT)}: "
                           f"{df.shape[0]} rows x {df.shape[1]} columns\n")
    write_log(df, per_year)

    print(f"\n Completed Successfully")
    print(f"Data saved to: {OUTPUT_FILE}")
    print(f"Final Data Shape: {df.shape[0]} samples x {df.shape[1]} features.")

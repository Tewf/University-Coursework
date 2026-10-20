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

BASE_URL = "https://api.themoviedb.org/3/discover/movie"
API_VERSION = "3"
YEARS = range(2018, 2024) # Acquiring movies between 2018 and 2023, pre-pandemic, mid-pandemic, and post-pandemic eras.
SORT_BY = "popularity.desc"
INCLUDE_ADULT = "true"
MAX_PAGES = 500   # because TMDB caps page offsets at 500 pages max per query strategy

POLITE_DELAY = 0.3  # seconds, after each request that really went out
USER_AGENT = "M1-AI-MovieTrends-Project (yousra.amachat@etu.univ-grenoble-alpes.fr)"
HEADERS = {"User-Agent": USER_AGENT, "Accept": "application/json"}

COLUMNS = ["id", "title", "adult", "genre_ids", "original_language",
           "release_date", "overview", "popularity", "vote_average", "vote_count"]

SCOPE = ("Our dataset collects the 10,000 most popular movies for each year "
         "from 2018 to 2023. We download this data by requesting 500 pages of "
         "20 movies per page from TMDB. The search includes adult films, but "
         "none were returned in our results.")

PROJECT = Path(__file__).resolve().parent 
ENV_FILE = PROJECT / ".env"
CACHE = PROJECT / "data" / "cache"
OUTPUT_FILE = PROJECT / "data" / "raw" / "movies_raw_dataset.parquet"
SHAPES_FILE = PROJECT / "shapes.txt"
LOG_FILE = PROJECT / "acquisition_log.json"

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
    project's .env file, then typed in without echo. The key is never printed and 
    never written to any file.
    """
    global _api_key
    if _api_key is None:
        _api_key = (os.environ.get("TMDB_API_KEY")
                    or read_env_file().get("TMDB_API_KEY")
                    or getpass.getpass("TMDB API key: "))
    return _api_key


def cache_key(url, params=None):
    """A short, stable name for one (url, params) pair."""
    payload = url + "|" + json.dumps(params or {}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]


def http_get(url, params, attempts=5):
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
    global requests_made
    path = CACHE / f"{cache_key(url, params)}.json"
    if path.exists():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            print(f"Removing corrupted cache file: {path.name}")
            path.unlink()  #deletes the broken file to allow a fresh download

    requests_made += 1
    body = http_get(url, params)
    path.write_text(json.dumps(body))
    time.sleep(POLITE_DELAY)
    return body


def movies_extraction():
    """loops through years and internal pages to build the dataset."""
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
    """Return when the data was fetched, as an ISO timestamp.

    Now, if this run sent requests. Otherwise the data is the cache's, so the
    date already in the log is kept (None if there is no log yet).
    """
    if requests_made > 0 or not LOG_FILE.exists():
        return datetime.now(timezone.utc).isoformat(timespec="seconds")
    return json.loads(LOG_FILE.read_text()).get("retrieved_at")


def check_round_trip(df):   
    back = pd.read_parquet(OUTPUT_FILE)
    same_shape = back.shape == df.shape
    same_lists = all(list(a) == list(b) for a, b in zip(df["genre_ids"], back["genre_ids"]))
    same_missing = df.isna().sum().equals(back.isna().sum())
    print("shape round-trips   :", same_shape)
    print("list values survive :", same_lists)
    print("missing before/after:", same_missing)
    assert same_shape and same_lists and same_missing


def write_log(df, per_year):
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


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    movies, per_year = movies_extraction()
    df = pd.json_normalize(movies)[COLUMNS]
    df.to_parquet(OUTPUT_FILE, index=False, compression="zstd")
    check_round_trip(df)

    print(df.head())
    print(df.info())

    ########################### duplicated rows check: 
    print ("Duplicated rows check :")

    duplicates = int(df["id"].duplicated().sum())    
    print("The number of duplicates is : ", duplicates)

    ########################### Missing values check:
    print ("Missing values check :") 

    missing_counts = df.isna().sum()
    print("The number of missing values per column is : ",missing_counts)

    # count rows where the list length is exactly 0 for genre_ids.
    empty_genres_count = (df["genre_ids"].str.len() == 0).sum()
    print("Number of empty genre lists:", empty_genres_count)

    unrated_movies_count = (df["vote_count"] == 0).sum()
    print("Number of unrated movies (0 votes):", unrated_movies_count)

    # Count empty or malformed date text strings
    invalid_dates = (df["release_date"].isna()) | (df["release_date"].str.strip() == "") | (df["release_date"].str.len() < 10)
    invalid_dates_count = invalid_dates.sum()
    print("Movies with missing or broken release dates:", invalid_dates_count)

    #empty title
    blank_titles = (df["title"].isna()) | (df["title"].str.strip() == "")
    print("Blank Titles: " ,blank_titles.sum())


    ######################## checking anomalies : 
    print ("Anomalies check :")

    title_lengths = df["title"].str.len()
    mean_len = title_lengths.mean()
    std_len = title_lengths.std()

    # An anomaly is any title longer than the mean + 3 standard deviations
    cutoff = mean_len + (3 * std_len)
    extreme_long_titles = (title_lengths > cutoff).sum()

    print(f"Average title length: {mean_len:.1f} characters")
    print(f"Dynamic cutoff for unusual length: {cutoff:.1f} characters")
    print(f"Number of unusually long titles: {extreme_long_titles}")

    #if any ID is less than or equal to 0
    invalid_ids = (df["id"] <= 0).sum()
    print("Number of negative IDs:" , invalid_ids)


    #shape = f"{OUTPUT_FILE.relative_to(PROJECT)}: {df.shape[0]} rows x {df.shape[1]} columns"
    #SHAPES_FILE.write_text(shape + "\n")
    write_log(df, per_year)
    #print(shape, f"({requests_made} requests made)")


    ####################### dropping title and id :
    df = df.drop(columns=["title", "id", "overview"])

    ####################### columns values counts : 
    print("Count values of categorical features and statistical summary of numerical ones.")
    adult_count = df["adult"].sum()
    print("The number of adult movies is : ", adult_count)

    # Count the unique language distribution (because maybe english is dominant since we sorted by popularity)
    language_counts = df["original_language"].value_counts()
    english_pct = (df["original_language"] == "en").sum() / len(df) * 100
    print(f"Percentage of English movies: {english_pct:.1f}%")
    print("Top 3 languages in dataset:\n", language_counts.head(3))

    exploded_genres = df["genre_ids"].explode()
    print("Total appearances of each individual movie genre id : ")
    print(exploded_genres.value_counts())

    numerical_features = ["popularity", "vote_average", "vote_count"]
    categorical_features = ["adult", "original_language", "release_date"]

    pd.set_option('display.width', 1000)

    for col in numerical_features:
        print(f"\nFeature: {col}")
        print(df[[col]].describe())

    for col in categorical_features:
        print(f"\nFeature: {col}")
        print(df[[col]].value_counts().head(10))



if __name__ == "__main__":
    main()

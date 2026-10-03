import os
import time
import json
import random
import hashlib
from pathlib import Path
import pandas as pd
import requests
import getpass

BASE_URL = "https://api.themoviedb.org/3/discover/movie"
CACHE_DIR = Path("cache")
CACHE_DIR.mkdir(exist_ok=True)

USER_AGENT = "M1-AI-MovieTrends-Project (yousra.amachat@etu.univ-grenoble-alpes.fr)"
HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept": "application/json" 
}

TMDB_API_KEY = os.environ.get("TMDB_API_KEY")
if not TMDB_API_KEY:
    TMDB_API_KEY = getpass.getpass("TMDB API Key: ")

if not TMDB_API_KEY:
    raise ValueError("TMDB_API_KEY is missing.")

POLITE_DELAY = 0.3

def cache_key(url, params):
    """A short, stable name for one (url, params) pair."""
    payload = url + "|" + json.dumps(params or {}, sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()[:16]

def http_get(url, params, attempts=5):
    for k in range(attempts):
        try:
            r = requests.get(url, params=params, headers=HEADERS, timeout=10)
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
    path = CACHE_DIR / f"{cache_key(url, params)}.json"
    if path.exists():
        return json.loads(path.read_text())

    body = http_get(url, params)
    path.write_text(json.dumps(body))
    time.sleep(POLITE_DELAY)
    return body

def movies_extraction():
    """loops through years and internal pages to build the dataset."""
    all_movies = []
    
    # Acquiring movies between 2018 and 2023
    for year in range(2018, 2024):
        print(f"-> Extracting records for release year: {year}")
        page = 1
        
        while True:
            query_params = {
                "api_key": TMDB_API_KEY,
                "primary_release_year": year,
                "sort_by": "popularity.desc",
                "page": page,
                "include_adult": "true"
            }
            
            data = cached_get(BASE_URL, query_params)
            results = data.get("results", [])
            
            if not results:
                break
                
            all_movies.extend(results)
            
            # because TMDB caps page offsets at 500 pages max per query strategy
            if page >= 500 or page >= data.get("total_pages", 1):
                break
            page += 1
            
    return all_movies

if __name__ == "__main__":
    print("Initializing acquisition phase...")
    raw_movie_list = movies_extraction()
    
    df = pd.json_normalize(raw_movie_list)
    
    target_columns = {
        "id": "id",
        "title": "title",
        "adult": "adult",
        "genre_ids": "genre_ids",
        "original_language": "original_language",
        "release_date": "release_date",
        "overview": "overview",
        "popularity": "popularity",
        "vote_average": "vote_average",
        "vote_count": "vote_count"
    }
    
    df = df[list(target_columns.keys())].rename(columns=target_columns)
    
    output_file = Path("movies_raw_dataset.parquet")
    df.to_parquet(output_file, index=False, compression="zstd")
    
    print(f"\n Completed Successfully")
    print(f"Data saved to: {output_file}")
    print(f"Final Data Shape: {df.shape[0]} samples x {df.shape[1]} features.")

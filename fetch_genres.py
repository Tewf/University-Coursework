import getpass
import os
from pathlib import Path

import pandas as pd
import requests

PROJECT = Path(__file__).resolve().parent
GENRES_FILE = PROJECT / "data" / "raw" / "genres.parquet"
URL = "https://api.themoviedb.org/3/genre/movie/list"
HEADERS = {"User-Agent": "M1-AI-MovieTrends-Project (yousra.amachat@etu.univ-grenoble-alpes.fr)"}

api_key = os.environ.get("TMDB_API_KEY") or getpass.getpass("TMDB API key: ")
r = requests.get(URL, params={"api_key": api_key, "language": "en-US"},
                 headers=HEADERS, timeout=10)
r.raise_for_status()

genres = pd.DataFrame(r.json()["genres"])[["id", "name"]]
assert len(genres) == 19, f"expected 19 movie genres, got {len(genres)}"
GENRES_FILE.parent.mkdir(parents=True, exist_ok=True)
genres.to_parquet(GENRES_FILE, index=False)
print(genres.to_string(index=False))
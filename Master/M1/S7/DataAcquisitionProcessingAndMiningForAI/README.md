# Data Acquisition, Processing and Mining for AI

> [Lire en français](README.fr.md)

**Course:** Data Acquisition, Processing and Mining for AI, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes

One pipeline, built twice. The weekly labs teach each stage on a dataset the
staff supply. The paired project then runs the same stages end to end on a live
API of our own choosing — pull the data, clean it, and finish on a mining result
somebody can read.

## The labs

| Folder | Problem | Solved with | Provided |
|---|---|---|---|
| [Lab1-pandas-taxi-data/](Lab1-pandas-taxi-data/) | 200 000 New York taxi trips: load the Parquet, mask out the impossible rows, derive duration and pickup hour, group and plot | pandas, NumPy, matplotlib | subject notebook, the Parquet sample |
| [Lab2-duckdb-sql-taxi-data/](Lab2-duckdb-sql-taxi-data/) | Build a feature table with joins on the taxi data and taxi zone lookup, check it with anti-joins, compute window functions, and sample | DuckDB, SQL | subject notebook, both datasets |
| [Lab3-web-api-open-library/](Lab3-web-api-open-library/) | Write a network-aware client that retries with backoff, paginate Open Library, and store the dataset with an acquisition log | requests, pandas, Parquet | subject notebook, recorded fixtures for offline |
| [Lab4-web-scraping-books/](Lab4-web-scraping-books/) | Parse listing pages into rows, follow next-page links, fetch detail pages, and store both in Parquet | BeautifulSoup, pandas, Parquet | subject notebook, recorded fixtures for offline |
| [Lab5-eda-taxi-data/](Lab5-eda-taxi-data/) | Back to the taxi sample: trace why five columns go blank on the same rows, sort impossible, extreme and ambiguous values, and write a ranked findings report | pandas, seaborn | subject notebook, findings template, the taxi sample |
| [Lab6-cleaning-and-leakage/](Lab6-cleaning-and-leakage/) | Turn Lab 5's findings into a logged cleaning pipeline, then find and remove the three leaks behind a 0.996 AUC on a synthetic churn file | pandas, scikit-learn | subject notebook, the churn file (the taxi sample is Lab 1's) |
| [Lab7-kmeans-clustering/](Lab7-kmeans-clustering/) | Write Lloyd's k-means in NumPy and check it against scikit-learn, then cluster 50 000 taxi trips, name the four groups and find the broken meters among them | NumPy, scikit-learn | subject notebook (the taxi sample is Lab 1's, the zone table Lab 2's) |
| [Lab8-association-rules-online-retail/](Lab8-association-rules-online-retail/) | Take-home: turn 541 909 line items of a UK online shop into baskets, run Apriori and read its rules by lift and support, measure what halving the threshold costs, then write Apriori by hand | mlxtend, pandas | subject notebook, the Online Retail file |

## The project

Done in a fixed pair, marked out of 20, and described in `Project/handout/`. Four
Moodle submissions carry it:

| Milestone | Due | Holds |
|---|---|---|
| M0 | before the week 3 lab | the pair, the chosen source, and the slice of it we commit to |
| M1 | before the week 4 lab | a log of what was pulled, the code that pulled it, and the dimensions every Parquet file came out at |
| M2 | before the week 6 lab | the one-page data card and the exploratory notebook |
| M3 | defended in the week 8 lab, files a week later | the pipeline notebook, a 3–5 page report, the final data card |

Eight sources are on offer — Crossref, GitHub, Hacker News, Open-Meteo, TMDB,
MediaWiki, data.gouv.fr and Twitch. Four constraints hold whichever one is
picked: query the API rather than scrape it, keep bulk pulls out of class hours,
read every credential from the environment instead of a notebook cell, and say
in the report what personal data was collected and what was dropped.

**No collected data is published.** The project's raw Parquet and cached API
responses sit in `Project/solution/data/`, so the pull can be reread without a
key, and `.publishignore` keeps that folder out of the public copy. What is
published is the code that produced it and the writing about it.

## Setting up

The course ships one conda environment, `datacq`, pinned in an `environment.yml`
that comes in the Moodle setup bundle. It is the staff's file and is not
redistributed here (see [NOTICE](../../../../NOTICE)); it sits in
`Setup/handout/` with the rest of the pre-course bundle, and it pins Python 3.12
with pandas, NumPy, DuckDB, pyarrow, requests, BeautifulSoup, matplotlib,
seaborn, scikit-learn, mlxtend and Jupyter.

Here the M1-wide `m1ai` env stands in for it: it keeps every one of those pins,
and it also registers the Jupyter kernel under the staff's name, `datacq`, so their
notebooks and the shared project open unchanged. See
[`Master/M1/environment/`](../../environment/README.md).

```bash
../../environment/install-environments.sh m1ai   # once per machine
conda activate m1ai
python Setup/handout/verify_setup.py   # prints SETUP OK when every import resolves
```

## Folder structure

Every unit keeps its own `handout/`: whatever the staff shipped for that piece
of work sits beside the work itself, rather than in one pile at the course root.
Each practical then has one answer: `solution/`, the staff's notebook completed
under its own name, which runs from that folder with the data, fixtures or
template it needs copied in. `.publishignore` withholds every `handout/`
and the staff's data and fixtures, so what a folder shows is my work: a README
saying what it asks in my own words, the completed notebook.

| Path | Role |
|---|---|
| `Setup/` |  |
| `Setup/handout/` | setup guide, environment.yml, verify_setup.py |
| `Setup/handout/` | the subject notebook lab1.ipynb, the bundle as downloaded |
| `Setup/solution/` | lab1.ipynb completed and executed, data/raw/ it reads |
| `Setup/README.md` | the folder's page |
| `Lab3-web-api-open-library/` |  |
| `Lab3-web-api-open-library/solution/` | lab3.ipynb, fixtures/ (recorded responses for offline runs) |
| `Lab5-eda-taxi-data/` |  |
| `Lab5-eda-taxi-data/solution/` | lab5.ipynb, findings_template.md, data/raw/, findings.md it writes |
| `Project/` |  |
| `Project/handout/` | the project handout, the data card template |
| `Project/solution/` | acquire_movies.py, its log and shapes, data_card.md, data/ |
| `Project/README.md` | the folder's page |

## Where the explanations live

The concepts behind the practicals, Parquet and columnar
storage, API pagination and rate limits, tidy data, the cleaning decisions worth
recording, association rules and clustering, are notes in a separate
Obsidian vault, beside the slides they come from.

## Source material

The project handout, the data card template, the setup guide, `environment.yml`,
`verify_setup.py`, the subject notebooks, the datasets, fixtures and template
they read are **not redistributed here**: see [NOTICE](../../../../NOTICE). Each
stays with the work on the private side, in the `handout/` of the unit it
belongs to and, where a hand-in reads it, as a copy in that unit's `solution/`;
`.publishignore` keeps every one of those out of this copy. What is committed is
written against them.

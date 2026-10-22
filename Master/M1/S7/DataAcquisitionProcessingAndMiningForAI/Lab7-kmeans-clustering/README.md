# Lab7: k-means clustering

The first mining step. Lloyd's algorithm is written by hand in NumPy, checked
on the lecture's six points and against scikit-learn, then run on 50 000 taxi
trips described by five standardised columns; the four clusters are named from
their profile table, and one of them turns out to be a data error. Two optional
exercises cluster the pickup zones by the shape of their day and swap k-means
for DBSCAN.

## State

Done: all eight exercises, the optional questions and the two optional
exercises included, in the hand-in `solution/lab7.ipynb`, executed top to
bottom in the `datacq` kernel, and an explained Quarto book of eight chapters.
The function reproduces the slides' trace on the six points (inertia 372, then
49.69, then 24) and scikit-learn's inertia on the 300 blobs from the same start
(825.71). On the blobs the elbow and the silhouette both pick $k = 3$. On the
trips, $k = 4$ gives short tipped rides (27 503), short rides with no recorded
tip (17 800), airport runs (4 683) and 14 trips lasting 23.6 hours on average
for $17: broken meters, which `drop_impossible` keeps because their duration is
positive. Neither criterion picks $k = 4$: the inertia has no bend and the
silhouette prefers $k = 2$ (0.536). The 51 busiest zones split into work and
theatre districts, nightlife, offices with LaGuardia, and residential uptown;
DBSCAN gives back the three blobs at $\varepsilon = 1.0$ and six fragments at
0.5. Nothing left; the notebook's last section, the project's mining step,
asks for no code in the lab.

## Layout

- `solution/` holds the hand-in `lab7.ipynb` (the staff's notebook, every blank
  filled, every question answered, executed) and links to the taxi sample and
  the zone table so it runs from there alone.
- `solution-explained/` holds the Quarto book: eight chapters following the
  exercises, plus `recap.json`.

## What the handout provides

`handout/` holds the subject notebook with its blanks, unpacked from the week 7
bundle. Both data files in the bundle are byte for byte files already kept
once: the taxi sample is Lab 1's and the zone table Lab 2's, so
`handout/data/raw/` links to them.

| Provided | Where it went |
|---|---|
| `lab7.ipynb` | completed as `solution/lab7.ipynb` |
| `data/raw/taxi_2025_01_sample.parquet` | a link to `../Lab1-pandas-taxi-data/handout/data/raw/`, from `handout/` and `solution/` |
| `data/raw/taxi_zone_lookup.csv` | a link to `../Lab2-duckdb-sql-taxi-data/handout/data/raw/`, from `handout/` and `solution/` |

## Running it

```bash
conda activate m1ai                       # stands in for the course's datacq env, kernel name included
cd solution && jupyter nbconvert --to notebook --execute --inplace lab7.ipynb && cd ..   # about ten seconds, offline
cd solution-explained && quarto render    # the book, in _book/
```

## Where the explanation lives

The book explains each step in place, from the broadcast that builds the
distance table to the silhouette and DBSCAN's core points. The Notes vault has
no week 7 chapter yet: k-means and its convergence are owned by the
Introduction to AI note `S7/Introduction to AI/Unsupervised Learning/K-Means Convergence.md`
and the L3 note `S6/Complement Maths 2 - Machine Learning/K-Moyennes (K-Means).md`;
the profile table leans on week 1's `Split-Apply-Combine with groupby` and the
broken meters on week 5's `Impossible, Extreme and Ambiguous Values`.

## Source material

The subject notebook, the taxi sample and the zone table are the course
staff's and are not redistributed here: see [NOTICE](../../../../../NOTICE).
They stay on disk, in `handout/`, and `.publishignore` keeps them out of this
copy.

from pathlib import Path

import duckdb
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy.stats import chi2_contingency
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler

# ============================================================ 0. configuration
PROJECT = Path(__file__).resolve().parent
RAW = PROJECT / "data" / "raw" / "movies_raw_dataset.parquet"
PROC = PROJECT / "data" / "processed"
RESULTS = PROJECT / "results"
CLEAN = PROC / "movies_cleaned_dataset.parquet"
GENRES_FILE = PROJECT / "data" / "raw" / "genres.parquet"

SEED = 42
MIN_SUPPORT = 0.02   # itemsets
K_RANGE = range(2, 9)
K_FINAL = 7          
ERAS = {2018: "pre", 2019: "pre", 2020: "mid", 2021: "mid", 2022: "post", 2023: "post"}
ERA_ORDER = ["pre", "mid", "post"]

if not GENRES_FILE.exists():
    raise FileNotFoundError("genres.parquet is missing: run fetch_genres.py first")
genres_df = pd.read_parquet(GENRES_FILE)
GENRES = dict(zip(genres_df["id"], genres_df["name"]))
assert len(GENRES) == 19, "genres.parquet should contain 19 movie genres"

for folder in (PROC, RESULTS):   #creates the output folders if they don’t exist.
    folder.mkdir(parents=True, exist_ok=True)

#setting the plot style and the table width
sns.set_theme(style="whitegrid")
pd.set_option("display.width", 120)

DECISIONS = []  # rows of (step, why, rows affected, rows left)


def log_step(step, why, affected, rows_left):
    DECISIONS.append((step, why, int(affected), int(rows_left)))


# ============================================================ 1. read the raw Parquet
raw = pd.read_parquet(RAW)
print("raw shape:", raw.shape)
print(raw.dtypes)

df = raw.copy()
log_step("raw data", "raw Parquet from acquire_movies.py", 0, len(df))

#Converts each genre entry to a plain Python list of integers.
df["genre_ids"] = df["genre_ids"].map(lambda a: [int(g) for g in a])
n_repeated = int((df["genre_ids"].map(len) != df["genre_ids"].map(lambda a: len(set(a)))).sum())
df["genre_ids"] = df["genre_ids"].map(lambda a: sorted(set(a)))
print("films with a repeated genre id:", n_repeated)
log_step("remove repeated genre ids",
         "same genre listed twice in one film's genre_ids (source issue)",
         n_repeated, len(df))
print(raw.loc[raw["genre_ids"].map(lambda a: len(a) != len(set(a))), ["id", "title", "genre_ids"]])
# ============================================================ summay and plots 
# summary statistics and impossible values
print(df[["popularity", "vote_average", "vote_count"]].describe().round(2).to_string())
print("negative popularity:", int((df["popularity"] < 0).sum()))
print("vote_average outside 0-10:", int(((df["vote_average"] < 0) | (df["vote_average"] > 10)).sum()))
print("negative vote_count:", int((df["vote_count"] < 0).sum()))

# 1. vote_average at three bin counts
fig, axes = plt.subplots(1, 3, figsize=(11, 3))
for ax, bins in zip(axes, (5, 50, 500)):
    sns.histplot(df["vote_average"], bins=bins, ax=ax)
    ax.set_title(f"{bins} bins")
    ax.set_xlabel("average rating (0-10)")
fig.tight_layout()
fig.savefig(RESULTS / "eda_vote_average_bins.png", dpi=150)
plt.show()

# 2. skewed counts on a log scale
fig, axes = plt.subplots(1, 2, figsize=(11, 3.5))
sns.histplot(df["popularity"], bins=50, log_scale=True, ax=axes[0])
axes[0].set_title("popularity (log scale)")
sns.histplot(df["vote_count"] + 1, bins=50, log_scale=True, ax=axes[1])
axes[1].set_title("vote_count + 1 (log scale)")
fig.tight_layout()
fig.savefig(RESULTS / "eda_skew.png", dpi=150)
plt.show()

# 3. scatter: popularity against votes
x = np.log1p(df["popularity"])
y = np.log1p(df["vote_count"])
fig, ax = plt.subplots(figsize=(5, 4))
ax.scatter(x, y, s=3, alpha=0.3)
ax.set_xlabel("log(1 + popularity)")
ax.set_ylabel("log(1 + votes)")
fig.savefig(RESULTS / "eda_scatter.png", dpi=150)
plt.show()
print("correlation of the logs:", round(np.corrcoef(x, y)[0, 1], 3))

# 4. films per release year (expect about 10,000 each)
per_year = df["release_date"].str[:4].value_counts().sort_index()
print(per_year.to_string())
ax = per_year.plot(kind="bar", figsize=(8, 4.5))
ax.set_xlabel("release year")
ax.set_ylabel("films")
ax.set_xticklabels(per_year.index, rotation=0)
plt.tight_layout()
plt.show()

# 5. top languages, bars from zero
top5 = df["original_language"].value_counts().head(5)
ax = top5.plot(kind="bar", figsize=(6, 3))
ax.set_ylim(bottom=0)
ax.set_ylabel("films")
plt.show()

# 6. where do the hidden placeholders overlap?
flags = pd.DataFrame({
    "empty genre": df["genre_ids"].map(len) == 0,
    "0 votes": df["vote_count"] == 0,
    "blank overview": df["overview"].str.strip().eq(""),
    "language xx": df["original_language"] == "xx",
})
print(flags.mean().round(3))

sample = flags.sample(300, random_state=SEED).sort_index()
fig, ax = plt.subplots(figsize=(10, 3))
sns.heatmap(sample.astype(int).T, cbar=False,
            cmap=["#E4E4E4", "#E74610"], ax=ax)
ax.set_xticks([])
ax.set_xlabel("300 randomly sampled films (orange = missing)")
ax.set_title("hidden missing values")
plt.tight_layout()
plt.show()

# 7. missing mechanism: does the share of unrated films depend on observed columns?
unrated = df["vote_count"] == 0
top = df["original_language"].value_counts().head(5).index
mask = df["original_language"].isin(top)
print(pd.crosstab(df.loc[mask, "original_language"], unrated[mask], normalize="index").round(3))
print(pd.crosstab(df["release_date"].str[:4], unrated, normalize="index").round(3))

rated = df.loc[df["vote_count"] > 0, "vote_average"]
fig, ax = plt.subplots(figsize=(6, 3))
sns.histplot(rated, bins=50, ax=ax)
ax.set_title(f"vote_average, rated films only (n={len(rated):,})")
ax.set_xlabel("average rating (0-10)")
plt.tight_layout()
plt.show()

for score in (1.0, 10.0):
    print(f"vote_average == {score}: votes")
    print(df.loc[df["vote_average"] == score, "vote_count"].value_counts().head(5).to_string())

# ============================================================ 2. audit: what is really missing?
print("\npandas nulls (isna().sum().sum()):", int(df.isna().sum().sum()))
audit = {
    "empty genre list": int((df["genre_ids"].map(len) == 0).sum()),
    "vote_count == 0": int((df["vote_count"] == 0).sum()),
    "blank overview": int(df["overview"].str.strip().eq("").sum()),
    "language 'xx'": int((df["original_language"] == "xx").sum()),
}
for name, value in audit.items():
    print(f"{name:18s}: {value}")
print("adult values:", df["adult"].value_counts(dropna=False).to_dict())

# ============================================================ 3. structural cleaning
dup_id = df["id"].duplicated(keep="first")
identical = df.drop(columns="genre_ids").duplicated()
print(f"\nduplicate ids: {int(dup_id.sum())} | identical rows: {int(identical.sum())}")
df = df[~dup_id].copy()
log_step("drop duplicate ids", "same TMDB id returned twice (offset paging shift)",
         dup_id.sum(), len(df))

df["release"] = pd.to_datetime(df["release_date"], format="%Y-%m-%d", errors="coerce") #converts the date text to real dates
bad_date = df["release"].isna() | ~df["release"].dt.year.between(2018, 2023)
df = df[~bad_date].copy()
log_step("drop unusable release date", "cannot place the film in an era",
         bad_date.sum(), len(df))

assert df["adult"].nunique() == 1, "adult is no longer constant: investigate"
df = df.drop(columns="adult")
log_step("drop adult", "constant False: an API request filter, no information", 0, len(df))

#extracting the year and mapping it to an era.
df["year"] = df["release"].dt.year.astype(int)
df["era"] = df["year"].map(ERAS)

# ============================================================ 4. hidden missing values
df["no_genre"] = df["genre_ids"].map(len) == 0  #a flag for films with an empty genre list
df["is_unrated"] = df["vote_count"] == 0   #flags films with zero votes
df.loc[df["is_unrated"], "vote_average"] = np.nan          # no rating exists: NaN, not 0
df["overview_blank"] = df["overview"].str.strip().eq("")  #flags films with no synopsis
df["original_language"] = df["original_language"].replace({"xx": "unknown"})

log_step("vote_average -> NaN", "unrated films (vote_count = 0): no rating exists",
         df["is_unrated"].sum(), len(df))
log_step("genre kept, flagged no_genre", "empty genre list: unknown, not 'no genre'",
         df["no_genre"].sum(), len(df))
log_step("language 'xx' -> 'unknown'", "unknown language kept as its own category",
         (df["original_language"] == "unknown").sum(), len(df))

q1, q3 = df["popularity"].quantile([0.25, 0.75])
iqr = q3 - q1
df["popularity_outlier"] = ~df["popularity"].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)
log_step("flag popularity outliers", "IQR rule, flagged not removed (lecture 6)",
         df["popularity_outlier"].sum(), len(df))

all_empty = df["no_genre"] & df["is_unrated"]
n_dropped = int(all_empty.sum())
df = df[~all_empty].copy()
log_step("drop films with no genre and no votes",
         "teacher's rule: genre, vote_count and vote_average all empty",
         n_dropped, len(df))

# log-transforms the skewed count variables.
df["log_popularity"] = np.log1p(df["popularity"])
df["log_votes"] = np.log1p(df["vote_count"])

KEEP = ["id", "year", "era", "release", "original_language", "popularity",
        "log_popularity", "vote_count", "log_votes", "vote_average", "is_unrated",
        "no_genre", "overview_blank","popularity_outlier", "genre_ids"]
clean = df[KEEP].reset_index(drop=True)
assert clean["id"].is_unique, "duplicate ids survived cleaning"  #confirms that each film appears once
clean.to_parquet(CLEAN, index=False, compression="zstd")
print("\nclean shape:", clean.shape)

# ============================================================ 5. relational stage in DuckDB
con = duckdb.connect()
# DuckDB keeps genre_ids as a LIST column.
con.sql(f"CREATE OR REPLACE VIEW films AS SELECT * FROM '{CLEAN.as_posix()}'")
con.register("genre_dim", pd.DataFrame({"genre_id": list(GENRES),
                                        "genre_name": list(GENRES.values())}))

con.sql("""
    CREATE OR REPLACE TABLE film_genre AS
    SELECT id, era, unnest(genre_ids) AS genre_id
    FROM films
""")

checks = {
    "dimension key repeated (expect 0)": """
        SELECT count(*) FROM (SELECT genre_id FROM genre_dim
                              GROUP BY genre_id HAVING count(*) > 1)""",
    "bridge genre missing from dimension, ANTI JOIN (expect 0)": """
        SELECT count(*) FROM film_genre fg
        WHERE NOT EXISTS (SELECT 1 FROM genre_dim g WHERE g.genre_id = fg.genre_id)""",
    "same genre twice on one film (expect 0)": """
        SELECT count(*) FROM (SELECT id, genre_id FROM film_genre
                              GROUP BY id, genre_id HAVING count(*) > 1)""",
    "films with no bridge row, ANTI JOIN": """
        SELECT count(*) FROM films f
        WHERE NOT EXISTS (SELECT 1 FROM film_genre fg WHERE fg.id = f.id)""",
}
check_values = {name: con.sql(q).df().iloc[0, 0] for name, q in checks.items()}
for name, value in check_values.items():
    print(f"{name}: {value}")

n_no_genre = int(con.sql("SELECT count(*) FROM films WHERE no_genre").df().iloc[0, 0])
assert check_values["dimension key repeated (expect 0)"] == 0
assert check_values["bridge genre missing from dimension, ANTI JOIN (expect 0)"] == 0
assert check_values["same genre twice on one film (expect 0)"] == 0
assert check_values["films with no bridge row, ANTI JOIN"] == n_no_genre

# Films per era that have at least one genre: the denominator for every share.
con.sql("""
    CREATE OR REPLACE TABLE era_size AS
    SELECT era, count(*) AS era_films FROM films WHERE NOT no_genre GROUP BY era
""")

# Genre share and audience measures per era.
# Share can sum to more than 100%, because a film can have several genres.
genre_era = con.sql("""
    SELECT g.genre_name,
           fg.era,
           count(*)                                    AS genre_films,
           round(100.0 * count(*) / es.era_films, 2)   AS share_pct,
           median(f.vote_count)                        AS median_votes,
           round(avg(f.log_popularity), 3)             AS mean_log_popularity
    FROM film_genre fg
    JOIN films f     ON f.id = fg.id
    JOIN genre_dim g ON g.genre_id = fg.genre_id
    JOIN era_size es ON es.era = fg.era
    GROUP BY g.genre_name, fg.era, es.era_films
""").df()
genre_era.to_csv(RESULTS / "genre_by_era_long.csv", index=False)

share = genre_era.pivot(index="genre_name", columns="era", values="share_pct")[ERA_ORDER]
share["change_pp_post_vs_pre"] = (share["post"] - share["pre"]).round(2)
share = share.sort_values("post", ascending=False)
share.to_csv(RESULTS / "genre_share_by_era.csv")
print("\nGenre share by era (%):")
print(share.to_string())

# ============================================================ 6. genre itemsets per era
# Pairs and triples of genres that appear together, counted with self-joins.
pairs = con.sql("""
    SELECT a.era, a.genre_id AS g1, b.genre_id AS g2, count(*) AS n
    FROM film_genre a
    JOIN film_genre b ON a.id = b.id AND a.genre_id < b.genre_id
    GROUP BY a.era, a.genre_id, b.genre_id
""").df()
triples = con.sql("""
    SELECT a.era, a.genre_id AS g1, b.genre_id AS g2, c.genre_id AS g3, count(*) AS n
    FROM film_genre a
    JOIN film_genre b ON a.id = b.id AND a.genre_id < b.genre_id
    JOIN film_genre c ON a.id = c.id AND b.genre_id < c.genre_id
    GROUP BY a.era, a.genre_id, b.genre_id, c.genre_id
""").df()

era_films = con.sql("SELECT era, era_films FROM era_size").df().set_index("era")["era_films"]
single_n = (con.sql("SELECT era, genre_id, count(*) AS n FROM film_genre GROUP BY era, genre_id")
            .df().set_index(["era", "genre_id"])["n"])


def single_support(era, genre):
    """Support of one genre in one era: films with it / films with any genre."""
    counts = single_n.reindex(list(zip(era, genre))).to_numpy()
    return counts / era.map(era_films).to_numpy()


pairs["support"] = pairs["n"] / pairs["era"].map(era_films)
pairs["lift"] = pairs["support"] / (single_support(pairs["era"], pairs["g1"])
                                    * single_support(pairs["era"], pairs["g2"]))
pairs = pairs[pairs["support"] >= MIN_SUPPORT].copy()
pairs["itemset"] = pairs["g1"].map(GENRES) + " + " + pairs["g2"].map(GENRES)
pairs["size"] = 2

triples["support"] = triples["n"] / triples["era"].map(era_films)
triples = triples[triples["support"] >= MIN_SUPPORT].copy()
triples["itemset"] = (triples["g1"].map(GENRES) + " + " + triples["g2"].map(GENRES)
                      + " + " + triples["g3"].map(GENRES))
triples["size"] = 3
triples["lift"] = np.nan

itemsets = pd.concat([pairs, triples], ignore_index=True)
itemsets = itemsets[["era", "size", "itemset", "n", "support", "lift"]]
itemsets.to_csv(RESULTS / "itemsets_by_era.csv", index=False)
print("\nTop 5 itemsets per era (by support):")
for era in ERA_ORDER:
    top = itemsets[itemsets["era"] == era].nlargest(5, "support")
    print(f"\n{era}:")
    print(top[["size", "itemset", "n", "support", "lift"]].round(3).to_string(index=False))

print("NaN lifts:", pairs["lift"].isna().sum())
print("films per era with a genre:")
print(con.execute("SELECT * FROM era_size").df())    
# ============================================================ 7. cluster films by genre and audience
# multi-hot genre matrix from the bridge table.
bridge = con.sql("SELECT id, genre_id FROM film_genre").df()
onehot = (bridge.assign(v=1)
          .pivot_table(index="id", columns="genre_id", values="v",
                       aggfunc="max", fill_value=0)
          .reindex(columns=list(GENRES), fill_value=0))
onehot.columns = [GENRES[c] for c in onehot.columns]

# films with no genre are excluded here: they have no genre to cluster on.
base = pd.read_parquet(CLEAN, columns=["id", "era", "log_popularity", "log_votes", "no_genre"])
base = base[~base["no_genre"]].set_index("id")
FEATURES = list(onehot.columns) + ["log_popularity", "log_votes"]
X_df = onehot.join(base[["era", "log_popularity", "log_votes"]], how="inner")
assert set(X_df.index) == set(base.index), "genre matrix and film table disagree"
print(f"\nfilms clustered: {len(X_df)} | features: {len(FEATURES)}")

# Standardise: k-means uses distances, so every feature needs the same scale.
# Era is NOT a feature; we check afterwards how eras distribute over clusters.
Xs = StandardScaler().fit_transform(X_df[FEATURES])

# Choosing k: inertia and silhouette (silhouette on a 10k sample: it is O(n^2)).
rng = np.random.default_rng(SEED)
sil_idx = rng.choice(len(Xs), size=min(10_000, len(Xs)), replace=False)
k_rows = []
for k in K_RANGE:
    km_k = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(Xs)
    k_rows.append({"k": k,
                   "inertia": round(km_k.inertia_, 1),
                   "silhouette_10k": round(silhouette_score(
                       Xs[sil_idx], km_k.labels_[sil_idx]), 3)})
k_table = pd.DataFrame(k_rows)
k_table.to_csv(RESULTS / "k_selection.csv", index=False)
print("\nk selection:")
print(k_table.to_string(index=False))
stab = {}
for k in K_RANGE:
    a = KMeans(n_clusters=k, n_init=10, random_state=SEED).fit(Xs).labels_
    b = KMeans(n_clusters=k, n_init=10, random_state=SEED + 1).fit(Xs).labels_
    stab[k] = round(adjusted_rand_score(a, b), 3)
print("stability (ARI across seeds) by k:", stab)

fig, (a, b) = plt.subplots(1, 2, figsize=(9, 3))
a.plot(k_table["k"], k_table["inertia"], marker="o")
a.set(xlabel="k", ylabel="inertia", title="inertia against k")
b.plot(k_table["k"], k_table["silhouette_10k"], marker="s", color="green")
b.set(xlabel="k", ylabel="silhouette", title="silhouette against k")
fig.tight_layout()
fig.savefig(RESULTS / "k_selection.png", dpi=150)
plt.show()

# Final clustering, and a stability check across two seeds.
km = KMeans(n_clusters=K_FINAL, n_init=10, random_state=SEED).fit(Xs)
X_df["cluster"] = km.labels_
other = KMeans(n_clusters=K_FINAL, n_init=10, random_state=SEED + 1).fit(Xs).labels_
print(f"\nstability, adjusted Rand index across seeds: "
      f"{adjusted_rand_score(km.labels_, other):.3f}")

# Cluster profile: genre shares (0-1) and audience measures in original units.
profile = X_df.groupby("cluster")[FEATURES].mean().round(3)
genre_cols = list(GENRES.values())
top3 = profile[genre_cols].apply(lambda r: ", ".join(r.nlargest(3).index), axis=1)
profile.insert(0, "films", X_df.groupby("cluster").size())
profile.insert(1, "top_genres", top3)
profile.to_csv(RESULTS / "cluster_profile.csv")
print("\ncluster profile:")
print(profile[["films", "top_genres", "log_popularity", "log_votes"]].to_string())

# Does the cluster mix change across eras? Column-normalised: each era sums to 1.
counts = pd.crosstab(X_df["cluster"], X_df["era"])[ERA_ORDER]
composition = pd.crosstab(X_df["cluster"], X_df["era"], normalize="columns")[ERA_ORDER].round(3)
composition.to_csv(RESULTS / "cluster_by_era.csv")
print("\nshare of each era's films in each cluster:")
print(composition.to_string())

chi2, p_value, _, _ = chi2_contingency(counts)
n_films = counts.values.sum()
cramers_v = np.sqrt(chi2 / (n_films * (min(counts.shape) - 1)))
print(f"\nchi2 cluster x era: chi2={chi2:.1f}, p={p_value:.3g}, Cramer's V={cramers_v:.3f}")

ratings = pd.read_parquet(CLEAN, columns=["id", "vote_average"]).set_index("id")
rated_ids = ratings.index[ratings["vote_average"].notna()].intersection(X_df.index)
Xr = X_df.loc[rated_ids, FEATURES].join(ratings["vote_average"])
Xr_s = StandardScaler().fit_transform(Xr)
kr = KMeans(n_clusters=K_FINAL, n_init=10, random_state=SEED).fit(Xr_s)
print("ARI, full vs rated-only clustering:",
      round(adjusted_rand_score(X_df.loc[rated_ids, "cluster"], kr.labels_), 3))
Xr_nov = StandardScaler().fit_transform(X_df.loc[rated_ids, FEATURES])
kr_nov = KMeans(n_clusters=K_FINAL, n_init=10, random_state=SEED).fit(Xr_nov)
print("ARI, rated films with vs without vote_average:",
      round(adjusted_rand_score(kr.labels_, kr_nov.labels_), 3))
# ============================================================ 8. figures
fig, ax = plt.subplots(figsize=(9, 6))
share[ERA_ORDER].plot(kind="barh", ax=ax)
ax.set_xlabel("share of films in the era with this genre (%)")
ax.set_ylabel("")
ax.set_title("Genre share by era (a film can have several genres)")
plt.tight_layout()
fig.savefig(RESULTS / "genre_share_by_era.png", dpi=150)
plt.show()

fig, ax = plt.subplots(figsize=(5, 4))
sns.heatmap(composition, annot=True, fmt=".2f", cmap="Blues", ax=ax)
ax.set_xlabel("era")
ax.set_ylabel("cluster")
ax.set_title("Share of each era's films in each cluster")
plt.tight_layout()
fig.savefig(RESULTS / "cluster_by_era.png", dpi=150)
plt.show()

# ============================================================ 9. decisions table
decisions = pd.DataFrame(DECISIONS, columns=["step", "why", "rows_affected", "rows_left"])
decisions.to_csv(RESULTS / "cleaning_decisions.csv", index=False)
print("\nCleaning decisions:")
print(decisions.to_string(index=False))
assert decisions["rows_left"].iloc[-1] == len(clean)
print("\nDone. Outputs in", RESULTS)
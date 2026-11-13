"""Draw the three charts of Mohamed's slides in the style of Yousra's Canva deck.

Run by build/build_deck.sh: python charts.py <M3_pipeline/results/tables> <build/out/charts>.

Every number is read from Project/solution/M3_pipeline/results/tables, except the
pre-pandemic support of the romantic TV comedy triple (0.35 %), which sits under the
1 % threshold and so is absent from the table; it was recomputed from the cleaned
Parquet on 2026-11-13 with the table's denominator (films with at least one genre).
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import pandas as pd

TABLES = Path(sys.argv[1])            # .../M3_pipeline/results/tables
OUT = Path(sys.argv[2])

for f in font_manager.findSystemFonts():
    if "Lato" in f:
        font_manager.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Lato", "font.size": 22, "axes.edgecolor": "#4A3A33",
                     "text.color": "#4A3A33", "axes.labelcolor": "#4A3A33",
                     "xtick.color": "#4A3A33", "ytick.color": "#4A3A33"})
BG, INK, AMBER, BROWN, MUTED = "#FFF4E6", "#4A3A33", "#B5651D", "#6B5B53", "#B9A898"


def frame(w, h):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    return fig, ax


# 1. itemsets: support by era, one line per itemset
it = pd.read_csv(TABLES / "itemsets_by_era.csv")
eras = ["pre", "mid", "post"]
ht = [100 * it.query("era == @e and itemset == 'Horror + Thriller'").support.item() for e in eras]
crt = [0.35] + [100 * it.query("era == @e and itemset == 'Comedy + Romance + TV Movie'").support.item()
                for e in eras[1:]]
fig, ax = frame(9, 6)
ax.axhline(1, color=MUTED, ls="--", lw=1.5)
ax.text(1.25, 0.88, "threshold for triples: 1 %", va="top", color=MUTED, fontsize=17)
ax.plot(eras, ht, "-o", color=BROWN, lw=4, ms=12)
ax.plot(eras[1:], crt[1:], "-o", color=AMBER, lw=4, ms=12)
ax.plot(eras[:2], crt[:2], "--", color=AMBER, lw=3)
ax.plot([0], crt[:1], "o", color=AMBER, mfc=BG, mew=3, ms=12)   # hollow: below the floor, not an itemset in 2018-19
ax.text(2.18, ht[-1], "Horror + Thriller", va="center", color=BROWN, fontsize=20, weight="bold")
ax.text(2.18, crt[-1], "Comedy + Romance\n+ TV Movie", va="center", color=AMBER, fontsize=20, weight="bold")
ax.text(0.3, 0.2, "0.35 %: under the 1 % floor, not listed in 2018-19", va="center", color=AMBER, fontsize=16)
for x, v in list(enumerate(crt))[1:]:
    ax.text(x - 0.08, v + 0.12, f"{v:.2f} %", ha="right", color=AMBER, fontsize=18, weight="bold")
ax.set_xticks(range(3), ["2018-19\nbefore", "2020-21\nduring", "2022-23\nafter"])
ax.set_ylabel("share of films (support), %")
ax.set_ylim(0, 4.5)
ax.set_xlim(-0.3, 3.15)
fig.tight_layout()
fig.savefig(OUT / "itemsets.png", facecolor=BG)

# 2. k-means: each era's films across the seven clusters
cl = pd.read_csv(TABLES / "cluster_by_era.csv").set_index("cluster_name")
order = ["Little-seen drama and comedy", "Documentaries and music films", "Thrillers and horror",
         "Romantic films", "Crime dramas", "Family adventure and animation", "War and history dramas"]
cols = ["#D8C8B6", "#A89585", AMBER, "#C98F7A", "#6B5B53", "#8C9A7E", "#4A3A33"]
fig, ax = frame(16, 5.2)
labels = {"pre": "2018-19", "mid": "2020-21", "post": "2022-23"}
for row, e in enumerate(reversed(eras)):
    left = 0
    for name, c in zip(order, cols):
        v = 100 * cl.loc[name, e]
        ax.barh(row, v, left=left, color=c, edgecolor=BG, lw=2, height=0.7)
        if v >= 9:
            ax.text(left + v / 2, row, f"{v:.0f} %", ha="center", va="center", fontsize=20,
                    color=INK if c not in (INK, "#6B5B53") else BG, weight="bold")
        left += v
ax.set_yticks(range(3), [labels[e] for e in reversed(eras)])
ax.set_xlim(0, 100)
ax.set_xticks([])
ax.spines["bottom"].set_visible(False)
ax.spines["left"].set_visible(False)
ax.tick_params(left=False)
handles = [plt.Rectangle((0, 0), 1, 1, color=c) for c in cols]
ax.legend(handles, order, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.04), frameon=False, fontsize=17)
fig.tight_layout()
fig.savefig(OUT / "kmeans.png", facecolor=BG)

# 3. the survival check: change after vs before, our lists against all releases
sc = pd.read_csv(TABLES / "survival_control.csv", index_col=0)
genres = ["Thriller", "Comedy", "Drama", "Horror", "Romance", "Crime", "Animation", "Documentary"]   # the 3 flips shown
fig, ax = frame(10, 7.2)
y = range(len(genres))
ax.barh([i - 0.2 for i in y], sc.loc[genres, "top_change_pp"], height=0.38, color=AMBER, label="our lists (10 000 most popular)")
ax.barh([i + 0.2 for i in y], sc.loc[genres, "all_change_pp"], height=0.38, color=BROWN, label="all releases (whatever the popularity)")
ax.axvline(0, color=INK, lw=1.5)
ax.set_yticks(list(y), genres)
ax.invert_yaxis()
ax.set_xlabel("change in share, after minus before (points)")
ax.legend(frameon=False, loc="lower center", bbox_to_anchor=(0.45, 1.0), ncol=1, fontsize=18)
ax.spines["left"].set_visible(False)
ax.tick_params(left=False)
fig.tight_layout()
fig.savefig(OUT / "survival.png", facecolor=BG)
print("written to", OUT)

# 4. cleaning, for the reworked deck: rows each step touched, coloured by what was done to them
cd = pd.read_csv(TABLES / "cleaning_decisions.csv").set_index("step")
steps = [("vote_average -> NaN", "no vote: rating set missing", AMBER),
         ("language 'xx' -> 'unknown'", "language 'xx': set to unknown", AMBER),
         ("remove repeated genre ids", "genre listed twice: fixed", AMBER),
         ("genre kept, flagged no_genre", "empty genre list: flagged, kept", BROWN),
         ("flag popularity outliers", "popularity outlier: flagged, kept", BROWN),
         ("drop films with no genre and no votes", "no genre and no vote: dropped", INK)]
fig, ax = frame(10, 6.2)
for i, (key, label, c) in enumerate(steps):
    v = int(cd.loc[key, "rows_affected"])
    ax.barh(i, v, color=c, height=0.62)
    ax.text(v + 400, i, f"{v:,}".replace(",", " "), va="center", fontsize=20, color=c, weight="bold")
ax.set_yticks(range(len(steps)), [s[1] for s in steps])
ax.invert_yaxis()
ax.set_xlim(0, 32000)
ax.set_xticks([])
for s in ("bottom", "left"):
    ax.spines[s].set_visible(False)
ax.tick_params(left=False)
fig.tight_layout()
fig.savefig(OUT / "cleaning.png", facecolor=BG)

#!/usr/bin/env python3
"""Build web/tournament.json, the data the Prolog page's figure draws.

Reads the StrategyTournament result files tracked beside this folder:
  results/leaderboard.csv   final rank and cumulative score of the 16 agents
  results/head_to_head.csv  one row per pairing, from one side only (120 rows)
  results/repetition.csv    rounds played, repeat share, longest repeated run

and writes one JSON file the page fetches. head_to_head.csv stores each of the
120 pairings once, from one side, so both directions are expanded here; the
scores are integers too large for a JavaScript double to compare, so they are
kept as exact digit strings and joined with a base-10 exponent for display.

Standard library only. Cwd-independent: every path is resolved from this file,
so it runs the same from the repository root (as the check does) and from web/.

    python3 Bachelor/SecondSemestreLanguage/Prolog/web/build.py
"""

import csv
import json
import math
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent          # .../Prolog
RESULTS = UNIT / "StrategyTournament" / "results"
OUT = Path(__file__).resolve().parent / "tournament.json"

# The two agents entered in the tournament; every other name is a classmate's.
ENTERED = ("stage_test", "nash_equilibrium")


def read(name):
    with open(RESULTS / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def exp10(digits):
    """Base-10 exponent of a positive integer given as a string, for display.

    int(digits) fits a float up to ~1e308, far beyond the 63-digit scores
    here, so math.log10 stays exact to the digits a tooltip can show.
    """
    return round(math.log10(int(digits)), 1)


def spearman(xs, ys):
    """Spearman's rho with tied ranks averaged, computed from scratch."""
    def ranks(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        out = [0.0] * len(v)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
                j += 1
            for k in range(i, j + 1):
                out[order[k]] = (i + j) / 2 + 1
            i = j + 1
        return out

    rx, ry = ranks(xs), ranks(ys)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    num = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return num / den


def main():
    board = read("leaderboard.csv")
    rank_of = {r["agent"]: int(r["rank"]) for r in board}

    # One entry per agent, matches filled from both directions of each pairing.
    matches = {r["agent"]: [] for r in board}
    for row in read("head_to_head.csv"):
        a, b, won = row["agent"], row["opponent"], row["won"] == "1"
        matches[a].append({"opponent": b, "won": won,
                           "score": row["score"], "opponent_score": row["opponent_score"]})
        matches[b].append({"opponent": a, "won": not won,
                           "score": row["opponent_score"], "opponent_score": row["score"]})

    rep = {r["agent"]: r for r in read("repetition.csv")}

    agents = []
    for r in board:
        name = r["agent"]
        ms = sorted(matches[name], key=lambda m: rank_of[m["opponent"]])
        agents.append({
            "rank": int(r["rank"]),
            "agent": name,
            "entered": name in ENTERED,
            "score": r["cumulative_score"],
            "score10": exp10(r["cumulative_score"]),
            "wins": sum(1 for m in ms if m["won"]),
            "rounds": int(rep[name]["rounds"]),
            "repeat_share": float(rep[name]["repeat_share"]),
            "longest_run": int(rep[name]["longest_run"]),
            "matches": [{"opponent": m["opponent"],
                         "orank": rank_of[m["opponent"]],
                         "won": m["won"],
                         "score": m["score"],
                         "opponent_score": m["opponent_score"]}
                        for m in ms],
        })

    # Position number against matches won: positive means more wins sat lower.
    rho = spearman([a["wins"] for a in agents], [a["rank"] for a in agents])
    data = {"agents": agents, "spearman": round(rho, 2)}

    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))
        f.write("\n")
    print(f"{OUT.relative_to(UNIT.parent.parent.parent)}: {len(agents)} agents, "
          f"{sum(a['wins'] for a in agents)} matches, Spearman {rho:.4f}")


if __name__ == "__main__":
    main()

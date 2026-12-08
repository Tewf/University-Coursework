#!/usr/bin/env python3
"""Write web/models.json, the fitted curves the page draws.

The study's fitted models are not committed; their statsmodels summaries are
printed in full in ModelTraining/LinearRegression.md. This script parses the
two summaries estimated on the apartment subset (the base specification,
linear in price, and the log-linear hedonic specification) out of that file
and writes their coefficients as web/models.json, so the page never carries a
number the write-up does not hold.

Standard library only. Run from the repository root:

    python3 Bachelor/L3/S5/Econometrie1/web/build.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
MD = UNIT / "ProjetEconometrie" / "ModelTraining" / "LinearRegression.md"
OUT = Path(__file__).resolve().parent / "models.json"

# One coefficient row of a printed OLS summary: a name without spaces, then
# six numeric columns (coef, std err, t, P>|t|, 0.025, 0.975). Nothing else in
# the write-up matches this shape (the diagnostic lines carry a colon in their
# name, or fewer numbers).
NUM = r"-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?"
COEF_ROW = re.compile(
    rf"^([A-Za-z][A-Za-z0-9_.]*)\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s+({NUM})\s*$",
    re.M,
)
SECTION = re.compile(r"^### === (.+?) ===\s*$", re.M)


def sections(text: str) -> dict[str, str]:
    """The write-up's OLS blocks, keyed by their dataset name."""
    parts = SECTION.split(text)
    return {parts[i]: parts[i + 1] for i in range(1, len(parts) - 1, 2)}


def parse_spec(body: str) -> dict:
    n = re.search(r"No\. Observations:\s+(\d+)", body)
    r2 = re.search(r"R-squared:\s+([\d.]+)", body)
    coefs = {m.group(1): float(m.group(2)) for m in COEF_ROW.finditer(body)}
    if n is None or r2 is None or not coefs:
        raise SystemExit(f"could not parse a summary out of:\n{body[:400]}")
    return {"n": int(n.group(1)), "r2": float(r2.group(1)), "coef": coefs}


def main() -> None:
    blocks = sections(MD.read_text(encoding="utf-8"))
    linear = parse_spec(blocks["raw_appartement"])
    loglinear = parse_spec(blocks["raw_appartement_log"])
    # Fail loudly rather than write a half-parsed model the page would draw.
    assert set(linear["coef"]) == {"Intercept", "surface_bati", "surface_terrain", "nb_pieces"}, linear["coef"]
    assert set(loglinear["coef"]) == {"Intercept", "nb_pieces", "log_surface_bati", "log_surface_terrain"}, loglinear["coef"]

    data = {
        "source": "ModelTraining/LinearRegression.md, the statsmodels summaries printed for the apartment subset; the fitted models themselves are not committed",
        "held": "each curve holds the other characteristics at the apartment subset's medians: 2 rooms, 1 m2 of land",
        "specs": {
            "linear": {
                "label": "OLS, base specification",
                "target": "price",
                "dataset": "raw_appartement",
                **linear,
            },
            "loglinear": {
                "label": "OLS, log-linear",
                "target": "log_price",
                "dataset": "raw_appartement_log",
                **loglinear,
            },
        },
    }
    OUT.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(UNIT.parent.parent)}: "
          f"{linear['n']} observations, r2 {linear['r2']} (linear), r2 {loglinear['r2']} (log-linear)")


if __name__ == "__main__":
    main()

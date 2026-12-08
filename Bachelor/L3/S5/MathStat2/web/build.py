#!/usr/bin/env python3
"""Build the page's data files from this folder's own tracked files.

Run from the repository root:

    python3 Bachelor/L3/S5/MathStat2/web/build.py

Reads
  data/post-199413-Intima_Media.txt            the raw intima-media study
  TPs/html/TP_Synthese_Fil_Conducteur.html     the notebook's saved R output

Writes
  web/intima.json      one point per subject, plus the recorded t-test
  web/prevalence.json  the recorded one-sample proportion test (HIV study)

Standard library only. Every number written is either read verbatim from those
files or derived from them by the same formula the notebook states (BMI =
weight / (height in m) squared); nothing is estimated. The output is
deterministic, so rerunning rebuilds the same bytes.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
DATA = UNIT / "data" / "post-199413-Intima_Media.txt"
NOTEBOOK = UNIT / "TPs" / "html" / "TP_Synthese_Fil_Conducteur.html"


def die(msg: str) -> None:
    sys.exit(f"build.py: {msg}")


def output_blocks(page: str) -> list[str]:
    """The text of every <pre> of the rendered notebook, tags stripped."""
    blocks = re.findall(r"<pre[^>]*>(.*?)</pre>", page, flags=re.S)
    return [html.unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks]


def need(pattern: str, text: str, what: str) -> re.Match:
    m = re.search(pattern, text)
    if not m:
        die(f"could not read {what} from the notebook output")
    return m


def find_output(blocks: list[str], pattern: str, what: str) -> re.Match:
    """The unique block the notebook's *output* pattern matches.

    Code blocks and the embedded source dump repeat the phrases, so a plain
    substring search is not enough: only the printed output matches a pattern
    that runs to a number.
    """
    hits = [(b, re.search(pattern, b)) for b in blocks]
    hits = [(b, m) for b, m in hits if m]
    if len(hits) != 1:
        die(f"expected exactly one output block holding {what}, found {len(hits)}")
    return hits[0][1]


def read_intima() -> list[dict]:
    """The 110 subjects, as the notebook reads them: spaces, decimal commas."""
    rows = DATA.read_text(encoding="utf-8").strip().splitlines()
    header = rows[0].split()
    want = ["SEXE", "AGE", "taille", "poids", "mesure"]
    missing = [c for c in want if c not in header]
    if missing:
        die(f"data file lacks column(s) {missing}")
    subjects = []
    for line in rows[1:]:
        # split on single spaces: an empty field (a missing value) shows as a
        # double space and must keep its column, so it cannot be collapsed away
        cells = line.rstrip("\n").split(" ")
        if len(cells) != len(header):
            die(f"data row does not match the header: {line!r}")
        row = dict(zip(header, cells))
        taille, poids = float(row["taille"]), float(row["poids"])
        mesure = float(row["mesure"].replace(",", "."))
        bmi = poids / (taille / 100) ** 2  # the notebook's IMC, same formula
        subjects.append({
            "age": int(row["AGE"]),
            "taille": int(taille),
            "poids": int(poids),
            "mesure": mesure,
            "bmi": round(bmi, 2),
            "obese": bmi > 30,  # compared unrounded, as R did
        })
    return subjects


def main() -> None:
    subjects = read_intima()
    blocks = output_blocks(NOTEBOOK.read_text(encoding="utf-8"))

    # ---- the recorded outputs of the notebook, verbatim ----
    count = find_output(blocks, r"Nombre de sujets obèses : (\d+)", "the obese count")
    prop = find_output(blocks, r"Proportion de sujets obèses : ([\d.]+)", "the obese proportion")
    ttest = find_output(blocks, r"(?s)One Sample t-test.*?data:\s+mesure1.*?p-value = ([\d.]+)", "the t-test on obese subjects").string
    stats = need(r"t = ([\d.]+), df = (\d+), p-value = ([\d.]+)", ttest, "the t-test line")
    mean = need(r"mean of x\s*\n\s*([\d.]+)", ttest, "the obese mean")
    ci = need(r"confidence interval:\s*\n\s*([\d.]+)\s+Inf", ttest, "the confidence interval")

    n_obese, prop_obese = int(count.group(1)), float(prop.group(1))
    # the data must reproduce what the notebook printed, or something drifted
    if sum(s["obese"] for s in subjects) != n_obese:
        die("the data file no longer holds %d obese subjects" % n_obese)
    obese_mesure = [s["mesure"] for s in subjects if s["obese"]]
    if round(sum(obese_mesure) / len(obese_mesure), 7) != float(mean.group(1)):
        die("the obese mean computed from the data no longer matches the notebook")
    if round(n_obese / len(subjects), 4) != prop_obese:
        die("the obese proportion computed from the data no longer matches the notebook")

    intima = {
        "source": "data/post-199413-Intima_Media.txt",
        "output": "TPs/html/TP_Synthese_Fil_Conducteur.html",
        "n": len(subjects),
        "n_obese": n_obese,
        "n_other": len(subjects) - n_obese,
        "prop_obese": prop_obese,
        "bmi_cut": 30,
        "mu": float(need(r"greater than ([\d.]+)", ttest, "the tested value").group(1)),
        "mean_obese": float(mean.group(1)),
        "t": float(stats.group(1)),
        "df": int(stats.group(2)),
        "p": float(stats.group(3)),
        "ci_low": float(ci.group(1)),
        "subjects": subjects,
    }

    young = find_output(blocks, r"Nombre de jeunes \(18-25\) : (\d+)", "the 18-25 count")
    table = find_output(blocks, r"(?m)^\s*0\s+1\s*$\s*^\s*(\d+)\s+(\d+)\s*$", "the 18-25 table")
    ptest = find_output(blocks,
                        r"(?s)1-sample proportions test without continuity correction.*?data:\s+nb_pos_jeunes.*?p-value = ([\d.]+)",
                        "the proportion test").string
    pstats = need(r"X-squared = ([\d.]+), df = \d+, p-value = ([\d.]+)", ptest, "the proportion test line")
    pci = need(r"confidence interval:\s*\n\s*([\d.]+)\s+([\d.]+)", ptest, "the proportion CI")
    phat = need(r"sample estimates:\s*\n\s*p\s*\n\s*([\d.]+)", ptest, "the observed proportion")

    negative, positive, n_young = int(table.group(1)), int(table.group(2)), int(young.group(1))
    if negative + positive != n_young:
        die("the 18-25 table no longer adds up to the counted total")
    prevalence = {
        "source": "data/post-199414-prevalsidafric.xls",
        "output": "TPs/html/TP_Synthese_Fil_Conducteur.html",
        "n": n_young,
        "positive": positive,
        "negative": negative,
        "p0": float(need(r"null probability ([\d.]+)", ptest, "the tested proportion").group(1)),
        "p_hat": float(phat.group(1)),
        "chi2": float(pstats.group(1)),
        "p": float(pstats.group(2)),
        "ci_low": float(pci.group(1)),
        "ci_high": float(pci.group(2)),
    }

    for name, payload in (("intima.json", intima), ("prevalence.json", prevalence)):
        path = UNIT / "web" / name
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {path.relative_to(UNIT)}")


if __name__ == "__main__":
    main()

"""Writes resolution.csv, which the Logic course page plots: Part 2 of the project, measured.

Run from the repository root:
    python3 Master/M1/S7/Logic/results/build_data.py

For n = 10, 12 and 14 entities, the course's kb.py extracts a propositional knowledge base from the small
instance's facts; the pair's resolution.py then runs each of its three strategies (naive, set of support, unit) on
the three goals the notebook reports, with the same cap of 100 000 resolvents. One row per run:
    n, clauses, goal, strategy, outcome, resolvents
outcome is "empty clause" (refuted), "saturated" (no contradiction, nothing left to resolve) or "cap" (stopped).
kb.py and the facts are the course's and stay in the private repository; this file is the pair's measurement.
Standard library only; a few minutes, the naive strategy reaching the cap on most goals.
"""
import csv
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
KIT = HERE.parent / "Project" / "solution" / "alpes-advisor"
GOALS = [("provable", "prove", "LocatedIn(aiguille_croche,auvergne_rhone_alpes)"),
         ("refutation", "refute", "LocatedIn(megeve,savoie)"),
         ("unprovable", "prove", "LocatedIn(les_houches,haute_savoie)")]
STRATEGIES = ["naive", "sos", "unit"]
CAP = 100_000


def main():
    sys.path.insert(0, str(KIT / "resolution"))
    from resolution import load, prove
    rows = []
    with tempfile.TemporaryDirectory() as folder:
        for n in (10, 12, 14):
            subprocess.run([sys.executable, str(KIT / "resolution" / "kb.py"), str(KIT / "data" / "small" / "facts.pl"),
                            str(n)], cwd=folder, check=True, capture_output=True)
            kb, atoms = load(str(Path(folder) / f"extract_{n}.txt"))
            for goal_name, mode, atom in GOALS:
                literal = atoms[atom]
                goal = [frozenset([-literal if mode == "prove" else literal])]
                for strategy in STRATEGIES:
                    found, generated = prove(kb, goal, strategy, cap=CAP)
                    outcome = "empty clause" if found else ("cap" if generated >= CAP else "saturated")
                    rows.append({"n": n, "clauses": len(kb), "goal": goal_name, "strategy": strategy,
                                 "outcome": outcome, "resolvents": generated})
                    print(n, goal_name, strategy, outcome, generated, flush=True)
    with open(HERE / "resolution.csv", "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()

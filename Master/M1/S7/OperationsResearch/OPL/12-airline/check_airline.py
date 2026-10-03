"""Check airline.mod: the same program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order) on data1.dat,
solves it twice, with continuous variables (Question 1's linear relaxation)
and with integer ones (Question 2), and re-checks each plan by recomputing
the cost and the coverage of every timeslot. A coverage row is redundant
when another row asks for more from a subset of its shifts; the script
lists those pairs.

Run: python check_airline.py   (conda env operations_research)
"""
import json
from pathlib import Path

import pulp

HERE = Path(__file__).parent
TOLERANCE = 1e-6


def read_dat(path):
    """Read an OPL .dat file made only of `name = value;` lines.

    Takes the file path; returns a dict name -> Python value. The values must
    be numbers or bracketed arrays, which are valid JSON once the OPL text is
    read as is (true for data1.dat; not a general .dat parser).
    """
    data = {}
    for statement in Path(path).read_text().split(";"):
        if "=" in statement:
            name, value = statement.split("=", 1)
            data[name.strip()] = json.loads(value)
    return data


def solve(data, category):
    """Build and solve airline.mod; category is "Continuous" or "Integer".

    Returns the solved PuLP problem and the variables x[1..n].
    """
    n, h = data["n"], data["h"]
    timeslots = range(1, h + 1)
    shifts = range(1, n + 1)
    demand, c, shiftdef = data["demand"], data["c"], data["shiftdef"]

    model = pulp.LpProblem("airline", pulp.LpMinimize)
    x = {j: pulp.LpVariable(f"x_{j}", lowBound=0, cat=category) for j in shifts}
    model += pulp.lpSum(c[j - 1] * x[j] for j in shifts)
    for i in timeslots:
        model += (pulp.lpSum(shiftdef[i - 1][j - 1] * x[j] for j in shifts)
                  >= demand[i - 1], f"coverage_{i}")
    model.solve(pulp.HiGHS(msg=False))
    return model, x


def check(data, values):
    """Recompute the cost and the coverage of every timeslot; return the cost."""
    for i, row in enumerate(data["shiftdef"]):
        covered = sum(a * v for a, v in zip(row, values))
        assert covered >= data["demand"][i] - TOLERANCE, f"slot {i + 1} short"
    return sum(cost * v for cost, v in zip(data["c"], values))


def redundant_rows(data):
    """Return (i, k) pairs where coverage_k implies coverage_i.

    Row k implies row i when k's shifts are a subset of i's and k's demand
    is at least i's: whatever covers k then covers i too (x >= 0).
    """
    rows, demand = data["shiftdef"], data["demand"]
    pairs = []
    for i in range(len(rows)):
        for k in range(len(rows)):
            subset = all(rows[k][j] <= rows[i][j] for j in range(len(rows[i])))
            if i != k and subset and demand[k] >= demand[i] and (
                    rows[i] != rows[k] or demand[k] > demand[i]):
                pairs.append((i + 1, k + 1))
    return pairs


data = read_dat(HERE / "data1.dat")
for category in ("Continuous", "Integer"):
    model, x = solve(data, category)
    values = [x[j].varValue for j in range(1, data["n"] + 1)]
    print(f"== {category}: {pulp.LpStatus[model.status]}")
    print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
    print("x =", [round(v, 4) for v in values])
    print(f"cost recomputed   = {check(data, values):.4f}")
    slack = {i: round(model.constraints[f"coverage_{i}"].slack, 4)
             for i in range(1, data["h"] + 1)}
    print("surplus agents per timeslot:", slack)
for i, k in redundant_rows(data):
    print(f"coverage_{i} is implied by coverage_{k}")

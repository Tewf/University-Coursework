"""Solve euler.mod again, on data1.dat, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The optimum is then confirmed without a solver by a dynamic programme
over the set of columns already used, row after row (2^n states).

Run: python check_euler.py [instance.dat]
"""
import ast
import re
import sys
from pathlib import Path

import pulp


def read_dat(path):
    """Read a simple OPL .dat file of `name = value;` lines into a dict.

    Handles numbers and (nested) arrays written with commas or with spaces only;
    `//` comments are dropped. Not a full OPL data reader: no sets or tuples.
    """
    text = re.sub(r"//[^\n]*", "", Path(path).read_text())
    data = {}
    for statement in text.split(";"):
        if "=" not in statement:
            continue
        name, value = (part.strip() for part in statement.split("=", 1))
        value = re.sub(r"(?<=[\d\]])\s+(?=[-\d\[])", ",", value)  # spaces between items become commas
        data[name] = ast.literal_eval(value)
    return data


def solve(n, c):
    """Solve the model of euler.mod; return (status, objective, column picked in each row)."""
    rows = range(1, n + 1)
    columns = range(1, n + 1)
    model = pulp.LpProblem("euler345", pulp.LpMaximize)
    # dvar boolean x[rows][columns]: 1 when entry (i, j) is one of the picked numbers
    x = {(i, j): pulp.LpVariable(f"x_{i}_{j}", cat="Binary") for i in rows for j in columns}
    # sum of the picked entries
    model += pulp.lpSum(c[i][j] * x[i, j] for i in rows for j in columns)
    # exactly one entry picked in each row
    for i in rows:
        model += pulp.lpSum(x[i, j] for j in columns) == 1
    # exactly one entry picked in each column
    for j in columns:
        model += pulp.lpSum(x[i, j] for i in rows) == 1
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    pick = {i: next(j for j in columns if x[i, j].value() > 0.5) for i in rows}
    return pulp.LpStatus[model.status], pulp.value(model.objective), pick


def best_by_dynamic_programme(matrix):
    """Largest sum with one entry per row and per column, matrix 0-indexed.

    best[used] is the best sum over the first popcount(used) rows when exactly
    the columns in the bit mask `used` are taken.
    """
    n = len(matrix)
    best = {0: 0}
    for row in matrix:
        following = {}
        for used, total in best.items():
            for j in range(n):
                if not used >> j & 1:
                    key = used | 1 << j
                    following[key] = max(following.get(key, 0), total + row[j])
        best = following
    return best[(1 << n) - 1]


instance = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("data1.dat")
data = read_dat(instance)
n = data["n"]
c = {i: dict(enumerate(data["c"][i - 1], start=1)) for i in range(1, n + 1)}  # c[i][j], from 1
status, objective, pick = solve(n, c)
print(f"Model on {Path(instance).name}: status {status}, optimum {objective:g}")
print("  picked entries: " + ", ".join(f"({i},{pick[i]})={c[i][pick[i]]}" for i in pick))
assert sorted(pick.values()) == list(range(1, n + 1))   # one per column too
assert sum(c[i][pick[i]] for i in pick) == objective
print(f"  recomputed sum {sum(c[i][pick[i]] for i in pick)}, one entry per row and per column")
print(f"Dynamic programme (no solver): optimum {best_by_dynamic_programme(data['c'])}")

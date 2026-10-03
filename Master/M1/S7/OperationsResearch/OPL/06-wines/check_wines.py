"""Solve wines.mod again on InstanceA.dat, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, read from the same .dat file, and the same
variables and constraints, in the same order and under the same names (OPL
ranges start at 1, so the arrays are dicts keyed from 1). The solution is then
re-checked by plain arithmetic.

Run: python check_wines.py [file.dat]   (InstanceA.dat by default)
"""
import ast
import sys
from pathlib import Path

import pulp


def read_dat(path):
    """Read a simple OPL .dat file (`name = value;` entries of numbers, arrays and
    sets) into a dict of Python values; sets `{...}` become lists."""
    text = "\n".join(line.split("//")[0] for line in Path(path).read_text().splitlines())
    entries = {}
    for statement in text.split(";"):
        if "=" in statement:
            name, value = statement.split("=", 1)
            entries[name.strip()] = ast.literal_eval(value.strip().replace("{", "[").replace("}", "]"))
    return entries


def from_one(values):
    """Key a Python list from 1, as an OPL array over 1..n is."""
    return {k: value for k, value in enumerate(values, start=1)}


# Data, loaded as the .mod loads it
dat = read_dat(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("InstanceA.dat"))
n = dat["n"]                                   # number of wines
m = dat["m"]                                   # number of grapes
wines = range(1, n + 1)
grapes = range(1, m + 1)
c = from_one(dat["c"])                         # profit per litre of wine j
s = from_one(dat["s"])                         # stock in litres of grape i
p = {(i, j): dat["p"][i - 1][j - 1] for i in grapes for j in wines}  # percent of grape i in wine j
d = from_one(dat["d"])                         # minimum demand in litres of wine j
v = dat["v"]                                   # resale price of a litre of any grape


def solve():
    """Build and solve the model; return (status, objective, x, r)."""
    model = pulp.LpProblem("wines", pulp.LpMaximize)
    # dvar float+ x[wines]: litres of wine j produced
    x = {j: pulp.LpVariable(f"x_{j}", lowBound=0) for j in wines}
    # dvar float+ r[grapes]: litres of grape i resold
    r = {i: pulp.LpVariable(f"r_{i}", lowBound=0) for i in grapes}
    # profit of the wines plus the resale of the leftover juice
    model += pulp.lpSum(c[j] * x[j] for j in wines) + v * pulp.lpSum(r[i] for i in grapes)
    # grape used plus grape resold within the stock
    for i in grapes:
        model += pulp.lpSum(0.01 * p[i, j] * x[j] for j in wines) + r[i] <= s[i]
    # minimum demand of each wine
    for j in wines:
        model += x[j] >= d[j]
    model.solve(pulp.HiGHS(msg=False))
    return (pulp.LpStatus[model.status], pulp.value(model.objective),
            {j: x[j].value() for j in wines}, {i: r[i].value() for i in grapes})


def verify(objective, x, r):
    """Recompute the profit and every constraint from the solution values alone."""
    tolerance = 1e-6
    profit = sum(c[j] * x[j] for j in wines) + v * sum(r[i] for i in grapes)
    assert abs(profit - objective) < tolerance, "objective does not match the values"
    assert min(list(x.values()) + list(r.values())) >= -tolerance
    for i in grapes:
        assert sum(p[i, j] * x[j] for j in wines) / 100 + r[i] <= s[i] + tolerance
    for j in wines:
        assert x[j] >= d[j] - tolerance
    return profit


status, objective, x, r = solve()
print(f"status {status}, optimum {objective:g} euros")
for j in wines:
    print(f"  wine {j}: {x[j]:g} l")
for i in grapes:
    print(f"  grape {i} resold: {r[i]:g} l")
print(f"  recomputed profit {verify(objective, x, r):g}, all constraints hold")

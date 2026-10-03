"""Solve the provided lotsizing.mod again, on data1.dat, in PuLP with HiGHS.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The optimum is then confirmed without a solver by the classic
dynamic programme for uncapacitated lot sizing (Wagner and Whitin, 1958):
some optimal plan makes each day's production cover a run of whole demands.

Run: python check_lotsizing.py [instance.dat]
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


def solve(data):
    """Solve the model of lotsizing.mod; return (status, objective, x, I, y)."""
    nbDays = data["nbDays"]
    days = range(1, nbDays + 1)
    d, c, h, f = ({t: data[key][t - 1] for t in days} for key in "dchf")
    # M[t]: demand still to come from day t on, the most day t can usefully make
    M = {t1: sum(d[t2] for t2 in range(t1, nbDays + 1)) for t1 in days}
    model = pulp.LpProblem("lotsizing", pulp.LpMinimize)
    x = {t: pulp.LpVariable(f"x_{t}", lowBound=0) for t in days}   # made on day t
    I = {t: pulp.LpVariable(f"I_{t}", lowBound=0) for t in days}   # stock at the end of day t
    y = {t: pulp.LpVariable(f"y_{t}", cat="Binary") for t in days}  # 1 when day t produces
    # production costs + storage costs + fixed costs
    model += (pulp.lpSum(c[t] * x[t] for t in days)
              + pulp.lpSum(h[t] * I[t] for t in days)
              + pulp.lpSum(f[t] * y[t] for t in days))
    # flow constraints
    model += x[1] - I[1] == d[1]
    for t in range(2, nbDays + 1):
        model += x[t] + I[t - 1] - I[t] == d[t]
    # constraint to define y
    for t in days:
        model += x[t] <= M[t] * y[t]
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    values = [{t: var[t].value() for t in days} for var in (x, I, y)]
    return (pulp.LpStatus[model.status], pulp.value(model.objective), *values)


def wagner_whitin(data):
    """Cheapest plan by dynamic programming over 'day s makes days s..e'."""
    n = data["nbDays"]
    d, c, h, f = (data[key] for key in "dchf")   # 0-indexed lists here
    best = [0.0] + [float("inf")] * n              # best[e]: cheapest cover of days 0..e-1
    for e in range(1, n + 1):
        for s in range(e):
            cost = f[s]
            for k in range(s, e):                   # day k's demand is made on day s
                cost += c[s] * d[k] + sum(h[j] for j in range(s, k)) * d[k]
            best[e] = min(best[e], best[s] + cost)
    return best[n]


instance = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("data1.dat")
data = read_dat(instance)
status, objective, x, I, y = solve(data)
print(f"Model on {Path(instance).name}: status {status}, optimum {objective:g}")
for t in x:
    if y[t] > 0.5:
        print(f"  production on day {t} of {x[t]:g} units")
print(f"  end-of-day stocks: {[round(I[t], 6) for t in I]}")
print(f"Dynamic programme (no solver): optimum {wagner_whitin(data):g}")

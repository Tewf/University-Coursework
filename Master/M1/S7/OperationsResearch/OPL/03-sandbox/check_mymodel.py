"""Solve mymodel.mod again on data1.dat, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, read from the same .dat file, and the same
variables and constraints, in the same order and under the same names (OPL
ranges start at 1, so the arrays are dicts keyed from 1). The solution is then
re-checked by plain arithmetic, including that the cheap tiers fill first.

Run: python check_mymodel.py [file.dat]   (data1.dat by default)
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


# Data, loaded as the .mod loads it
dat = read_dat(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("data1.dat"))
plants = range(1, dat["nbPlants"] + 1)
retailers = range(1, dat["nbRetailers"] + 1)
tiers = range(1, dat["nbTiers"] + 1)
transport = {(i, j): dat["transport"][i - 1][j - 1] for i in plants for j in retailers}
demand = {j: dat["demand"][j - 1] for j in retailers}
tierCapacity = {(i, t): dat["tierCapacity"][i - 1][t - 1] for i in plants for t in tiers}
tierCost = {(i, t): dat["tierCost"][i - 1][t - 1] for i in plants for t in tiers}
minProduction = dat["minProduction"]


def solve():
    """Build and solve the model; return (status, objective, x, y)."""
    model = pulp.LpProblem("mymodel", pulp.LpMinimize)
    # dvar float+ x[plants][retailers]: phones shipped from plant i to retailer j
    x = {(i, j): pulp.LpVariable(f"x_{i}_{j}", lowBound=0) for i in plants for j in retailers}
    # dvar float+ y[plants][tiers]: phones made at plant i within tier t
    y = {(i, t): pulp.LpVariable(f"y_{i}_{t}", lowBound=0) for i in plants for t in tiers}
    # transport cost plus tiered production cost
    model += (pulp.lpSum(transport[i, j] * x[i, j] for i in plants for j in retailers)
              + pulp.lpSum(tierCost[i, t] * y[i, t] for i in plants for t in tiers))
    # a plant ships what its tiers make
    for i in plants:
        model += pulp.lpSum(x[i, j] for j in retailers) == pulp.lpSum(y[i, t] for t in tiers)
    # each retailer receives its demand
    for j in retailers:
        model += pulp.lpSum(x[i, j] for i in plants) == demand[j]
    # tier widths
    for i in plants:
        for t in tiers:
            model += y[i, t] <= tierCapacity[i, t]
    # production floor
    for i in plants:
        model += pulp.lpSum(y[i, t] for t in tiers) >= minProduction
    model.solve(pulp.HiGHS(msg=False))
    return (pulp.LpStatus[model.status], pulp.value(model.objective),
            {key: var.value() for key, var in x.items()}, {key: var.value() for key, var in y.items()})


def verify(objective, x, y):
    """Recompute the cost and every constraint from the solution values alone."""
    tolerance = 1e-6
    cost = (sum(transport[key] * x[key] for key in x) + sum(tierCost[key] * y[key] for key in y))
    assert abs(cost - objective) < tolerance * max(1, cost), "objective does not match the values"
    assert min(list(x.values()) + list(y.values())) >= -tolerance
    for i in plants:
        made = sum(y[i, t] for t in tiers)
        assert abs(sum(x[i, j] for j in retailers) - made) < tolerance
        assert made >= minProduction - tolerance
        for t in tiers:
            assert y[i, t] <= tierCapacity[i, t] + tolerance
            # a dearer tier is used only once the cheaper one before it is full
            if t > 1 and y[i, t] > tolerance:
                assert y[i, t - 1] >= tierCapacity[i, t - 1] - tolerance
    for j in retailers:
        assert abs(sum(x[i, j] for i in plants) - demand[j]) < tolerance
    return cost


status, objective, x, y = solve()
print(f"status {status}, optimum {objective:.2f} euros per day")
for i in plants:
    print(f"  plant {i}: tiers " + " / ".join(f"{y[i, t]:g}" for t in tiers)
          + ", ships " + " / ".join(f"{x[i, j]:g}" for j in retailers))
print(f"  recomputed cost {verify(objective, x, y):.2f}, all constraints hold, tiers fill in order")

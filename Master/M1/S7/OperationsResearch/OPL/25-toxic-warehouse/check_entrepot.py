"""Solve entrepot.mod again, on InstanceA.dat, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The storage plan is then re-checked pair by pair, and the optimum
against the largest set of mutually incompatible products (each needs its own
warehouse), found by trying every subset.

Run: python check_entrepot.py [instance.dat]
"""
import ast
import re
import sys
from itertools import combinations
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
    """Solve the model of entrepot.mod; return (status, objective, warehouse of each product)."""
    I = range(1, n + 1)
    K = range(1, n + 1)   # candidate warehouses: one per product is always enough
    model = pulp.LpProblem("entrepot", pulp.LpMinimize)
    # dvar boolean x[I][K]: 1 when product i is stored in warehouse k
    x = {(i, k): pulp.LpVariable(f"x_{i}_{k}", cat="Binary") for i in I for k in K}
    # dvar boolean y[K]: 1 when warehouse k is used
    y = {k: pulp.LpVariable(f"y_{k}", cat="Binary") for k in K}
    # number of warehouses used
    model += pulp.lpSum(y[k] for k in K)
    # every product is stored in exactly one warehouse
    for i in I:
        model += pulp.lpSum(x[i, k] for k in K) == 1
    # a product only goes into a used warehouse
    for i in I:
        for k in K:
            model += x[i, k] <= y[k]
    # two incompatible products never share a warehouse (either half of c may flag the pair)
    for i in I:
        for j in I:
            for k in K:
                if i < j and (c[i][j] == 1 or c[j][i] == 1):
                    model += x[i, k] + x[j, k] <= 1
    # symmetry breaking: the used warehouses are the first ones
    for k in K:
        if k < n:
            model += y[k + 1] <= y[k]
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    store = {i: next(k for k in K if x[i, k].value() > 0.5) for i in I}
    return pulp.LpStatus[model.status], pulp.value(model.objective), store


def largest_incompatible_group(n, c):
    """Largest set of products that are pairwise incompatible, by trying every subset."""
    for size in range(n, 0, -1):
        for group in combinations(range(1, n + 1), size):
            if all(c[i][j] == 1 or c[j][i] == 1 for i, j in combinations(group, 2)):
                return group
    return ()


instance = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("InstanceA.dat")
data = read_dat(instance)
n = data["n"]
c = {i: dict(enumerate(data["c"][i - 1], start=1)) for i in range(1, n + 1)}  # c[i][j], from 1
status, objective, store = solve(n, c)
print(f"Model on {Path(instance).name}: status {status}, optimum {objective:g} warehouses")
for k in sorted(set(store.values())):
    print(f"  warehouse {k}: products {[i for i in store if store[i] == k]}")
for i, j in combinations(range(1, n + 1), 2):
    assert not ((c[i][j] == 1 or c[j][i] == 1) and store[i] == store[j])
assert len(set(store.values())) == objective
print(f"  recomputed: {len(set(store.values()))} warehouses, no incompatible pair shares one")
group = largest_incompatible_group(n, c)
print(f"Lower bound (no solver): products {list(group)} are pairwise incompatible, "
      f"so at least {len(group)} warehouses")

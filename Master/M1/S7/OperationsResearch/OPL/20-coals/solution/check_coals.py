"""Solve coals.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The solution is then re-checked by arithmetic, and the optimum by a
second route that needs no binary variable: every admissible set of four coals
is tried as a plain linear program.

Run: python check_coals.py
"""
from itertools import combinations

import pulp

# Data, as in the .mod
c = dict(enumerate([12, 14, 17, 10, 13, 9, 15, 11], start=1))  # price of each coal, euros per kg
s = dict(enumerate([0.02, 0.025, 0.01, 0.05, 0.01, 0.05, 0.02, 0.015], start=1))  # silicon share
coals = range(1, 9)   # coals C1 to C8
nbInMix = 4           # exactly this many coal types enter the mix
minShare = 0.05       # a coal in the mix is at least 5 % of it
maxSilicon = 0.018    # the mix holds at most 1.8 % silicon
solver = pulp.HiGHS(msg=False, timeLimit=120)


def solve_mip():
    """Solve the mixed-integer model of coals.mod; return (status, objective, x, y)."""
    model = pulp.LpProblem("coals", pulp.LpMinimize)
    # dvar float+ x[coals]: kilograms of each coal in one kilogram of mix
    x = {i: pulp.LpVariable(f"x_{i}", lowBound=0) for i in coals}
    # dvar boolean y[coals]: 1 when the coal is part of the mix
    y = {i: pulp.LpVariable(f"y_{i}", cat="Binary") for i in coals}
    # cost of one kilogram of mix
    model += pulp.lpSum(c[i] * x[i] for i in coals)
    # the parts make up exactly one kilogram
    model += pulp.lpSum(x[i] for i in coals) == 1
    # exactly four coal types are used
    model += pulp.lpSum(y[i] for i in coals) == nbInMix
    # a used coal is at least 5 % of the mix, an unused one is absent
    for i in coals:
        model += x[i] >= minShare * y[i]
        model += x[i] <= y[i]
    # silicon cap on the whole mix
    model += pulp.lpSum(s[i] * x[i] for i in coals) <= maxSilicon
    # C1 in the mix forces C3
    model += y[1] <= y[3]
    # C4 in the mix forces C6
    model += y[4] <= y[6]
    model.solve(solver)
    shares = {i: x[i].value() for i in coals}
    used = {i: round(y[i].value()) for i in coals}
    return pulp.LpStatus[model.status], pulp.value(model.objective), shares, used


def verify(objective, shares, used):
    """Recompute the cost and every constraint from the solution values alone."""
    tolerance = 1e-6
    cost = sum(c[i] * shares[i] for i in coals)
    assert abs(cost - objective) < tolerance
    assert abs(sum(shares.values()) - 1) < tolerance
    assert sum(used.values()) == nbInMix
    for i in coals:
        assert minShare * used[i] - tolerance <= shares[i] <= used[i] + tolerance
    assert sum(s[i] * shares[i] for i in coals) <= maxSilicon + tolerance
    assert used[1] <= used[3] and used[4] <= used[6]
    return cost


def best_by_enumeration():
    """Try every set of four coals the two inclusion rules allow, as a plain LP.

    Returns (cheapest cost, its coal set, how many sets were feasible).
    """
    best_cost, best_set, feasible = None, None, 0
    for chosen in combinations(coals, nbInMix):
        if (1 in chosen and 3 not in chosen) or (4 in chosen and 6 not in chosen):
            continue
        lp = pulp.LpProblem("one_set", pulp.LpMinimize)
        share = {i: pulp.LpVariable(f"share_{i}", lowBound=minShare) for i in chosen}
        lp += pulp.lpSum(c[i] * share[i] for i in chosen)
        lp += pulp.lpSum(share.values()) == 1
        lp += pulp.lpSum(s[i] * share[i] for i in chosen) <= maxSilicon
        lp.solve(solver)
        if pulp.LpStatus[lp.status] != "Optimal":
            continue
        feasible += 1
        cost = pulp.value(lp.objective)
        if best_cost is None or cost < best_cost:
            best_cost, best_set = cost, chosen
    return best_cost, best_set, feasible


status, objective, shares, used = solve_mip()
print(f"Mixed-integer model: status {status}, optimum {objective:.6g} euros per kg of mix")
for i in coals:
    if used[i]:
        print(f"  C{i}: {shares[i]:.6g} kg")
print(f"  recomputed cost {verify(objective, shares, used):.6g}, all constraints hold")
best_cost, best_set, feasible = best_by_enumeration()
names = ", ".join(f"C{i}" for i in best_set)
print(f"Enumeration: {feasible} feasible four-coal sets, cheapest {best_cost:.6g} with {names}")

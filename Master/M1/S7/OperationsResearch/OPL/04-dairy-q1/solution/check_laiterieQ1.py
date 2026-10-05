"""Solve laiterieQ1.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the array is a dict keyed
from 1). The solution is then re-checked by plain arithmetic.

Run: python check_laiterieQ1.py
"""
import pulp

# Data, as in the .mod
c = {1: 20, 2: 25, 3: 15, 4: 0.25}  # euros per kg of Abondance, Beaufort, Reblochon; euros per litre of milk


def solve():
    """Build and solve the model; return (status, objective, values by variable name)."""
    model = pulp.LpProblem("laiterieQ1", pulp.LpMaximize)
    # dvar float+ xAb, xBe, xRe: kg of each cheese made this week
    xAb = pulp.LpVariable("xAb", lowBound=0)
    xBe = pulp.LpVariable("xBe", lowBound=0)
    xRe = pulp.LpVariable("xRe", lowBound=0)
    # dvar float+ uA, uM, uT: litres of each milk left unused and sold
    uA = pulp.LpVariable("uA", lowBound=0)
    uM = pulp.LpVariable("uM", lowBound=0)
    uT = pulp.LpVariable("uT", lowBound=0)
    # revenue from cheese and from the unused milk
    model += c[1] * xAb + c[2] * xBe + c[3] * xRe + c[4] * (uA + uM + uT)
    # milkA: 5000 l, used or sold
    model += 5 * xAb + 5 * xBe + 2 * xRe + uA == 5000, "milkA"
    # milkM: 1000 l, used or sold
    model += 3 * xAb + uM == 1000, "milkM"
    # milkT: 4000 l, used or sold
    model += 2 * xAb + 5 * xBe + 4 * xRe + uT == 4000, "milkT"
    # labour: at most 250 hours, in minutes
    model += 15 * xAb + 30 * xBe + 10 * xRe <= 250 * 60, "labour"
    model.solve(pulp.HiGHS(msg=False))
    values = {v.name: v.value() for v in (xAb, xBe, xRe, uA, uM, uT)}
    return pulp.LpStatus[model.status], pulp.value(model.objective), values


def verify(objective, v):
    """Recompute the revenue and every constraint from the solution values alone."""
    tolerance = 1e-6
    revenue = c[1] * v["xAb"] + c[2] * v["xBe"] + c[3] * v["xRe"] + c[4] * (v["uA"] + v["uM"] + v["uT"])
    assert abs(revenue - objective) < tolerance, "objective does not match the values"
    assert min(v.values()) >= -tolerance
    assert abs(5 * v["xAb"] + 5 * v["xBe"] + 2 * v["xRe"] + v["uA"] - 5000) < tolerance
    assert abs(3 * v["xAb"] + v["uM"] - 1000) < tolerance
    assert abs(2 * v["xAb"] + 5 * v["xBe"] + 4 * v["xRe"] + v["uT"] - 4000) < tolerance
    assert 15 * v["xAb"] + 30 * v["xBe"] + 10 * v["xRe"] <= 250 * 60 + tolerance
    return revenue


status, objective, values = solve()
print(f"status {status}, optimum {objective:.4f} euros")
for name, value in values.items():
    print(f"  {name} = {value:.4f}")
print(f"  recomputed revenue {verify(objective, values):.4f}, all constraints hold")

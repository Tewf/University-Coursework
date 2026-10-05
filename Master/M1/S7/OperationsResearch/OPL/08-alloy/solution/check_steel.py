"""Solve steel.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the array is a dict keyed
from 1). The solution is then re-checked by plain arithmetic.

Run: python check_steel.py
"""
import pulp

# Data, as in the .mod; every quantity in kg
c = {1: 20, 2: 25, 3: 22}  # euros per kg of aluminium, iron, zinc


def solve():
    """Build and solve the model; return (status, objective, values by variable name)."""
    model = pulp.LpProblem("steel", pulp.LpMinimize)
    # dvar float+ xA, xF, xZ: kg of aluminium, iron and zinc
    xA = pulp.LpVariable("xA", lowBound=0)
    xF = pulp.LpVariable("xF", lowBound=0)
    xZ = pulp.LpVariable("xZ", lowBound=0)
    # dvar float+ xTot: kg of alloy
    xTot = pulp.LpVariable("xTot", lowBound=0)
    # purchase cost
    model += c[1] * xA + c[2] * xF + c[3] * xZ
    # market availability of each metal
    model += xA <= 40000
    model += xF <= 30000
    model += xZ <= 20000
    # the alloy is the three metals together
    model += xA + xF + xZ == xTot
    # carbon between 2 % and 3 %
    model += 0.016 * xA + 0.035 * xF <= 0.03 * xTot
    model += 0.016 * xA + 0.035 * xF >= 0.02 * xTot
    # manganese between 1.2 % and 1.7 %
    model += 0.013 * xA + 0.008 * xF + 0.04 * xZ <= 0.017 * xTot
    model += 0.013 * xA + 0.008 * xF + 0.04 * xZ >= 0.012 * xTot
    # at least 60 tonnes
    model += xTot >= 60000
    model.solve(pulp.HiGHS(msg=False))
    values = {v.name: v.value() for v in (xA, xF, xZ, xTot)}
    return pulp.LpStatus[model.status], pulp.value(model.objective), values


def verify(objective, v):
    """Recompute the cost and every constraint from the solution values alone."""
    tolerance = 1e-6
    cost = c[1] * v["xA"] + c[2] * v["xF"] + c[3] * v["xZ"]
    assert abs(cost - objective) < tolerance * max(1, abs(cost)), "objective does not match the values"
    assert min(v.values()) >= -tolerance
    assert v["xA"] <= 40000 + tolerance and v["xF"] <= 30000 + tolerance and v["xZ"] <= 20000 + tolerance
    total = v["xA"] + v["xF"] + v["xZ"]
    assert abs(total - v["xTot"]) < tolerance * total
    carbon = (0.016 * v["xA"] + 0.035 * v["xF"]) / total
    manganese = (0.013 * v["xA"] + 0.008 * v["xF"] + 0.04 * v["xZ"]) / total
    assert 0.02 - tolerance <= carbon <= 0.03 + tolerance
    assert 0.012 - tolerance <= manganese <= 0.017 + tolerance
    assert total >= 60000 - tolerance
    return cost, carbon, manganese


status, objective, values = solve()
print(f"status {status}, optimum {objective:.2f} euros")
for name, value in values.items():
    print(f"  {name} = {value:.4f} kg")
cost, carbon, manganese = verify(objective, values)
print(f"  recomputed cost {cost:.2f}, carbon {100 * carbon:.4f} %, manganese {100 * manganese:.4f} %, all constraints hold")

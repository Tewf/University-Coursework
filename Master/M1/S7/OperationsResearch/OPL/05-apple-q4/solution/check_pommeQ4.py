"""Solve pommeQ4.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The solution is then re-checked by plain arithmetic.

Run: python check_pommeQ4.py
"""
import pulp

# Data, as in the .mod
c = {1: 1.6, 2: 1.85, 3: 0.53, 4: 2.73, 5: 1.43, 6: 2.05, 7: 110, 8: 130}
plants = range(1, 3)                       # 1 = Arras, 2 = Reims
retailers = range(1, 4)                    # 1 = Bruxelles, 2 = Paris, 3 = Lille
demand = {1: 500, 2: 1000, 3: 500}         # phones per day each retailer receives
capacity = {1: 1200, 2: 1100}              # phones a plant can make per day
minProduction = 600                        # the floor per plant
totalOrder = 2000                          # phones to make per day


def solve():
    """Build and solve the model; return (status, objective, x, prod)."""
    model = pulp.LpProblem("pommeQ4", pulp.LpMinimize)
    # dvar float+ x[plants][retailers]: phones shipped from plant i to retailer j
    x = {(i, j): pulp.LpVariable(f"x_{i}_{j}", lowBound=0) for i in plants for j in retailers}
    # dvar float+ prod[plants]: phones made at plant i
    prod = {i: pulp.LpVariable(f"prod_{i}", lowBound=0) for i in plants}
    # transport cost of every arc plus production cost of every plant
    model += (pulp.lpSum(c[3 * (i - 1) + j] * x[i, j] for i in plants for j in retailers)
              + pulp.lpSum(c[6 + i] * prod[i] for i in plants))
    # a plant ships exactly what it makes
    for i in plants:
        model += pulp.lpSum(x[i, j] for j in retailers) == prod[i]
    # each retailer receives its share
    for j in retailers:
        model += pulp.lpSum(x[i, j] for i in plants) == demand[j]
    # capacity of each plant
    for i in plants:
        model += prod[i] <= capacity[i]
    # floor of each plant
    for i in plants:
        model += prod[i] >= minProduction
    # the whole order
    model += pulp.lpSum(prod[i] for i in plants) == totalOrder
    model.solve(pulp.HiGHS(msg=False))
    shipped = {key: var.value() for key, var in x.items()}
    made = {i: var.value() for i, var in prod.items()}
    return pulp.LpStatus[model.status], pulp.value(model.objective), shipped, made


def verify(objective, x, prod):
    """Recompute the cost and every constraint from the solution values alone."""
    tolerance = 1e-6
    cost = (sum(c[3 * (i - 1) + j] * x[i, j] for i in plants for j in retailers)
            + sum(c[6 + i] * prod[i] for i in plants))
    assert abs(cost - objective) < tolerance, "objective does not match the values"
    assert min(x.values()) >= -tolerance
    for i in plants:
        assert abs(sum(x[i, j] for j in retailers) - prod[i]) < tolerance
        assert minProduction - tolerance <= prod[i] <= capacity[i] + tolerance
    for j in retailers:
        assert abs(sum(x[i, j] for i in plants) - demand[j]) < tolerance
    assert abs(sum(prod.values()) - totalOrder) < tolerance
    return cost


status, objective, x, prod = solve()
print(f"status {status}, optimum {objective:.2f} euros per day")
for i, plant in zip(plants, ("Arras", "Reims")):
    print(f"  {plant}: makes {prod[i]:g}, ships Bruxelles {x[i, 1]:g}, Paris {x[i, 2]:g}, Lille {x[i, 3]:g}")
print(f"  recomputed cost {verify(objective, x, prod):.2f}, all constraints hold")

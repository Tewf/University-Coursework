"""Check wines.mod (Q2): the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order), solves it,
re-checks the prices by recomputing the bill and both constraints, and then
solves the cooperative's own production program on the same data: by strong
duality both optima must be equal, and HiGHS's duals of the production
program must be a price vector as cheap as the one found here.

Run: python check_wines.py   (conda env operations_research)
"""
import pulp

TOLERANCE = 1e-6

c = [5000, 1000, 4000]  # stock in litres of each grape
grapes = range(1, 4)    # Cabernet Franc, Cabernet Sauvignon, Merlot
wines = range(1, 3)     # blends A and B
p = {(1, 1): 0.30, (1, 2): 0.50,
     (2, 1): 0.20, (2, 2): 0.10,
     (3, 1): 0.50, (3, 2): 0.40}
profit = {1: 7, 2: 5}

model = pulp.LpProblem("wines_q2", pulp.LpMinimize)
y = {i: pulp.LpVariable(f"y_{i}", lowBound=0) for i in grapes}
model += pulp.lpSum(c[i - 1] * y[i] for i in grapes)
for j in wines:
    model += (pulp.lpSum(p[i, j] * y[i] for i in grapes) >= profit[j],
              f"competitive_{j}")
model.solve(pulp.HiGHS(msg=False))

prices = {i: y[i].varValue for i in grapes}
print(f"status = {pulp.LpStatus[model.status]}")
print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
print("y =", {i: round(v, 4) for i, v in prices.items()})
for j in wines:
    earned = sum(p[i, j] * prices[i] for i in grapes)
    assert earned >= profit[j] - TOLERANCE
    print(f"blend {j}: grapes of one litre sell for {earned:.4f} >= {profit[j]}")
bill = sum(c[i - 1] * prices[i] for i in grapes)
print(f"bill recomputed = {bill:.4f}")

# The cooperative's own program: max 7 xA + 5 xB within the stocks.
production = pulp.LpProblem("wines_q1", pulp.LpMaximize)
x = {j: pulp.LpVariable(f"x_{j}", lowBound=0) for j in wines}
production += pulp.lpSum(profit[j] * x[j] for j in wines)
for i in grapes:
    production += (pulp.lpSum(p[i, j] * x[j] for j in wines) <= c[i - 1],
                   f"stock_{i}")
production.solve(pulp.HiGHS(msg=False))
print(f"production optimum = {pulp.value(production.objective):.4f}, "
      f"x = {[round(x[j].varValue, 4) for j in wines]}")
# HiGHS minimises -objective for a maximisation, so its duals come back negated.
duals = {i: -production.constraints[f"stock_{i}"].pi for i in grapes}
print("duals of the stocks (HiGHS) =", {i: round(v, 4) for i, v in duals.items()})
print(f"bill at those duals = {sum(c[i - 1] * duals[i] for i in grapes):.4f}")

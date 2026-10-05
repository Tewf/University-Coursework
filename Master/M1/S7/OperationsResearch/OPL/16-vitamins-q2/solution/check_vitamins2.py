"""Check vitamins2.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order), solves it,
re-checks the prices by recomputing the revenue and every food's row, and
then reads the duals of the six food rows: they must be a diet as cheap as
15-vitamins' optimum (strong duality).

Run: python check_vitamins2.py   (conda env operations_research)
"""
import pulp

TOLERANCE = 1e-6

vitamins = range(1, 3)             # 1 = vitamin A, 2 = vitamin C
c = [9, 19]                        # units of A and of C the family needs
food = range(1, 7)
content = [[1, 0, 2, 2, 1, 2],     # units of A per kg of each food
           [0, 1, 3, 1, 3, 2]]     # units of C per kg of each food
price = [35, 30, 60, 50, 27, 22]   # price of each food per kg

model = pulp.LpProblem("vitamins2", pulp.LpMaximize)
w = {v: pulp.LpVariable(f"w_{v}", lowBound=0) for v in vitamins}
model += pulp.lpSum(c[v - 1] * w[v] for v in vitamins)
for f in food:
    model += (pulp.lpSum(content[v - 1][f - 1] * w[v] for v in vitamins)
              <= price[f - 1], f"competitive_{f}")
model.solve(pulp.HiGHS(msg=False))

prices = [w[v].varValue for v in vitamins]
print(f"status = {pulp.LpStatus[model.status]}")
print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
print(f"w_A = {prices[0]:.4f}, w_C = {prices[1]:.4f}")
for f in food:
    in_tablets = content[0][f - 1] * prices[0] + content[1][f - 1] * prices[1]
    assert in_tablets <= price[f - 1] + TOLERANCE
    print(f"food {f}: its vitamins cost {in_tablets:.4f} in tablets "
          f"<= {price[f - 1]}")
print(f"revenue recomputed = {9 * prices[0] + 19 * prices[1]:.4f}")
# HiGHS minimises -objective for a maximisation, so its duals come back negated.
diet = [-model.constraints[f"competitive_{f}"].pi + 0.0 for f in food]
print("duals of the food rows (HiGHS) =", [round(k, 4) for k in diet])
print(f"cost of that diet = {sum(p * k for p, k in zip(price, diet)):.4f}")

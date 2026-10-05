"""Check vitamins.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order), solves it,
re-checks the purchase by recomputing its cost and the vitamins it brings,
and prints the duals of the two vitamin rows, which are the tablet prices
that 16-vitamins-q2 asks for.

Run: python check_vitamins.py   (conda env operations_research)
"""
import pulp

TOLERANCE = 1e-6

food = range(1, 7)
c = [35, 30, 60, 50, 27, 22]       # price of each food per kg
vitamins = range(1, 3)             # 1 = vitamin A, 2 = vitamin C
content = [[1, 0, 2, 2, 1, 2],     # units of A per kg of each food
           [0, 1, 3, 1, 3, 2]]     # units of C per kg of each food
need = [9, 19]

model = pulp.LpProblem("vitamins", pulp.LpMinimize)
x = {f: pulp.LpVariable(f"x_{f}", lowBound=0) for f in food}
model += pulp.lpSum(c[f - 1] * x[f] for f in food)
for v in vitamins:
    model += (pulp.lpSum(content[v - 1][f - 1] * x[f] for f in food)
              >= need[v - 1], f"enoughVitamin_{v}")
model.solve(pulp.HiGHS(msg=False))

kilograms = [x[f].varValue for f in food]
print(f"status = {pulp.LpStatus[model.status]}")
print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
print("x =", [round(k, 4) for k in kilograms])
for v in vitamins:
    brought = sum(a * k for a, k in zip(content[v - 1], kilograms))
    assert brought >= need[v - 1] - TOLERANCE
    print(f"vitamin {'AC'[v - 1]}: {brought:.4f} units >= {need[v - 1]}")
print(f"cost recomputed = {sum(p * k for p, k in zip(c, kilograms)):.4f}")
# A minimisation: HiGHS's row duals already have CPLEX's sign here.
print("duals (HiGHS):", {name: round(row.pi, 4)
                         for name, row in model.constraints.items()})
print("reduced costs (HiGHS):", [round(x[f].dj, 4) for f in food])

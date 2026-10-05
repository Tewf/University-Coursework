"""Check bouquets.mod: the same 0-1 program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order), solves it,
re-checks the choice by recomputing its price and flower count, and since
there are only 2^4 = 16 ways to choose, lists them all to confirm that no
cheaper choice reaches 40 flowers.

Run: python check_bouquets.py   (conda env operations_research)
"""
from itertools import product

import pulp

c = [11, 23, 15, 20]       # price of bunches A, B, C, D
flowers = [17, 22, 19, 18]
wanted = 40
bunches = range(1, 5)

model = pulp.LpProblem("bouquets", pulp.LpMinimize)
x = {b: pulp.LpVariable(f"x_{b}", cat="Binary") for b in bunches}
model += pulp.lpSum(c[b - 1] * x[b] for b in bunches)
model += (pulp.lpSum(flowers[b - 1] * x[b] for b in bunches) >= wanted,
          "enoughFlowers")
model.solve(pulp.HiGHS(msg=False))

chosen = [round(x[b].varValue) for b in bunches]
print(f"status = {pulp.LpStatus[model.status]}")
print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
print("bought:", [name for name, k in zip("ABCD", chosen) if k])
print(f"flowers = {sum(f * k for f, k in zip(flowers, chosen))}, "
      f"price recomputed = {sum(p * k for p, k in zip(c, chosen))}")

feasible = []
for choice in product((0, 1), repeat=4):
    if sum(f * k for f, k in zip(flowers, choice)) >= wanted:
        price = sum(p * k for p, k in zip(c, choice))
        feasible.append((price, "".join(n for n, k in zip("ABCD", choice) if k)))
feasible.sort()
print(f"{len(feasible)} of 16 choices reach {wanted} flowers; cheapest three:",
      feasible[:3])

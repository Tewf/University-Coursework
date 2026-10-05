"""Warehouse location: the plan's cost recomputed, and the optimum found again without the solver.

Kept beside the model so the result its step page reports can be rerun:

    python independent_check.py
"""
from warehouse_location import WarehouseLocation
pb = WarehouseLocation()
last = None
while True:
    sol = pb.next_solution()
    if sol is None: break
    last = sol
solver = pb.get_model().get_solver()
print("search state:", solver.get_search_state(), "| proven optimal:", solver.is_objective_optimal())
# independent recomputation of the last solution's cost and feasibility
sup, total = last[:-1], last[-1]
used = sorted(set(sup))
recomputed = pb.fixed_cost * len(used) + sum(pb.supply_costs[s][sup[s]] for s in range(pb.stores))
caps_ok = all(sup.count(w) <= pb.capacities[w] for w in range(len(pb.warehouses)))
print("reported", total, "recomputed", recomputed, "capacities respected:", caps_ok)
# independent optimum: DP over stores, state = how many stores each warehouse already serves
m = len(pb.warehouses)
dp = {tuple([0]*m): 0}
for s in range(pb.stores):
    nxt = {}
    for state, c in dp.items():
        for w in range(m):
            if state[w] < pb.capacities[w]:
                st = list(state); st[w] += 1; st = tuple(st)
                v = c + pb.supply_costs[s][w]
                if v < nxt.get(st, 10**9): nxt[st] = v
    dp = nxt
best = min(c + pb.fixed_cost * sum(1 for k in st if k > 0) for st, c in dp.items())
print("DP optimum:", best)

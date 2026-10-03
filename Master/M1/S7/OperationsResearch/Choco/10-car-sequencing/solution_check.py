"""Car sequencing: each instance through the provided driver, every sequence re-checked.

Kept beside the model so the result its step page reports can be rerun:

    python solution_check.py
"""
# Runs executable.solve_instance on every instance with both channelings,
# then re-checks each sequence with a checker written from the statement.
import sys
from executable import solve_instance
from car_seq_instance import CarSeqInstance
from car_seq_solver import CarSeqSolver
from pathlib import Path

HERE = Path(__file__).resolve().parent  # instances/ sits beside this script

def my_check(d, sol):
    n = d.getNbCars()
    if sol is None or len(sol) != n: return False
    for k in range(d.getNbClasses()):
        if sol.count(k) != d.getDemand(k): return False
    for o in range(d.getNbOptions()):
        q = d.getBlockSize(o)
        uses = [1 if d.isOptionOInClassk(o, c) else 0 for c in sol]
        for start in range(n - q + 1):
            if not d.getMinOccurrence(o) <= sum(uses[start:start+q]) <= d.getMaxOccurrence(o):
                return False
    return True

names = ["ford10_3_4", "ford10_6_5", "ford17_7_5", "ford25_5_5", "ford25_10_5", "ford33_7_5", "ford100_19_5"]
for name in names:
    for element in (False, True):
        path = str(HERE / "instances" / f"lib-car_sequencing-{name}.car")
        solve_instance(path, element)          # the provided driver, 30 s limit
        # same run again, to read the solver state and apply the independent check
        d = CarSeqInstance(path); slv = CarSeqSolver(d, element_model=element)
        sol = slv.solve(time_limit_s=30)
        state = slv.getChocoSolver().get_search_state()
        print(f"    state={state} my_check={my_check(d, sol) if sol else '-'} sol={sol if sol and len(sol) <= 33 else ('...' if sol else None)}")
        sys.stdout.flush()

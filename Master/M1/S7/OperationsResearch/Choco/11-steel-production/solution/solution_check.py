"""Steel production: each instance solved, its loss recomputed from the data alone.

Kept beside the model so the result its step page reports can be rerun:

    python solution_check.py <time limit>
"""
# Solve each instance with and without the dedicated search, then re-check the
# returned assignment from the instance data alone.
import sys
from steel_instance import SteelInstance
from steel_prod_solver_m2 import SteelProdSlvM2
from pathlib import Path

HERE = Path(__file__).resolve().parent  # instances/ sits beside this script

def my_loss(d, sol):
    """Recompute the loss of an assignment; None if it breaks a rule."""
    if sol is None or len(sol) != d.getnOrders(): return None
    total = 0
    for s in set(sol):
        orders = [o for o in range(d.getnOrders()) if sol[o] == s]
        load = sum(d.getWeight(o) for o in orders)
        if load > d.getMaxCapa(): return None
        if len({d.getColor(o) for o in orders}) > 2: return None
        cap = min(c for c in d.capa if c >= load)
        total += cap - load
    return total

limit = sys.argv[1]
names = ["steel10_7_3", "steelA", "steelB", "steelC", "steel111_3_88", "steel111_6_88",
         "steel111_11_88", "steel111_13_88", "steel111_21_88"]
for name in names:
    for dedicated in (False, True):
        d = SteelInstance(str(HERE / "instances" / f"lib-steel_production-{name}.mill"))
        slv = SteelProdSlvM2(d, withDedicatedSearch=dedicated)
        slv.makeTimeLimit(limit)
        sol = slv.solve()
        state = slv.getChocoSolver().get_search_state()
        status = "optimal" if state == "TERMINATED" and sol else ("feasible" if sol else "no solution")
        print(f"{name:15s} {'ffd    ' if dedicated else 'default'} loss={slv.getBestSolValue():4d} "
              f"recomputed={my_loss(d, sol)} {status:11s} fails={slv.nbFail} time={slv.getCpu_in_s():.1f}s")
        sys.stdout.flush()

"""Solve binpack.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The packing is then re-checked by arithmetic, and the optimum against
a lower bound that needs no solver.

Run: python check_binpack.py
"""
import time

import pulp

# Data, as in the .mod
NbObj = 15
W = 20
N = range(1, NbObj + 1)
c = dict(enumerate([6, 6, 6, 7, 7, 7, 8, 8, 8, 9, 9, 9, 10, 10, 10], start=1))
B = range(1, NbObj + 1)   # candidate bins: one per object is always enough


def solve():
    """Solve the model of binpack.mod; return (status, objective, bin of each object, seconds)."""
    model = pulp.LpProblem("binpack", pulp.LpMinimize)
    # dvar boolean x[N][B]: 1 when object i goes into bin b
    x = {(i, b): pulp.LpVariable(f"x_{i}_{b}", cat="Binary") for i in N for b in B}
    # dvar boolean y[B]: 1 when bin b is used
    y = {b: pulp.LpVariable(f"y_{b}", cat="Binary") for b in B}
    # number of bins used
    model += pulp.lpSum(y[b] for b in B)
    # every object goes into exactly one bin
    for i in N:
        model += pulp.lpSum(x[i, b] for b in B) == 1
    # a bin holds at most W, and nothing at all if it is not used
    for b in B:
        model += pulp.lpSum(c[i] * x[i, b] for i in N) <= W * y[b]
    # symmetry breaking: the used bins are the first ones
    for b in B:
        if b < NbObj:
            model += y[b + 1] <= y[b]
    start = time.perf_counter()
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    seconds = time.perf_counter() - start
    bin_of = {i: next(b for b in B if x[i, b].value() > 0.5) for i in N}
    return pulp.LpStatus[model.status], pulp.value(model.objective), bin_of, seconds


def lower_bound():
    """Bins needed by a counting argument, without a solver.

    Total size / W bins is the plain bound. It is reached only if every bin is
    filled to exactly W; a bin holding a size-10 object is then completed by
    objects summing to 10, and with sizes 6 to 9 only another 10 does that, so
    the 10s must pair up. An odd number of 10s makes one bin short: one more.
    """
    total = sum(c.values())
    bound = -(-total // W)                     # ceiling of total / W
    smaller = [c[i] for i in N if c[i] < 10]
    tens = sum(1 for i in N if c[i] == 10)
    if total == bound * W and min(smaller) > 10 / 2 and tens % 2 == 1:
        bound += 1                             # no pair of smaller sizes reaches 10 either
    return bound


status, objective, bin_of, seconds = solve()
print(f"Model: status {status}, optimum {objective:g} bins, solved in {seconds:.2f} s")
loads = {}
for i in N:
    loads.setdefault(bin_of[i], []).append(c[i])
for b in sorted(loads):
    print(f"  bin {b}: sizes {loads[b]}, load {sum(loads[b])}")
assert all(sum(sizes) <= W for sizes in loads.values())
assert len(loads) == objective
print(f"  recomputed: {len(loads)} bins, none above {W}")
print(f"Counting bound (no solver): at least {lower_bound()} bins")

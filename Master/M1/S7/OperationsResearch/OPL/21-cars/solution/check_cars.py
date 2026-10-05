"""Solve cars.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The optimum is then confirmed without any solver: 15 cars give only
2^15 ways to fill side 1, few enough to try them all.

Run: python check_cars.py
"""
import pulp

# Data, as in the .mod
cars = range(1, 16)
lines = range(1, 3)
c = dict(enumerate([4, 4.5, 5, 4.1, 2.4, 5.2, 3.7, 3.5, 3.2, 4.5, 2.3, 3.3, 3.8, 4.6, 3], start=1))


def solve():
    """Solve the model of cars.mod; return (status, objective, side of each car)."""
    model = pulp.LpProblem("cars", pulp.LpMinimize)
    # dvar boolean x[cars][lines]: 1 when car i parks on side l
    x = {(i, l): pulp.LpVariable(f"x_{i}_{l}", cat="Binary") for i in cars for l in lines}
    # dvar float+ L: length of street used on the fuller side
    L = pulp.LpVariable("L", lowBound=0)
    # the longer of the two parked lines, kept as short as possible
    model += L
    # every car parks on exactly one side
    for i in cars:
        model += pulp.lpSum(x[i, l] for l in lines) == 1
    # each side's parked length stays within L
    for l in lines:
        model += pulp.lpSum(c[i] * x[i, l] for i in cars) <= L
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    side = {i: next(l for l in lines if x[i, l].value() > 0.5) for i in cars}
    return pulp.LpStatus[model.status], pulp.value(model.objective), side


def best_by_enumeration():
    """Try every subset of cars on side 1, in tenths of a metre to stay exact.

    Returns the shortest possible length of the fuller side, in metres.
    """
    tenths = [round(10 * c[i]) for i in cars]
    total = sum(tenths)
    best = total
    for mask in range(1 << len(tenths)):
        side_one = sum(t for k, t in enumerate(tenths) if mask >> k & 1)
        best = min(best, max(side_one, total - side_one))
    return best / 10


status, objective, side = solve()
print(f"Model: status {status}, optimum {objective:g} m")
for l in lines:
    parked = [i for i in cars if side[i] == l]
    length = sum(c[i] for i in parked)
    print(f"  side {l}: cars {parked}, {length:g} m")
recomputed = max(sum(c[i] for i in cars if side[i] == l) for l in lines)
assert abs(recomputed - objective) < 1e-6
print(f"  recomputed fuller side {recomputed:g} m; total length {sum(c.values()):g} m")
print(f"Enumeration of all {1 << len(cars)} splits: best fuller side {best_by_enumeration():g} m")

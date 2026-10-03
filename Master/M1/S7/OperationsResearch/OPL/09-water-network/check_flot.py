"""Solve flot.mod again on instanceA.dat, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, read from the same .dat file, and the same
variables and constraints, in the same order and under the same names (OPL
ranges start at 1, so the arrays are dicts keyed by the same point numbers).
The solution is then re-checked by plain arithmetic.

Run: python check_flot.py [file.dat]   (instanceA.dat by default)
"""
import ast
import sys
from pathlib import Path

import pulp


def read_dat(path):
    """Read a simple OPL .dat file (`name = value;` entries of numbers, arrays and
    sets) into a dict of Python values; sets `{...}` become lists."""
    text = "\n".join(line.split("//")[0] for line in Path(path).read_text().splitlines())
    entries = {}
    for statement in text.split(";"):
        if "=" in statement:
            name, value = statement.split("=", 1)
            entries[name.strip()] = ast.literal_eval(value.strip().replace("{", "[").replace("}", "]"))
    return entries


# Data, loaded as the .mod loads it
dat = read_dat(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("instanceA.dat"))
nbS, nbD, nbK = dat["nbS"], dat["nbD"], dat["nbK"]
sources = range(1, nbS + 1)
destinations = range(nbS + nbK + 1, nbS + nbK + nbD + 1)
stations = range(nbS + 1, nbS + nbK + 1)
points = range(1, nbS + nbK + nbD + 1)
O = dict(zip(sources, dat["O"]))                  # most a source can give
R = dict(zip(destinations, dat["R"]))             # demand of a destination
pRest = dict(zip(stations, dat["pRest"]))         # percent a station releases
capa = {(i, j): dat["capa"][i - 1][j - 1] for i in points for j in points}  # 0: no pipe
deltaPlus = dict(zip(points, dat["deltaPlus"]))   # successors of each point
deltaMoins = dict(zip(points, dat["deltaMoins"]))  # predecessors of each point


def check_data():
    """The pipes with capacity are exactly the arcs the successor and predecessor sets name."""
    pipes = {(i, j) for (i, j), capacity in capa.items() if capacity > 0}
    assert pipes == {(i, j) for i in points for j in deltaPlus[i]}, "capa and deltaPlus disagree"
    assert pipes == {(i, j) for j in points for i in deltaMoins[j]}, "capa and deltaMoins disagree"
    return len(pipes)


def solve():
    """Build and solve the model; return (status, objective, x, qIn, qOut)."""
    model = pulp.LpProblem("flot", pulp.LpMinimize)
    # dvar float+ x[points][points]: litres through the pipe from i to j
    x = {(i, j): pulp.LpVariable(f"x_{i}_{j}", lowBound=0) for i in points for j in points}
    # dvar float+ qIn[sources]: litres drawn from each source
    qIn = {s: pulp.LpVariable(f"qIn_{s}", lowBound=0) for s in sources}
    # dvar float+ qOut[destinations]: litres delivered to each destination
    qOut = {d: pulp.LpVariable(f"qOut_{d}", lowBound=0) for d in destinations}
    # total drawn from the sources
    model += pulp.lpSum(qIn[s] for s in sources)
    # partial conservation at each station
    for k in stations:
        model += (pulp.lpSum(x[k, j] for j in deltaPlus[k])
                  == 0.01 * pRest[k] * pulp.lpSum(x[i, k] for i in deltaMoins[k]))
    # what leaves a source is what is drawn from it
    for s in sources:
        model += qIn[s] == pulp.lpSum(x[s, j] for j in deltaPlus[s])
    # source maximum
    for s in sources:
        model += qIn[s] <= O[s]
    # what reaches a destination is what is delivered
    for d in destinations:
        model += qOut[d] == pulp.lpSum(x[i, d] for i in deltaMoins[d])
    # destination demand
    for d in destinations:
        model += qOut[d] >= R[d]
    # pipe capacity
    for i in points:
        for j in points:
            model += x[i, j] <= capa[i, j]
    model.solve(pulp.HiGHS(msg=False))
    return (pulp.LpStatus[model.status], pulp.value(model.objective),
            {key: var.value() for key, var in x.items()},
            {s: qIn[s].value() for s in sources}, {d: qOut[d].value() for d in destinations})


def verify(objective, x, qIn, qOut):
    """Recompute the withdrawal and every constraint from the solution values alone."""
    tolerance = 1e-6
    withdrawal = sum(sum(x[s, j] for j in points) for s in sources)  # straight from the flows
    assert abs(withdrawal - objective) < tolerance, "objective does not match the flows"
    assert min(x.values()) >= -tolerance
    for k in stations:
        received = sum(x[i, k] for i in points)
        released = sum(x[k, j] for j in points)
        assert abs(released - pRest[k] / 100 * received) < tolerance
    for s in sources:
        assert abs(qIn[s] - sum(x[s, j] for j in points)) < tolerance
        assert qIn[s] <= O[s] + tolerance
    for d in destinations:
        assert abs(qOut[d] - sum(x[i, d] for i in points)) < tolerance
        assert qOut[d] >= R[d] - tolerance
    for key, flow in x.items():
        assert flow <= capa[key] + tolerance
    return withdrawal


print(f"data: {check_data()} pipes, each listed in capa, deltaPlus and deltaMoins alike")
status, objective, x, qIn, qOut = solve()
print(f"status {status}, optimum {objective:.4f} litres drawn (demand {sum(R.values())})")
print("  drawn:     " + ", ".join(f"source {s} {qIn[s]:.4f}" for s in sources))
print("  delivered: " + ", ".join(f"point {d} {qOut[d]:.4f}" for d in destinations))
for (i, j), flow in x.items():
    if flow > 1e-9:
        print(f"  x[{i}][{j}] = {flow:.4f}  (capacity {capa[i, j]})")
print(f"  recomputed withdrawal {verify(objective, x, qIn, qOut):.4f}, all constraints hold")

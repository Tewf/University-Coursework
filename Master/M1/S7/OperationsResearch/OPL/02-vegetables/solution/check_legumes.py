"""Solve legumes.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the array is a dict keyed
from 1). The solution is then re-checked by plain arithmetic, and compared with
the optimum of the course's own worked correction of this exercise.

Run: python check_legumes.py
"""
import pulp

# Data, as in the .mod
c = {1: 4, 2: 2, 3: 3}  # labour hours per kg of artichokes, beets, carrots

# Optimum printed in the course's French correction of this exercise
expectedObjective = 436


def solve():
    """Build and solve the model; return (status, objective, xA, xB, xC)."""
    model = pulp.LpProblem("legumes", pulp.LpMinimize)
    # dvar float+ xA, xB, xC: kg of artichokes, beets and carrots grown
    xA = pulp.LpVariable("xA", lowBound=0)
    xB = pulp.LpVariable("xB", lowBound=0)
    xC = pulp.LpVariable("xC", lowBound=0)
    # total labour time in hours
    model += c[1] * xA + c[2] * xB + c[3] * xC
    # demand: at least 120 kg in all
    model += xA + xB + xC >= 120, "demand"
    # seaweed: within the 260 l stock
    model += 1 * xA + 3 * xB + 5 * xC <= 260, "seaweed"
    # manure: within the 340 l stock
    model += 3 * xA + 5 * xB + 2 * xC <= 340, "manure"
    model.solve(pulp.HiGHS(msg=False))
    return pulp.LpStatus[model.status], pulp.value(model.objective), xA.value(), xB.value(), xC.value()


def verify(objective, xA, xB, xC):
    """Recompute the objective and every constraint from the solution values alone."""
    tolerance = 1e-6
    hours = c[1] * xA + c[2] * xB + c[3] * xC
    assert abs(hours - objective) < tolerance, "objective does not match the values"
    assert min(xA, xB, xC) >= -tolerance
    assert xA + xB + xC >= 120 - tolerance
    assert 1 * xA + 3 * xB + 5 * xC <= 260 + tolerance
    assert 3 * xA + 5 * xB + 2 * xC <= 340 + tolerance
    return hours


status, objective, xA, xB, xC = solve()
print(f"status {status}, optimum {objective:g} hours")
print(f"  xA = {xA:g} kg, xB = {xB:g} kg, xC = {xC:g} kg")
print(f"  recomputed objective {verify(objective, xA, xB, xC):g}, all constraints hold")
print(f"  course correction: {expectedObjective}, match = {abs(objective - expectedObjective) < 1e-6}")

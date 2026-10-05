"""Solve example.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the array is a dict keyed
from 1). The solution is then re-checked by plain arithmetic.

Run: python check_example.py
"""
import pulp

# Data, as in the .mod
c = {1: 4, 2: -2, 3: 1}  # objective coefficients of x, y and w


def solve():
    """Build and solve the model; return (status, objective, x, y, w)."""
    model = pulp.LpProblem("example", pulp.LpMaximize)
    # dvar float+ x: non-negative
    x = pulp.LpVariable("x", lowBound=0)
    # dvar float y: free
    y = pulp.LpVariable("y")
    # dvar float w: free (its sign comes from the last constraint, not the domain)
    w = pulp.LpVariable("w")
    # maximize c[1]*x + c[2]*y + c[3]*w
    model += c[1] * x + c[2] * y + c[3] * w
    model += 2 * x + y >= 14
    model += y - w <= 10
    model += x - 2 * y + 2 * w == 3
    model += w <= 0
    model.solve(pulp.HiGHS(msg=False))
    return pulp.LpStatus[model.status], pulp.value(model.objective), x.value(), y.value(), w.value()


def verify(objective, x, y, w):
    """Recompute the objective and every constraint from the solution values alone."""
    tolerance = 1e-6
    value = c[1] * x + c[2] * y + c[3] * w
    assert abs(value - objective) < tolerance, "objective does not match the values"
    assert x >= -tolerance
    assert 2 * x + y >= 14 - tolerance
    assert y - w <= 10 + tolerance
    assert abs(x - 2 * y + 2 * w - 3) < tolerance
    assert w <= tolerance
    return value


status, objective, x, y, w = solve()
print(f"status {status}, optimum {objective:g}")
print(f"  x = {x:g}, y = {y:g}, w = {w:g}")
print(f"  recomputed objective {verify(objective, x, y, w):g}, all constraints hold")

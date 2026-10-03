"""Check garden.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so neither the OPL model nor its
sensitivity table can be produced here. This script mirrors the model line
by line (same names, same order), solves it, prints the duals and the
ranging HiGHS computes (the same quantities as the table Caseine shows), and
then re-solves with each parameter moved just inside and just outside its
range, to see that the optimal vertex really changes at the bounds.

Run: python check_garden.py   (conda env operations_research)
"""
import sys
from pathlib import Path

import pulp

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # OPL/: the shared helpers
from opl_sensitivity import TOLERANCE, binding, sensitivity  # noqa: E402

COSTS = [4, 5]
RIGHT_HAND_SIDES = {"fertilizerA": 8, "fertilizerB": 7, "antiParasite": 3}


def solve(c, rhs):
    """Build and solve garden.mod for costs c and right-hand sides rhs.

    Returns the solved PuLP problem and the variables x[1], x[2].
    """
    model = pulp.LpProblem("garden", pulp.LpMaximize)
    x = {i: pulp.LpVariable(f"x_{i}", lowBound=0) for i in (1, 2)}
    model += c[0] * x[1] + c[1] * x[2]
    model += (2 * x[1] + x[2] <= rhs["fertilizerA"], "fertilizerA")
    model += (x[1] + 2 * x[2] <= rhs["fertilizerB"], "fertilizerB")
    model += (x[2] <= rhs["antiParasite"], "antiParasite")
    model.solve(pulp.HiGHS(msg=False))
    return model, x


def same_vertex_inside_not_outside(name, low, high):
    """Re-solve just inside and just outside a finite range; print what changes."""
    base_model, _ = solve(COSTS, RIGHT_HAND_SIDES)
    base = binding(base_model)
    for bound in (low, high):
        if abs(bound) == float("inf"):
            continue
        for step, where in ((-0.01, "inside" if bound == high else "outside"),
                            (0.01, "outside" if bound == high else "inside")):
            c, rhs = list(COSTS), dict(RIGHT_HAND_SIDES)
            if name.startswith("c["):
                c[int(name[2]) - 1] = bound + step
            else:
                rhs[name] = bound + step
            model, x = solve(c, rhs)
            values = (round(x[1].varValue, 4), round(x[2].varValue, 4))
            print(f"{name} = {bound + step:.4f} ({where}): x = {values}, "
                  f"same binding set: {binding(model) == base}")


model, x = solve(COSTS, RIGHT_HAND_SIDES)
print(f"status = {pulp.LpStatus[model.status]}")
print(f"objective (HiGHS) = {pulp.value(model.objective):.4f}")
print(f"x = ({x[1].varValue:.4f}, {x[2].varValue:.4f})")
x1, x2 = x[1].varValue, x[2].varValue
assert 2 * x1 + x2 <= 8 + TOLERANCE and x1 + 2 * x2 <= 7 + TOLERANCE
assert x2 <= 3 + TOLERANCE and min(x1, x2) >= -TOLERANCE
print(f"harvest recomputed = {4 * x1 + 5 * x2:.4f} kg")
print("binding:", binding(model))
ranges = sensitivity(model, x)
duals = {name: -row.pi for name, row in model.constraints.items()}
dual_bound = sum(RIGHT_HAND_SIDES[name] * y for name, y in duals.items())
print(f"dual objective 8*yA + 7*yB + 3*yAP = {dual_bound:.4f}")
for name in ("c[1]", "c[2]", "fertilizerA", "fertilizerB"):
    same_vertex_inside_not_outside(name, *ranges[name])

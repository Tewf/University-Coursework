"""Check garden.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so neither the OPL model nor its
sensitivity table can be produced here. This script mirrors the model line
by line (same names, same order), solves it, prints the duals and the
ranging HiGHS computes (the same quantities as the table Caseine shows), and
then re-solves with each parameter moved just inside and just outside its
range, to see that the optimal vertex really changes at the bounds.

Run: python check_garden.py   (conda env operations_research)
"""
import pulp

TOLERANCE = 1e-6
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


def binding(model):
    """Return the names of the constraints with zero slack at the optimum."""
    return sorted(name for name, row in model.constraints.items()
                  if abs(row.slack) < TOLERANCE)


def sensitivity(model, x):
    """Print duals and ranges in CPLEX's convention for a maximisation.

    HiGHS minimises -objective, so its duals, reduced costs and cost ranges
    come back negated; they are turned back here. For a constraint with
    slack, the range is from its activity to infinity (or the reverse for
    a >= row), which is what CPLEX reports; HiGHS's row range is only read
    for binding rows. Returns {name: (low, high)} for costs and rows.
    """
    _, ranging = model.solverModel.getRanging()
    ranges = {}
    print("variable  value   reduced cost  cost low   cost high")
    for i, var in x.items():
        low = -ranging.col_cost_up.value_[var.index] + 0.0  # + 0.0: no "-0"
        high = -ranging.col_cost_dn.value_[var.index] + 0.0
        ranges[f"c[{i}]"] = (low, high)
        print(f"x[{i}]   {var.varValue:7.4f}   {-var.dj + 0.0:9.4f}   "
              f"{low:9.4f}  {high:9.4f}")
    print("constraint    slack    dual     rhs low   rhs high")
    for name, row in model.constraints.items():
        activity = row.value() - row.constant  # left-hand side at the optimum
        if abs(row.slack) < TOLERANCE:
            low = ranging.row_bound_dn.value_[row.index]
            high = ranging.row_bound_up.value_[row.index]
        elif row.sense < 0:  # a <= row with slack
            low, high = activity, float("inf")
        else:                # a >= row with slack
            low, high = float("-inf"), activity
        ranges[name] = (low, high)
        print(f"{name:12s} {row.slack + 0.0:7.4f}  {-row.pi + 0.0:7.4f}  "
              f"{low:9.4f}  {high:9.4f}")
    return ranges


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

"""Sensitivity analysis read from HiGHS, in CPLEX's convention.

Shared by the OPL check scripts that answer a sensitivity question (11, 13):
OPL's grader reports duals and ranges as CPLEX does, while PuLP hands a
maximisation to HiGHS as a minimisation of the negated objective, so the
signs and the ranges of slack rows have to be converted back. Done once here.
"""

TOLERANCE = 1e-6  # below this, a slack counts as zero: the constraint binds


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

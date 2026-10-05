"""Check dual.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors the dual line by line (same names, same order), solves
it, re-checks the point by recomputing every row, then solves the primal
given in the statement: both optima must be equal (strong duality), and the
primal's row duals (.pi) must be the dual's optimal point.

Run: python check_dual.py   (conda env operations_research)
"""
import pulp

TOLERANCE = 1e-6
c = [30, 10]  # the primal's right-hand sides

dual = pulp.LpProblem("dual", pulp.LpMaximize)
y = {i: pulp.LpVariable(f"y_{i}") for i in (1, 2)}  # free; signs below
dual += c[0] * y[1] + c[1] * y[2]
dual += (2 * y[1] + 2 * y[2] <= 5, "dualX1")
dual += (2 * y[1] + y[2] <= 6, "dualX2")
dual += (y[1] - 2 * y[2] <= 10, "dualX3")
dual += (y[1] >= 0, "signY1")
dual += (y[2] <= 0, "signY2")
dual.solve(pulp.HiGHS(msg=False))

y1, y2 = y[1].varValue, y[2].varValue
print(f"dual: {pulp.LpStatus[dual.status]}, "
      f"objective (HiGHS) = {pulp.value(dual.objective):.4f}")
print(f"y = ({y1:.4f}, {y2:.4f})")
assert 2 * y1 + 2 * y2 <= 5 + TOLERANCE and 2 * y1 + y2 <= 6 + TOLERANCE
assert y1 - 2 * y2 <= 10 + TOLERANCE and y1 >= -TOLERANCE and y2 <= TOLERANCE
print(f"dual objective recomputed = {30 * y1 + 10 * y2:.4f}")

# The primal of the statement.
primal = pulp.LpProblem("primal", pulp.LpMinimize)
x = {j: pulp.LpVariable(f"x_{j}", lowBound=0) for j in (1, 2, 3)}
primal += 5 * x[1] + 6 * x[2] + 10 * x[3]
primal += (2 * x[1] + 2 * x[2] + x[3] >= 30, "row1")
primal += (2 * x[1] + x[2] - 2 * x[3] <= 10, "row2")
primal.solve(pulp.HiGHS(msg=False))
print(f"primal: {pulp.LpStatus[primal.status]}, "
      f"objective (HiGHS) = {pulp.value(primal.objective):.4f}")
print("x =", [round(x[j].varValue, 4) for j in (1, 2, 3)])
# A minimisation: HiGHS's row duals already have the textbook sign here.
print("primal row duals (HiGHS):", {name: round(row.pi, 4)
                                    for name, row in primal.constraints.items()})

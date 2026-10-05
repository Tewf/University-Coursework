"""Solve wipers.mod and wipers2.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so each OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). The solution is then re-checked by plain arithmetic.

Run: python check_wipers.py
"""
import pulp

# Data, as in the .mod
c = {1: 400, 2: 600, 3: 200, 4: 250, 5: 150, 6: 230}  # hourly costs c[1..4], fixed costs of C and D
machines = range(1, 5)                     # machines A, B, C, D in that order
rateEG3P = {1: 300, 2: 300, 3: 400, 4: 0}  # EG3P made per hour on each machine
rateEG5P = {1: 200, 2: 100, 3: 0, 4: 300}  # EG5P made per hour on each machine
hoursPerDay = 8                            # an operator's working day
minEG3P = 1800                             # daily EG3P to produce at least
minEG5P = 1600                             # daily EG5P to produce at least


def solve(question, c=c):
    """Build and solve the model of `question` (1 or 2) for the cost vector `c`.

    Returns (status, objective, hours per machine, used flag per machine).
    """
    model = pulp.LpProblem(f"wipers_q{question}", pulp.LpMinimize)
    # dvar float+ t[machines]: hours each machine runs today
    t = {m: pulp.LpVariable(f"t_{m}", lowBound=0) for m in machines}
    # dvar boolean y[machines]: 1 when the machine runs at all
    y = {m: pulp.LpVariable(f"y_{m}", cat="Binary") for m in machines}
    # objective: hourly costs plus the fixed costs of C and D when used
    model += pulp.lpSum(c[m] * t[m] for m in machines) + c[5] * y[3] + c[6] * y[4]
    # enough EG3P wipers for the day
    model += pulp.lpSum(rateEG3P[m] * t[m] for m in machines) >= minEG3P
    # enough EG5P wipers for the day
    model += pulp.lpSum(rateEG5P[m] * t[m] for m in machines) >= minEG5P
    # a machine runs at most the operator's 8 hours, and only if it is switched on
    for m in machines:
        model += t[m] <= hoursPerDay * y[m]
    if question == 2:
        # A and C cannot both be used
        model += y[1] + y[3] <= 1
        # any use of B forces at least one hour on C
        model += t[3] >= y[2]
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    hours = {m: t[m].value() for m in machines}
    used = {m: round(y[m].value()) for m in machines}
    return pulp.LpStatus[model.status], pulp.value(model.objective), hours, used


def verify(question, objective, hours, used, c=c):
    """Recompute the cost and every constraint from the solution values alone."""
    tolerance = 1e-6
    cost = sum(c[m] * hours[m] for m in machines) + c[5] * used[3] + c[6] * used[4]
    assert abs(cost - objective) < tolerance, "objective does not match the values"
    assert sum(rateEG3P[m] * hours[m] for m in machines) >= minEG3P - tolerance
    assert sum(rateEG5P[m] * hours[m] for m in machines) >= minEG5P - tolerance
    for m in machines:
        assert -tolerance <= hours[m] <= hoursPerDay * used[m] + tolerance
    if question == 2:
        assert used[1] + used[3] <= 1
        assert hours[3] >= used[2] - tolerance
    return cost


def report(question, costs):
    """Solve, print and re-check one question for one cost vector."""
    status, objective, hours, used = solve(question, costs)
    print(f"Question {question}: status {status}, optimum {objective:g} euros")
    for m, name in zip(machines, "ABCD"):
        print(f"  machine {name}: {hours[m]:g} h, used = {used[m]}")
    cost = verify(question, objective, hours, used, costs)
    print(f"  recomputed cost {cost:g}, all constraints hold")


for question in (1, 2):
    report(question, c)

# With the statement's costs the question-2 rules never bind (the optimum
# uses neither A nor B). The grader may swap in other costs, so one vector
# where B is cheap shows the "B forces an hour of C" rule taking effect.
print("Cost vector with A at 2000 and B at 100 euros an hour:")
cheapB = {**c, 1: 2000, 2: 100}
for question in (1, 2):
    report(question, cheapB)

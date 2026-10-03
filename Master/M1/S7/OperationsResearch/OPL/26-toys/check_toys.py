"""Solve toysQ1.mod and toysQ2.mod again, on InstanceA.dat, in PuLP with HiGHS.

CPLEX (oplrun) is not available on this machine, so each OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the arrays are dicts keyed
from 1). Each plan is re-checked by arithmetic, and question 2's optimum by a
second route without its binary variables: the question-1 model restricted to
each of the 2^nbToys sets of toy types, minus that set's machines.

Run: python check_toys.py [instance.dat]
"""
import ast
import re
import sys
from itertools import combinations
from pathlib import Path

import pulp


def read_dat(path):
    """Read a simple OPL .dat file of `name = value;` lines into a dict.

    Handles numbers and (nested) arrays written with commas or with spaces only;
    `//` comments are dropped. Not a full OPL data reader: no sets or tuples.
    """
    text = re.sub(r"//[^\n]*", "", Path(path).read_text())
    data = {}
    for statement in text.split(";"):
        if "=" not in statement:
            continue
        name, value = (part.strip() for part in statement.split("=", 1))
        value = re.sub(r"(?<=[\d\]])\s+(?=[-\d\[])", ",", value)  # spaces between items become commas
        data[name] = ast.literal_eval(value)
    return data


instance = sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("InstanceA.dat")
data = read_dat(instance)
# Data, as in the .mod
nbToys = data["nbToys"]
nbWorkshops = data["nbWorkshops"]
demand = data["demand"]
toys = range(1, nbToys + 1)
workshops = range(1, nbWorkshops + 1)
prices = {t: data["prices"][t - 1] for t in toys}
capa = {w: data["capa"][w - 1] for w in workshops}
times = {w: {t: data["times"][w - 1][t - 1] for t in toys} for w in workshops}
setupCost = {t: data["setupCost"][t - 1] for t in toys}


def solve(question, allowed=toys):
    """Solve the model of toysQ<question>.mod; return (status, objective, x, y).

    `allowed` limits which toy types may be produced (all of them in the .mod);
    the enumeration check uses it to fix a set of types in question 1's model.
    """
    model = pulp.LpProblem(f"toys_q{question}", pulp.LpMaximize)
    # dvar int+ x[toys]: number of toys of each type to produce
    x = {t: pulp.LpVariable(f"x_{t}", lowBound=0, upBound=None if t in allowed else 0,
                            cat="Integer") for t in toys}
    # dvar boolean y[toys] (question 2): 1 when the type's test machine is bought
    y = {t: pulp.LpVariable(f"y_{t}", cat="Binary") for t in toys}
    if question == 1:
        # sales revenue
        model += pulp.lpSum(prices[t] * x[t] for t in toys)
    else:
        # sales revenue minus the test machines bought
        model += (pulp.lpSum(prices[t] * x[t] for t in toys)
                  - pulp.lpSum(setupCost[t] * y[t] for t in toys))
    # every workshop stays within its capacity in minutes
    for w in workshops:
        model += pulp.lpSum(times[w][t] * x[t] for t in toys) <= capa[w]
    # the shared component is available for at most `demand` toys in total
    model += pulp.lpSum(x[t] for t in toys) <= demand
    if question == 2:
        # a toy type can only be made once its test machine is bought
        for t in toys:
            model += x[t] <= demand * y[t]
    model.solve(pulp.HiGHS(msg=False, timeLimit=120))
    made = {t: round(x[t].value()) for t in toys}
    bought = {t: round(y[t].value()) for t in toys} if question == 2 else None
    return pulp.LpStatus[model.status], pulp.value(model.objective), made, bought


def verify(question, objective, made, bought):
    """Recompute the profit and every constraint from the (integer) plan alone."""
    profit = sum(prices[t] * made[t] for t in toys)
    if question == 2:
        profit -= sum(setupCost[t] * bought[t] for t in toys)
        assert all(made[t] <= demand * bought[t] for t in toys)
    assert abs(profit - objective) < 1e-6
    for w in workshops:
        assert sum(times[w][t] * made[t] for t in toys) <= capa[w] + 1e-6
    assert sum(made.values()) <= demand
    return profit


def question_two_by_enumeration():
    """Best of question 1's profit over each set of types, minus that set's machines."""
    best_profit, best_set = None, None
    for size in range(nbToys + 1):
        for chosen in combinations(toys, size):
            status, revenue, made, _ = solve(1, allowed=chosen)
            profit = revenue - sum(setupCost[t] for t in chosen)
            if best_profit is None or profit > best_profit:
                best_profit, best_set = profit, chosen
    return best_profit, best_set


for question in (1, 2):
    status, objective, made, bought = solve(question)
    print(f"Question {question}: status {status}, optimum {objective:g} euros")
    print(f"  toys made per type: {made}" + (f", machines bought: {bought}" if bought else ""))
    used = {w: round(sum(times[w][t] * made[t] for t in toys), 6) for w in workshops}
    print(f"  workshop minutes used: {used} of {capa}; toys in total {sum(made.values())}")
    print(f"  recomputed profit {verify(question, objective, made, bought):g}, all constraints hold")
best_profit, best_set = question_two_by_enumeration()
print(f"Question 2 by enumeration of {2 ** nbToys} type sets: best {best_profit:g} "
      f"with types {list(best_set)}")

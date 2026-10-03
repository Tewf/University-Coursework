"""Check billmaterial.mod: the same linear program in PuLP, solved with HiGHS.

CPLEX is not available on this machine, so the OPL model cannot be run here.
This script mirrors it line by line (same names, same order), solves it on
data1.dat, then on the Question 2 variant (P takes 20 minutes on machine C),
and re-checks each solution by recomputing the profit and every constraint.

Run: python check_billmaterial.py   (conda env operations_research)
"""
import json
from pathlib import Path

import pulp

HERE = Path(__file__).parent
TOLERANCE = 1e-6


def read_dat(path):
    """Read an OPL .dat file made only of `name = value;` lines.

    Takes the file path; returns a dict name -> Python value. The values must
    be numbers or bracketed arrays, which are valid JSON once the OPL text is
    read as is (true for data1.dat; not a general .dat parser).
    """
    data = {}
    for statement in Path(path).read_text().split(";"):
        if "=" in statement:
            name, value = statement.split("=", 1)
            data[name.strip()] = json.loads(value)
    return data


def solve(s, c):
    """Build and solve the bill-of-materials program, as in billmaterial.mod.

    Takes s[product][machine] (minutes) and c[product] (price, negative when
    bought), both 0-based lists; returns the solved PuLP problem and x.
    """
    products = range(1, 6)  # P, Q, MP1, MP2, MP3
    machines = range(1, 5)  # A, B, C, D
    finished = range(1, 3)  # P, Q
    bought = range(3, 6)    # MP1, MP2, MP3
    need = {(1, 3): 1, (1, 4): 1, (1, 5): 1,
            (2, 3): 0, (2, 4): 1, (2, 5): 1}
    minutes_per_week = 40 * 60

    model = pulp.LpProblem("billmaterial", pulp.LpMaximize)
    x = {i: pulp.LpVariable(f"x_{i}", lowBound=0) for i in products}
    model += pulp.lpSum(c[i - 1] * x[i] for i in products)
    for j in machines:
        model += (pulp.lpSum(s[i - 1][j - 1] * x[i] for i in products)
                  <= minutes_per_week, f"machineTime_{j}")
    for k in bought:
        model += (x[k] >= pulp.lpSum(need[f, k] * x[f] for f in finished),
                  f"enoughParts_{k}")
    model.solve(pulp.HiGHS(msg=False))
    return model, x


def check(s, c, x_values):
    """Recompute the profit and every constraint from the values alone.

    Returns the profit; raises AssertionError if a constraint is violated.
    """
    profit = sum(c[i] * x_values[i] for i in range(5))
    for j in range(4):
        used = sum(s[i][j] * x_values[i] for i in range(5))
        assert used <= 2400 + TOLERANCE, f"machine {j + 1} over: {used}"
    p, q, mp1, mp2, mp3 = x_values
    assert mp1 >= p - TOLERANCE and mp2 >= p + q - TOLERANCE
    assert mp3 >= p + q - TOLERANCE and min(x_values) >= -TOLERANCE
    return profit


def report(title, s, c):
    """Solve one instance, print its optimum and plan, and check it."""
    model, x = solve(s, c)
    x_values = [x[i].varValue for i in range(1, 6)]
    print(f"== {title}: {pulp.LpStatus[model.status]}")
    print(f"objective (HiGHS)      = {pulp.value(model.objective):.4f}")
    print("x (P, Q, MP1, MP2, MP3) =", [round(v, 4) for v in x_values])
    for j, name in zip(range(1, 5), "ABCD"):
        used = sum(s[i][j - 1] * x_values[i] for i in range(5))
        print(f"machine {name}: {used:.2f} / 2400 min")
    print(f"profit recomputed      = {check(s, c, x_values):.4f}")


data = read_dat(HERE / "data1.dat")
report("data1.dat", data["s"], data["c"])
variant = [row[:] for row in data["s"]]
variant[0][2] = 20  # Question 2: P now needs 20 minutes on machine C
report("Question 2, P on C = 20 min", variant, data["c"])

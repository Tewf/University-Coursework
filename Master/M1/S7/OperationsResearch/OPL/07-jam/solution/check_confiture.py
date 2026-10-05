"""Solve confiture.mod again, in PuLP with the HiGHS solver.

CPLEX (oplrun) is not available on this machine, so the OPL model is checked
through this twin: the same data, variables and constraints, in the same order
and under the same names (OPL ranges start at 1, so the array is a dict keyed
from 1). The solution is then re-checked by plain arithmetic. configExe also
asks Caseine for CPLEX's sensitivity report; here the worth of one more kg of
each stock is measured instead by solving again with that stock raised by 1.

Run: python check_confiture.py
"""
import pulp

# Data, as in the .mod
c = {1: 3, 2: 5}  # profit in euros of a rhubarb pot, of a strawberry pot
stocks = {"rhubarb": 4, "strawberries": 12, "sugar": 18}  # kg available


def solve(stock):
    """Build and solve the model for the given stocks; return (status, objective, xR, xS)."""
    model = pulp.LpProblem("confiture", pulp.LpMaximize)
    # dvar float+ xR, xS: pots of rhubarb and of strawberry jam
    xR = pulp.LpVariable("xR", lowBound=0)
    xS = pulp.LpVariable("xS", lowBound=0)
    # profit
    model += c[1] * xR + c[2] * xS
    # rhubarb: 1 kg per rhubarb pot
    model += 1 * xR <= stock["rhubarb"], "rhubarb"
    # strawberries: 2 kg per strawberry pot
    model += 2 * xS <= stock["strawberries"], "strawberries"
    # sugar: 3 kg per rhubarb pot, 2 kg per strawberry pot
    model += 3 * xR + 2 * xS <= stock["sugar"], "sugar"
    model.solve(pulp.HiGHS(msg=False))
    return pulp.LpStatus[model.status], pulp.value(model.objective), xR.value(), xS.value()


def verify(objective, xR, xS):
    """Recompute the profit and every constraint from the solution values alone."""
    tolerance = 1e-6
    profit = c[1] * xR + c[2] * xS
    assert abs(profit - objective) < tolerance, "objective does not match the values"
    assert min(xR, xS) >= -tolerance
    assert 1 * xR <= stocks["rhubarb"] + tolerance
    assert 2 * xS <= stocks["strawberries"] + tolerance
    assert 3 * xR + 2 * xS <= stocks["sugar"] + tolerance
    return profit


status, objective, xR, xS = solve(stocks)
print(f"status {status}, optimum {objective:g} euros")
print(f"  xR = {xR:g} pots, xS = {xS:g} pots")
print(f"  recomputed profit {verify(objective, xR, xS):g}, all constraints hold")
for resource in stocks:
    _, raised, _, _ = solve({**stocks, resource: stocks[resource] + 1})
    print(f"  one more kg of {resource}: profit {raised:g} (+{raised - objective:g})")

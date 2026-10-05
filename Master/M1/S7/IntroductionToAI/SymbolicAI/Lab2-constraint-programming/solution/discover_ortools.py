#!/usr/bin/env python3
"""Question 1: the first CP-SAT example of the OR-Tools guide, run end to end.

Three variables in 0..2 with x != y: the solver first returns one solution,
then enumerates all of them with a callback. This is the shape every other
model in this lab follows: variables, then constraints, then a solve.

Reference: https://developers.google.com/optimization/cp/cp_solver
"""

from ortools.sat.python import cp_model


class SolutionPrinter(cp_model.CpSolverSolutionCallback):
    """Prints every solution the solver reports and counts them."""

    def __init__(self, variables):
        super().__init__()
        self.variables = variables
        self.solution_count = 0

    def on_solution_callback(self):
        self.solution_count += 1
        print("  " + "  ".join(f"{v.name}={self.value(v)}" for v in self.variables))


def build_model():
    """Return (model, [x, y, z]) for the guide's toy problem."""
    model = cp_model.CpModel()
    # Variables: three integers, each between 0 and 2.
    x = model.new_int_var(0, 2, "x")
    y = model.new_int_var(0, 2, "y")
    z = model.new_int_var(0, 2, "z")
    # Constraint: x and y must take different values.
    model.add(x != y)
    return model, [x, y, z]


if __name__ == "__main__":
    model, variables = build_model()

    # One solution.
    solver = cp_model.CpSolver()
    status = solver.solve(model)
    print("Status:", solver.status_name(status))
    print("One solution:", {v.name: solver.value(v) for v in variables})

    # All solutions: the search must not stop at the first one.
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    printer = SolutionPrinter(variables)
    print("All solutions:")
    status = solver.solve(model, printer)
    print("Status:", solver.status_name(status), "-", printer.solution_count, "solutions")

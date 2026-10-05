#!/usr/bin/env python3
"""Question 9: the child-parent relation as a CP model over two variables.

x is a child and y one of its parents; the relation is a table constraint
(add_allowed_assignments) listing every (child, parent) pair of the
dataset. Enumerating all solutions lists the whole relation; fixing x to
one character leaves only that character's parents.
"""

from ortools.sat.python import cp_model

from got_family import load_family


class PairCollector(cp_model.CpSolverSolutionCallback):
    """Stores the value of each listed variable at every solution."""

    def __init__(self, variables):
        super().__init__()
        self.variables = variables
        self.solutions = []

    def on_solution_callback(self):
        self.solutions.append(tuple(self.value(v) for v in self.variables))


def child_parent_pairs(family, child=None):
    """Return every (child_id, parent_id) the model allows, optionally for one child."""
    model = cp_model.CpModel()
    # Variables: a child x and one of its parents y.
    x = model.new_int_var(0, len(family) - 1, "x")
    y = model.new_int_var(0, len(family) - 1, "y")
    # y is a parent of x: (x, y) is one of the dataset's pairs.
    model.add_allowed_assignments([x, y], family.parent_pairs)
    # Optional query: x is the given character.
    if child is not None:
        model.add(x == family.ids[child])
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    collector = PairCollector([x, y])
    solver.solve(model, collector)
    return sorted(collector.solutions)


if __name__ == "__main__":
    family = load_family()
    pairs = child_parent_pairs(family)
    print(f"All (child, parent) pairs: {len(pairs)}")
    for child, parent in pairs:
        print(f"  {family.names[child]} -> {family.names[parent]}")
    print("\nArya Stark's parents:")
    for _, parent in child_parent_pairs(family, "Arya Stark"):
        print(f"  {family.names[parent]}")

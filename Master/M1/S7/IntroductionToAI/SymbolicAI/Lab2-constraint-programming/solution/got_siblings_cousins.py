#!/usr/bin/env python3
"""Question 11: pairs of characters who are both siblings and cousins.

Definitions used (the same as in the Datalog lab):
- a and b are siblings when they are different and share at least one parent
  (half-siblings count);
- a and b are cousins when a parent of a and a parent of b are themselves
  siblings, that is two different people with a common parent.

One model holds both relations at once; each solution is a pair with its
witnesses, and the pairs are reported once each with a < b.
"""

from ortools.sat.python import cp_model

from got_family import load_family
from got_parents import PairCollector


def sibling_cousin_pairs(family):
    """Return the sorted (a, b) id pairs, a < b, that are siblings and cousins."""
    model = cp_model.CpModel()
    n = len(family)
    # Variables: the two characters, and the witnesses that relate them.
    a = model.new_int_var(0, n - 1, "a")
    b = model.new_int_var(0, n - 1, "b")
    shared_parent = model.new_int_var(0, n - 1, "shared_parent")   # parent of both a and b
    parent_of_a = model.new_int_var(0, n - 1, "parent_of_a")       # one side of the cousin link
    parent_of_b = model.new_int_var(0, n - 1, "parent_of_b")       # the other side
    grandparent = model.new_int_var(0, n - 1, "grandparent")       # common parent of those two
    pairs = family.parent_pairs
    # Each pair is counted once, and a character is not its own sibling.
    model.add(a < b)
    # Siblings: a and b have the same parent shared_parent.
    model.add_allowed_assignments([a, shared_parent], pairs)
    model.add_allowed_assignments([b, shared_parent], pairs)
    # Cousins: parent_of_a and parent_of_b are different children of grandparent.
    model.add_allowed_assignments([a, parent_of_a], pairs)
    model.add_allowed_assignments([b, parent_of_b], pairs)
    model.add_allowed_assignments([parent_of_a, grandparent], pairs)
    model.add_allowed_assignments([parent_of_b, grandparent], pairs)
    model.add(parent_of_a != parent_of_b)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    collector = PairCollector([a, b, parent_of_a, parent_of_b])
    status = solver.solve(model, collector)
    witnesses = {}
    for pair_a, pair_b, side_a, side_b in collector.solutions:
        witnesses.setdefault((pair_a, pair_b), (side_a, side_b))
    return solver.status_name(status), len(collector.solutions), witnesses


if __name__ == "__main__":
    family = load_family()
    status, solution_count, witnesses = sibling_cousin_pairs(family)
    print(f"Status: {status}, {solution_count} solutions, {len(witnesses)} distinct pairs")
    for (a, b), (side_a, side_b) in sorted(witnesses.items(), key=lambda item: family.names[item[0][0]]):
        print(f"  {family.names[a]} & {family.names[b]}"
              f"  (cousins through {family.names[side_a]} and {family.names[side_b]})")

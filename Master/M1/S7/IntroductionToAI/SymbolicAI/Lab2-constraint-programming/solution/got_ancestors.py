#!/usr/bin/env python3
"""Question 10: a character's ancestors, generation by generation.

CP has no recursion, so generation g gets its own model: a chain of g + 1
variables x0 .. xg where x0 is the character and each x(i+1) is a parent
of x(i). Every solution is one path up the tree; the distinct values of xg
are the ancestors g generations up.
"""

from ortools.sat.python import cp_model

from got_family import load_family
from got_parents import PairCollector

MAX_GENERATION = 6


def ancestors_at(family, character, generation):
    """Return the sorted ids of the character's ancestors `generation` steps up."""
    model = cp_model.CpModel()
    # Variables: the path from the character (chain[0]) up to an ancestor (chain[-1]).
    chain = [model.new_int_var(0, len(family) - 1, f"x{i}") for i in range(generation + 1)]
    # The path starts at the character.
    model.add(chain[0] == family.ids[character])
    # Each step goes from a child to one of its parents.
    for child, parent in zip(chain, chain[1:]):
        model.add_allowed_assignments([child, parent], family.parent_pairs)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    collector = PairCollector([chain[-1]])
    solver.solve(model, collector)
    return sorted({ancestor for (ancestor,) in collector.solutions})


def generation_label(generation):
    """1 -> parents, 2 -> grandparents, 3 -> great-grandparents, ..."""
    if generation == 1:
        return "parents"
    return "great-" * (generation - 2) + "grandparents"


if __name__ == "__main__":
    family = load_family()
    for generation in range(1, MAX_GENERATION + 1):
        ancestors = ancestors_at(family, "Arya Stark", generation)
        names = ", ".join(family.names[a] for a in ancestors) or "(none in the dataset)"
        print(f"{generation_label(generation)} ({len(ancestors)}): {names}")

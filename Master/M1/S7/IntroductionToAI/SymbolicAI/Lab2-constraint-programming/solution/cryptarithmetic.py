#!/usr/bin/env python3
"""Question 7: a generic cryptarithmetic solver on CP-SAT.

A puzzle is a string "WORD + WORD + ... = WORD" in base 10 with only the
'+' operator and any number of operands. Each letter gets a digit so that
the sum holds, distinct letters get distinct digits, and no word of more
than one letter starts with 0.

Usage: python cryptarithmetic.py ["SEND + MORE = MONEY" ...]
"""

import sys

from ortools.sat.python import cp_model

BASE = 10
EXAMPLE_PUZZLES = [
    "SEND + MORE = MONEY",
    "CROSS + ROADS = DANGER",
    "SIX + SEVEN + SEVEN = TWENTY",  # three operands
    "A + B = C",  # one-letter words may be 0: many solutions
    "ONE + ONE + ONE = THREE",  # 3 * 999 < 10000: no solution
]


def parse_puzzle(puzzle):
    """Split "A + B = C" into (["A", "B"], "C"); raise ValueError if malformed."""
    if puzzle.count("=") != 1:
        raise ValueError(f"expected exactly one '=' in {puzzle!r}")
    left, right = puzzle.split("=")
    operands = [word.strip().upper() for word in left.split("+")]
    result = right.strip().upper()
    for word in operands + [result]:
        if not word.isalpha():
            raise ValueError(f"{word!r} is not a word of letters")
    return operands, result


def word_value(word, letters):
    """The linear expression for the number a word spells, most significant letter first."""
    return sum(letters[ch] * BASE ** power for power, ch in enumerate(reversed(word)))


def build_model(puzzle):
    """Return (model, letters) where letters maps each letter to its digit variable."""
    operands, result = parse_puzzle(puzzle)
    words = operands + [result]
    distinct = sorted(set("".join(words)))
    if len(distinct) > BASE:
        raise ValueError(f"{len(distinct)} letters cannot get distinct digits in base {BASE}")
    model = cp_model.CpModel()
    # Variables: the digit each letter stands for.
    letters = {ch: model.new_int_var(0, BASE - 1, ch) for ch in distinct}
    # Different letters stand for different digits.
    model.add_all_different(list(letters.values()))
    # A word of several letters does not start with 0.
    for word in words:
        if len(word) > 1:
            model.add(letters[word[0]] != 0)
    # The operands add up to the result.
    model.add(sum(word_value(word, letters) for word in operands) == word_value(result, letters))
    return model, letters


class _SolutionCollector(cp_model.CpSolverSolutionCallback):
    """Stores every solution as a {letter: digit} dict."""

    def __init__(self, letters):
        super().__init__()
        self.letters = letters
        self.solutions = []

    def on_solution_callback(self):
        self.solutions.append({ch: self.value(v) for ch, v in self.letters.items()})


def solve_all(puzzle):
    """Return (status_name, solutions): every digit assignment that solves the puzzle."""
    model, letters = build_model(puzzle)
    solver = cp_model.CpSolver()
    solver.parameters.enumerate_all_solutions = True
    collector = _SolutionCollector(letters)
    status = solver.solve(model, collector)
    return solver.status_name(status), collector.solutions


def solution_to_text(puzzle, assignment):
    """Write the puzzle as a column addition with digits in place of letters."""
    operands, result = parse_puzzle(puzzle)

    def digits(word):
        return "".join(str(assignment[ch]) for ch in word)

    width = max(len(word) for word in operands + [result]) + 2
    lines = [digits(operands[0]).rjust(width)]
    lines += ["+ " + digits(word).rjust(width - 2) for word in operands[1:]]
    lines += ["=" * width, digits(result).rjust(width)]
    mapping = ", ".join(f"{ch}->{d}" for ch, d in sorted(assignment.items()))
    return "\n".join(lines) + f"\n({mapping})"


if __name__ == "__main__":
    puzzles = sys.argv[1:] or EXAMPLE_PUZZLES
    for puzzle in puzzles:
        status, solutions = solve_all(puzzle)
        print(f"{puzzle}: {status}, {len(solutions)} solution(s)")
        if solutions:
            print(solution_to_text(puzzle, solutions[0]))
        print()

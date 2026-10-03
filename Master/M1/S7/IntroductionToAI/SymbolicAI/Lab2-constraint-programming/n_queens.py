#!/usr/bin/env python3
"""Questions 2-4: the N-queens problem, modelled two ways with CP-SAT.

One variable per column: queens[c] is the row of the queen in column c, so
two queens can never share a column by construction.

- binary model (Q2): every pair of queens gets three x != y constraints
  (different rows, different rising diagonals, different falling diagonals);
- global model (Q4): three AllDifferent constraints over the rows and the
  two diagonal expressions.

Usage: python n_queens.py N [--model binary|global]
"""

import argparse

from ortools.sat.python import cp_model


def binary_model(n):
    """Return (model, queens) using only pairwise != constraints."""
    model = cp_model.CpModel()
    # Variables: the row of the queen standing in each column.
    queens = [model.new_int_var(0, n - 1, f"queen_{column}") for column in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            # Two queens never share a row.
            model.add(queens[i] != queens[j])
            # Two queens never share a rising diagonal (row - column constant).
            model.add(queens[i] - i != queens[j] - j)
            # Two queens never share a falling diagonal (row + column constant).
            model.add(queens[i] + i != queens[j] + j)
    return model, queens


def global_model(n):
    """Return (model, queens) using three AllDifferent global constraints."""
    model = cp_model.CpModel()
    # Variables: the row of the queen standing in each column.
    queens = [model.new_int_var(0, n - 1, f"queen_{column}") for column in range(n)]
    # All rows are different.
    model.add_all_different(queens)
    # All rising diagonals are different.
    model.add_all_different([queens[c] - c for c in range(n)])
    # All falling diagonals are different.
    model.add_all_different([queens[c] + c for c in range(n)])
    return model, queens


MODELS = {"binary": binary_model, "global": global_model}


def solve_queens(n, model_name="global"):
    """Solve N-queens with the chosen model.

    Returns (status_name, rows) where rows[c] is the queen's row in column c,
    or None when no solution exists.
    """
    model, queens = MODELS[model_name](n)
    solver = cp_model.CpSolver()
    status = solver.solve(model)
    if status in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return solver.status_name(status), [solver.value(q) for q in queens]
    return solver.status_name(status), None


def board_to_text(rows):
    """Draw the board, row n-1 on top as on a chessboard; 'Q' marks a queen.

    Rows and columns are labelled with the indices the model uses, so the
    queen in column c sits on the line labelled rows[c].
    """
    n = len(rows)
    width = len(str(n - 1))
    lines = []
    for row in range(n - 1, -1, -1):
        cells = [("Q" if rows[column] == row else ".").rjust(width) for column in range(n)]
        lines.append(f"{row:>{width}} | " + " ".join(cells))
    lines.append(" " * width + " + " + "-" * (n * (width + 1) - 1))
    lines.append(" " * (width + 3) + " ".join(str(c).rjust(width) for c in range(n)))
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Solve the N-queens problem.")
    parser.add_argument("n", type=int, help="board size")
    parser.add_argument("--model", choices=MODELS, default="global")
    arguments = parser.parse_args()

    status, rows = solve_queens(arguments.n, arguments.model)
    print(f"{arguments.n}-queens, {arguments.model} model: {status}")
    if rows is not None:
        print(board_to_text(rows))

from typing import List, Optional
from pychoco import Model, backend

Solution = List[List[bool]]


class NqueensPychoco:
    def __init__(self, n: int) -> None:
        """Construct an instance of the n‑queens problem."""
        self.size: int = n              # data
        self.model: Optional[Model] = None
        self.col: Optional[List["IntVar"]] = None   # colonne de la reine en ligne i
        self.solution: Optional[Solution] = None

    def create_model(self) -> Model:
        """Create the model of the n‑queens problem."""
        n = self.size
        self.model = Model("N-queens")

        # col[i]: the column of the queen of row i (one queen per row by construction)
        self.col = self.model.intvars(n, 0, n - 1)

        # no two queens in the same column
        self.model.all_different(self.col).post()
        # no two queens on the same descending diagonal: col[i] - i all different
        self.model.all_different([self.model.int_offset_view(self.col[i], -i) for i in range(n)]).post()
        # no two queens on the same ascending diagonal: col[i] + i all different
        self.model.all_different([self.model.int_offset_view(self.col[i], i) for i in range(n)]).post()

        return self.model

    def to_solution(self) -> None:
        """Build a solution (boolean board) from the current solver state."""
        n = self.size
        columns = [v.get_value() for v in self.col]
        self.solution = [[False] * n for _ in range(n)]
        for i in range(n):
            self.solution[i][columns[i]] = True

    def print_solution(self) -> None:
        """Print the solution of the problem."""
        if self.solution is None:
            print("No solution")
            return
        for row in self.solution:
            print("".join("#" if cell else "-" for cell in row))

    def solve(self) -> None:
        """Solve the instance of n‑queens."""
        self.create_model()
        solver = self.model.get_solver()
        solver.limit_time("60s")
        found = solver.solve()
        self.print_solver_info(solver)
        if found:
            self.to_solution()
        else:
            self.solution = None

    def sol_enumeration(self) -> List[List[int]]:
        """Enumerate and return all solutions (as list of columns)."""
        self.create_model()
        solver = self.model.get_solver()
        solver.limit_time("60s")
        solutions: List[List[int]] = []
        while solver.solve():
            solutions.append([v.get_value() for v in self.col])
            self.to_solution()      # keep the last solution in self.solution
        return solutions

    def print_solver_info(self, solver) -> None:
        """Print solver informations: time, nodes, backtracks, fails, restarts."""
        # pychoco 0.3.0 returns seconds here, not milliseconds
        print("time (s):   ", solver.get_time_count())
        # pychoco 0.3.0's solver.get_node_count() returns the time (a second definition
        # overrides the first in solver.py), so the node count is read from the backend
        print("nodes:      ", backend.get_node_count(solver._handle))
        print("backtracks: ", solver.get_backtrack_count())
        print("fails:      ", solver.get_fail_count())
        print("restarts:   ", solver.get_restart_count())

if __name__ == "__main__":
    n = 4
    n_queens = NqueensPychoco(n)
    n_queens.solve()
    n_queens.print_solution()
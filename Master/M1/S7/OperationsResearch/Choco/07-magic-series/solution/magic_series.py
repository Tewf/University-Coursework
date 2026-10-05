from typing import List, Optional
from pychoco import Model, backend

Solution = List[int]


class MagicSeriesPychoco:
    """Magic series of length n: x[i] is the number of times value i occurs in x."""

    def __init__(self, n: int) -> None:
        """Construct an instance of the magic series problem of length n."""
        self.size: int = n                      # data: length of the series
        self.model: Optional[Model] = None
        self.x = None                           # x[i] = entry i = occurrences of value i
        self.solution: Optional[Solution] = None

    def create_model(self) -> Model:
        """Create the model of the magic series problem and return it."""
        n = self.size
        self.model = Model("Magic series")

        # x[i]: the i-th entry of the series, a value between 0 and n-1
        self.x = self.model.intvars(n, 0, n - 1)

        # value i occurs exactly x[i] times in the series
        for i in range(n):
            self.model.count(i, self.x, self.x[i]).post()

        # redundant: the n positions each hold one value, so the counts add up to n
        self.model.sum(self.x, "=", n).post()
        # redundant: the sum of the entries counted value by value, sum(i * x[i]), is also n
        self.model.scalar(self.x, list(range(n)), "=", n).post()

        return self.model

    def solve(self) -> None:
        """Solve the instance and keep the first solution found (None if there is none)."""
        self.create_model()
        solver = self.model.get_solver()
        solver.limit_time("60s")
        found = solver.solve()
        self.print_solver_info(solver)
        if found:
            self.to_solution()
        else:
            self.solution = None

    def to_solution(self) -> None:
        """Copy the current values of x into self.solution."""
        self.solution = [v.get_value() for v in self.x]

    def sol_enumeration(self) -> List[Solution]:
        """Enumerate all the magic series of length n (within 60 s) and return them."""
        self.create_model()
        solver = self.model.get_solver()
        solver.limit_time("60s")
        solutions: List[Solution] = []
        while solver.solve():
            self.to_solution()
            solutions.append(self.solution)
        return solutions

    def print_solution(self) -> None:
        """Print the series found, or say there is none."""
        if self.solution is None:
            print("No solution")
        else:
            print(self.solution)

    def print_solver_info(self, solver) -> None:
        """Print solver information: time, nodes, backtracks, fails, restarts."""
        # pychoco 0.3.0 returns seconds here, not milliseconds
        print("Time (s):   ", solver.get_time_count())
        # pychoco 0.3.0's solver.get_node_count() returns the time (a second definition
        # overrides the first in solver.py), so the node count is read from the backend
        print("Nodes:      ", backend.get_node_count(solver._handle))
        print("Backtracks: ", solver.get_backtrack_count())
        print("Fails:      ", solver.get_fail_count())
        print("Restarts:   ", solver.get_restart_count())


if __name__ == "__main__":
    series = MagicSeriesPychoco(4)
    series.solve()
    series.print_solution()
    for size in range(1, 11):
        print("n =", size, ":", MagicSeriesPychoco(size).sol_enumeration())

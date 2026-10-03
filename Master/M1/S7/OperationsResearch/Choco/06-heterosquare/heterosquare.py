from typing import List, Optional
from pychoco import Model, backend


# Let's define a solution, a square as a List[List[int]].
Solution = List[List[int]]


class HeteroSquarePychoco:
    def __init__(self, n: int) -> None:
        """Construct an instance of the heterosquare problem."""
        # - keep the size (n)
        # - keep the current solution as None
        # - if you want, keep self.model, self.val, self.sum_lcd as None
        self.size: int = n
        self.model: Optional[Model] = None
        self.val = None
        self.sum_lcd = None
        self.solution: Optional[Solution] = None

    def create_model(self) -> Model:
        """Create the model of the problem instance."""
        n = self.size
        self.model = Model("Heterosquare")

        # val[i][j]: the integer placed in row i, column j, in 1..n²
        self.val = [self.model.intvars(n, 1, n * n) for _ in range(n)]
        # sum_lcd: the n row sums, then the n column sums, then the two diagonal sums
        self.sum_lcd = self.model.intvars(2 * n + 2, n, n * n * n)

        # each integer of 1..n² is used exactly once
        cells = [self.val[i][j] for i in range(n) for j in range(n)]
        self.model.all_different(cells).post()

        # sum_lcd[i] is the sum of row i
        for i in range(n):
            self.model.sum(self.val[i], "=", self.sum_lcd[i]).post()
        # sum_lcd[n + j] is the sum of column j
        for j in range(n):
            self.model.sum([self.val[i][j] for i in range(n)], "=", self.sum_lcd[n + j]).post()
        # the last two are the main diagonal and the anti-diagonal
        self.model.sum([self.val[i][i] for i in range(n)], "=", self.sum_lcd[2 * n]).post()
        self.model.sum([self.val[i][n - 1 - i] for i in range(n)], "=", self.sum_lcd[2 * n + 1]).post()

        # heterosquare: all 2n+2 line sums are different
        self.model.all_different(self.sum_lcd).post()

        # standard form, part 1: the top-left corner is the smallest corner
        top_left = self.val[0][0]
        self.model.arithm(top_left, "<", self.val[0][n - 1]).post()
        self.model.arithm(top_left, "<", self.val[n - 1][0]).post()
        self.model.arithm(top_left, "<", self.val[n - 1][n - 1]).post()
        # standard form, part 2: cell [0,1] is smaller than its mirror [1,0]
        self.model.arithm(self.val[0][1], "<", self.val[1][0]).post()

        return self.model

    def solve(self) -> None:
        """Solve the instance of heterosquare."""
        # 1. create the model
        mdl = self.create_model()
        print("\nSolving model....")

        # 2. get the solver
        solver = mdl.get_solver()
        # 3. set a time limit (60 seconds) via limit_time
        solver.limit_time("60s")

        # 4. solve and print solver info (stats via solver.get_*)
        if solver.solve():
            # 5. if a solution exists, build self.solution
            n = self.size
            self.solution = [
                [self.val[i][j].get_value() for j in range(n)]
                for i in range(n)
            ]
            print("Solution:\n")
        else:
            print("No solution found\n")
            self.solution = None
        self.print_solver_info(solver)

    def sol_enumeration(self) -> List[Solution]:
        """Enumerate and return all solutions.
        The method returns a list of Solution, i.e. a List[List[List[int]]]."""
        solver = self.create_model().get_solver()
        solver.limit_time("60s")
        n = self.size
        solutions = []
        # each call to solve() resumes the search and returns the next solution
        while solver.solve():
            solutions.append([[self.val[i][j].get_value() for j in range(n)] for i in range(n)])
        # keep the last solution found, or None when there is none
        self.solution = solutions[-1] if solutions else None
        return solutions

    def print_solution(self) -> None:
        """Print the solution of the problem."""
        if self.solution is None:
            print("No solution")
            return
        for row in self.solution:
            print(" ".join(f"{value:3d}" for value in row))

    # Call this function in the solve method, after solving the model
    def print_solver_info(self, solver) -> None:
        """Print solver information: time, number of nodes, backtracks, fails, restarts.
        (Note: pychoco does not expose the number of variables and constraints directly.)"""
        print("Statistics:")
        # get_time_count() is in seconds (Choco's Solver.getTimeCount)
        print("Time (s):         ", solver.get_time_count())
        # pychoco 0.3.0 redefines get_node_count() further down solver.py and the
        # copy returns the time, so the node counter is read from the backend
        print("Nodes:            ", backend.get_node_count(solver._handle))
        print("Backtracks:       ", solver.get_backtrack_count())
        print("Fails:            ", solver.get_fail_count())
        print("Restarts:         ", solver.get_restart_count())


if __name__ == "__main__":
    heterosquare = HeteroSquarePychoco(3)
    heterosquare.solve()
    heterosquare.print_solution()

    print("nb sol of size 2 : ", len(HeteroSquarePychoco(2).sol_enumeration()))
    print("nb sol of size 3 : ", len(HeteroSquarePychoco(3).sol_enumeration()))
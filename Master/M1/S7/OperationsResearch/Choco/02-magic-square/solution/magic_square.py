from typing import List, Optional
from pychoco import Model

Solution = List[List[int]]


class MagicSquarePychoco:
    def __init__(self, n: int) -> None:
        """Construct an instance of the magic square problem of size n."""
        self.size: int = n
        self.model: Optional[Model] = None
        # square[i][j] is the integer placed in row i, column j
        self.square = None
        self.solution: Optional[Solution] = None

    def create_model(self) -> Model:
        """Create the model of the problem instance."""
        n = self.size
        self.model = Model("Magic square")

        # one variable per cell, holding an integer of 1..n²
        self.square = [self.model.intvars(n, 1, n * n) for _ in range(n)]
        # every row, column and diagonal sums to the magic constant n(n²+1)/2
        magic = n * (n * n + 1) // 2

        # each integer of 1..n² is used exactly once
        cells = [self.square[i][j] for i in range(n) for j in range(n)]
        self.model.all_different(cells).post()

        # each row sums to the magic constant
        for i in range(n):
            self.model.sum(self.square[i], "=", magic).post()
        # each column sums to the magic constant
        for j in range(n):
            self.model.sum([self.square[i][j] for i in range(n)], "=", magic).post()
        # the main diagonal and the anti-diagonal sum to the magic constant
        self.model.sum([self.square[i][i] for i in range(n)], "=", magic).post()
        self.model.sum([self.square[i][n - 1 - i] for i in range(n)], "=", magic).post()

        # standard form, part 1: the top-left corner is the smallest corner
        top_left = self.square[0][0]
        self.model.arithm(top_left, "<", self.square[0][n - 1]).post()
        self.model.arithm(top_left, "<", self.square[n - 1][0]).post()
        self.model.arithm(top_left, "<", self.square[n - 1][n - 1]).post()
        # standard form, part 2: cell [0,1] is smaller than its mirror [1,0]
        self.model.arithm(self.square[0][1], "<", self.square[1][0]).post()

        return self.model

    def _read_square(self) -> Solution:
        """Return the values of the current solution as an n x n list."""
        return [[cell.get_value() for cell in row] for row in self.square]

    def solve(self) -> Solution:
        """"Solve the instance of magic square and return one solution."""
        solver = self.create_model().get_solver()
        if solver.solve():
            self.solution = self._read_square()
        else:
            self.solution = None
        return self.solution

    def sol_enumeration(self) -> List[Solution]:
        """Enumerate and return all solutions."""
        solver = self.create_model().get_solver()
        solutions = []
        # each call to solve() resumes the search and returns the next solution
        while solver.solve():
            solutions.append(self._read_square())
        if solutions:
            self.solution = solutions[-1]
        return solutions

    def print_solution(self) -> None:
        """Print the solution of the problem."""
        if self.solution is None:
            print("No solution")
            return
        for row in self.solution:
            print(" ".join(f"{value:3d}" for value in row))


if __name__ == "__main__":
    magic = MagicSquarePychoco(4)
    magic.solve()
    magic.print_solution()
    print("standard-form magic squares of order 3:", len(MagicSquarePychoco(3).sol_enumeration()))
    print("standard-form magic squares of order 4:", len(MagicSquarePychoco(4).sol_enumeration()))

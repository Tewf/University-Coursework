from pychoco import Model
from typing import List, Optional


class Sujiko:
    """
    Sujiko is a logic-based, combinatorial number-placement puzzle created by Jai Gomer of Kobayaashi Studios.
    <p>
    The puzzle takes place on a 3x3 grid with four circled number clues
    at the centre of each quadrant which indicate the sum of the four numbers in that quadrant.
    The numbers 1-9 must be placed in the grid, in accordance with the circled clues, to complete the puzzle.
    """

    def __init__(self, circles: List[int] = None, clues: List[int] = None):
        """
        Build a Sujiko puzzle with default clues,
        or from given `circles` and `clues`.
        """
        if circles is None:
            # default clues {NW, NE, SW, SE}
            circles = [10, 21, 18, 20]
        if clues is None:
            # default clues {NW, N, NE, W, C, E, SW, S, SE}
            clues = [0, 0, 0, 0, 0, 0, 8, 0, 7]
        self.circles = circles
        self.clues = clues
        self.model = None
        # grid[row][col]: the number placed in that cell, filled by modelling()
        self.grid = None
        self.modelling()

    def get_model(self) -> Model:
        """
        Public accessor.
        """
        return self.model

    def modelling(self) -> None:
        """
        Modelling of the problem.
        """
        self.model = Model("Sujiko")

        # the 3x3 grid, one variable per cell holding a number in 1..9
        self.grid = [self.model.intvars(3, 1, 9) for _ in range(3)]

        # Constraint 1: "The numbers 1-9 must be placed in the grid"
        # implies that all values must be different
        cells = [self.grid[row][col] for row in range(3) for col in range(3)]
        self.model.all_different(cells).post()

        # Constraint 2: "each quadrant which indicate the sum of the four numbers in that quadrant"
        # quadrant i (NW, NE, SW, SE) sums to its circled value
        for i in range(4):
            self.model.sum(self.quadrant(self.grid, i), "=", self.circles[i]).post()

        # Constraint 3: "the clues"
        # a non-zero clue fixes its cell (clues are listed row by row, 0 means empty)
        for k in range(9):
            if self.clues[k] != 0:
                self.model.arithm(cells[k], "=", self.clues[k]).post()

    @staticmethod
    def quadrant(grid, i: int) -> List["IntVar"]:
        """
        Returns the four variables in the i-th quadrant (NW, NE, SW, SE).
        """
        x = i // 2
        y = i % 2
        return [
            grid[x][y],
            grid[x + 1][y],
            grid[x][y + 1],
            grid[x + 1][y + 1],
        ]

    def next_solution(self) -> Optional[List[int]]:
        """
        Return the next solution found as array of int of length 9
        that represents the 3x3 flattened grid.
        If no solution is found, return None.
        """
        solver = self.model.get_solver()
        if solver.solve():
            # the grid read row by row into a flat list of 9 integers
            flat = [self.grid[row][col].get_value() for row in range(3) for col in range(3)]
            return flat
        else:
            return None


def main() -> None:
    puzzle = Sujiko()
    solution = puzzle.next_solution()
    if solution is None:
        print("No solution found")
        return
    for row in range(3):
        print(" ".join(str(value) for value in solution[3 * row:3 * row + 3]))


if __name__ == "__main__":
    main()

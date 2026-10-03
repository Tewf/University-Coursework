from typing import Optional
from pychoco import Model

from car_seq_instance import CarSeqInstance


class CarSeqSolver:
    """
    A class to model the solver of the car sequencing problem.
    """

    # ------------------------------------------------------------------
    # Fields
    # ------------------------------------------------------------------

    def __init__(self, data: CarSeqInstance, element_model: bool = True) -> None:
        """
        Constructor of the car sequencing solver with options.
        :param data: reference to the dataset
        :param element_model: True if channeling uses Element,
                              False if it uses reified IfThen constraints
        """
        # Reference to the dataset
        self.data: CarSeqInstance = data

        # True if the channeling is modeled using Element constraints,
        # False if it is modeled using reified IfThen constraints
        self.elementCt: bool = element_model

        # A reference to the PyChoco model
        self.model: Optional[Model] = None

        # Variables of the model
        self.slot = None    # slot[i]: class of the car at position i
        self.x = None       # x[i][o]: 1 iff the car at position i needs option o

        # Store solution
        self.sol: Optional[list[int]] = None
        self.isSat: bool = False
        self.nbFail: int = 0
        self.cpu_in_s: float = 0.0

        # State the model
        self.stateModel()

    # ------------------------------------------------------------------
    # Getters (for statistics / automatic tests)
    # ------------------------------------------------------------------

    def getNbFail(self) -> int:
        """
        :return: the number of fails of the search tree
        """
        return self.nbFail

    def getCpu_in_s(self) -> float:
        """
        :return: the cpu time
        """
        return self.cpu_in_s

    def isSat_(self) -> bool:
        """
        :return: True if a solution has been found
        """
        return self.isSat

    def get_name(self) -> str:
        """
        :return: a short name of the formulation, printed by executable.py
        """
        return "M2-Element" if self.elementCt else "M1-IfThen"

    def getChocoSolver(self):
        """
        :return: the choco solver so automatic tests can be performed on it
        WARNING: this method may be required by the caseine activity
        """
        return self.model.get_solver()

    # ------------------------------------------------------------------
    # Model
    # ------------------------------------------------------------------

    def stateModel(self) -> None:
        """
        State the car sequencing model taking into account the various options.
        """
        d = self.data

        n = d.getNbCars()
        nb_classes = d.getNbClasses()
        nb_options = d.getNbOptions()
        self.model = Model("CarSeq_" + self.get_name())

        # slot[i]: class of the car placed at position i
        self.slot = self.model.intvars(n, 0, nb_classes - 1)
        # x[i][o]: 1 iff the car at position i needs option o
        self.x = [[self.model.boolvar(name=f"x_{i}_{o}") for o in range(nb_options)]
                  for i in range(n)]

        # demand: exactly getDemand(k) cars of class k in the sequence
        for k in range(nb_classes):
            self.model.count(k, self.slot, self.model.intvar(d.getDemand(k))).post()

        for o in range(nb_options):
            q = d.getBlockSize(o)
            column = [self.x[i][o] for i in range(n)]
            # every window of q consecutive positions holds between min and max cars needing option o
            for start in range(n - q + 1):
                window = column[start:start + q]
                self.model.sum(window, "<=", d.getMaxOccurrence(o)).post()
                self.model.sum(window, ">=", d.getMinOccurrence(o)).post()
            # redundant: the demand fixes how many cars in total need option o
            self.model.sum(column, "=", d.getDemandOfOption(o)).post()

        # needs[o][k] = 1 if class k needs option o (a constant table read by Element)
        needs = [[1 if d.isOptionOInClassk(o, k) else 0 for k in range(nb_classes)]
                 for o in range(nb_options)]

        if self.elementCt:   # Channeling based on Element constraints
            # x[i][o] = needs[o][slot[i]]: one Element per position and option
            for i in range(n):
                for o in range(nb_options):
                    self.model.element(self.x[i][o], needs[o], self.slot[i]).post()
        else:                # Channeling based on IfThen constraints
            # slot[i] = k  =>  x[i][o] = needs[o][k]: one implication per position, option and class
            for i in range(n):
                for o in range(nb_options):
                    for k in range(nb_classes):
                        self.model.if_then(self.model.arithm(self.slot[i], "=", k),
                                           self.model.arithm(self.x[i][o], "=", needs[o][k]))

    # ------------------------------------------------------------------
    # Solving
    # ------------------------------------------------------------------

    def solve(self, time_limit_s: Optional[int] = None) -> Optional[list[int]]:
        """
        WARNING: this method may be required by the caseine activity.
        This method must return the solution found as a list of integers
        encoding the sequence of cars (sequence of car classes).

        Example:
        a solution to ford10_3_4.car could be [1, 2, 0, 2, 0, 2, 2, 0, 2, 1]

        :param time_limit_s: optional time limit in seconds
        :return: the sequence of cars found or None if no solution has been found
        """
        solver = self.model.get_solver()
        if time_limit_s is not None:
            solver.limit_time(f"{time_limit_s}s")

        sol = None
        if solver.solve():
            sol = [v.get_value() for v in self.slot]
            self.sol = sol
            self.isSat = True
        else:
            self.sol = None
            self.isSat = False

        # Statistics
        self.nbFail = int(solver.get_fail_count())
        # pychoco 0.3.0's get_time_count() is already in seconds
        self.cpu_in_s = float(solver.get_time_count())
        return sol
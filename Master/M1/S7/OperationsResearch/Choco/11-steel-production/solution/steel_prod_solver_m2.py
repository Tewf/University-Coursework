from pychoco import Model


class SteelProdSlvM2:
    """
    A class to represent the CP model referred to as M2
    """

    def __init__(self, data, withDedicatedSearch=False):
        """
        Constructor
        :param data:
        :param withDedicatedSearch: specify whether a specific branching heuristic is used
        """
        # A reference to the Choco model
        self.model = None

        # Reference to the data set
        self.data = data

        # Use a user defined search strategy
        self.withDedicatedSearch = withDedicatedSearch

        # Variables of the model (created in stateModel)
        self.x = None           # x[o]: slab on which order o is cut
        self.load = None        # load[s]: total weight of the orders on slab s
        self.loss = None        # loss[s]: unused steel of slab s
        self.total_loss = None  # sum of the losses, the objective

        # Optional fields to store solution information
        self.sol = None
        self.loss_value = -1
        self.nbFail = 0
        self.cpu_in_s = 0.0

        self.stateModel()

    def getChocoSolver(self):
        """
        :return: the Choco solver so automatic tests can be performed on it
        WARNING: this method is required by the caseine activity
        """
        return self.model.get_solver()

    def getBestSolValue(self):
        return self.loss_value
        
    def getCpu_in_s(self):
        return self.cpu_in_s

    def stateModel(self):
        """
        Build the Choco model for the Steel Production problem
        """
        # 1. Create a model
        self.model = Model("Steel")

        d = self.data
        n = d.getnOrders()
        nb_slabs = n                  # one order per slab is always enough
        max_capa = d.getMaxCapa()

        # loss_of_load[v]: unused steel of a slab carrying load v, once its smallest
        # capacity >= v is chosen; an empty slab is not produced, so it loses nothing
        loss_of_load = [0] + [d.minCapaForSlab(v) - v for v in range(1, max_capa + 1)]

        # 2. Create the variables
        # x[o]: slab on which order o is cut
        self.x = self.model.intvars(n, 0, nb_slabs - 1)
        # load[s]: total weight on slab s, at most the largest capacity
        self.load = self.model.intvars(nb_slabs, 0, max_capa)
        # loss[s]: unused steel of slab s
        self.loss = self.model.intvars(nb_slabs, 0, max(loss_of_load))
        # has_color[s][j]: 1 if an order of colour j+1 is cut on slab s (file colours start at 1)
        has_color = [[self.model.boolvar(name=f"col_{s}_{j}") for j in range(d.getnColors())]
                     for s in range(nb_slabs)]
        # total_loss: the objective
        self.total_loss = self.model.intvar(0, nb_slabs * max(loss_of_load), name="total_loss")

        # 3. Post the constraints
        weights = [d.getWeight(o) for o in range(n)]
        # load[s] = sum of the weights of the orders with x[o] = s
        self.model.bin_packing(self.x, weights, self.load, 0).post()
        # redundant: the loads add up to the total weight of the orders
        self.model.sum(self.load, "=", sum(weights)).post()
        for s in range(nb_slabs):
            # loss[s] = loss_of_load[load[s]], read from the precomputed table
            self.model.element(self.loss[s], loss_of_load, self.load[s]).post()
            # at most two colours on a slab
            self.model.sum(has_color[s], "<=", 2).post()
            # an order cut on slab s puts its colour on slab s
            for o in range(n):
                self.model.if_then(self.model.arithm(self.x[o], "=", s),
                                   self.model.arithm(has_color[s][d.getColor(o) - 1], "=", 1))
        # total_loss = sum of the slab losses, to minimise
        self.model.sum(self.loss, "=", self.total_loss).post()
        self.model.set_objective(self.total_loss, maximize=False)

        if self.withDedicatedSearch:
            # first-fit decreasing: place the heaviest orders first, each on the lowest slab index
            heaviest_first = sorted(range(n), key=lambda o: -weights[o])
            self.getChocoSolver().set_input_order_lb_search(*[self.x[o] for o in heaviest_first])

    def solve(self):
        """
        Solve the model and return the solution

        :return: an array of length the number of orders that describes the solution.
                 sol[i] is the slab where the i-th order is assigned.
                 Finally, slabs are indexed from 0 to at most nOrders-1.
        """
        sol = None
        solver = self.getChocoSolver()

        while solver.solve():
            # each new solution is strictly better than the previous one: keep the last
            sol = [var.get_value() for var in self.x]
            self.sol = sol
            self.loss_value = self.total_loss.get_value()

        self.nbFail = solver.get_backtrack_count()
        # pychoco 0.3.0's get_time_count() is already in seconds
        self.cpu_in_s = solver.get_time_count()
        return sol

    def makeTimeLimit(self, limitInS):
        """
        This method is used for the test in Caseine, it will be called before
        the call to solve() in order to test the quality of solutions.
        WARNING: this method is required by the caseine activity
        """
        self.getChocoSolver().limit_time(limitInS)
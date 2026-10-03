from pychoco import Model
from typing import List, Optional


class WarehouseLocation:
    """
    Warehouse Location problem: a company considers opening warehouses
    at some candidate locations in order to supply its existing stores.

    n: number of stores
    m: number of potential warehouses
    c_{ij}: cost for connecting store i to warehouse j
    k_j: maximum number of stores that can connect to warehouse j
    F: fixed cost for opening a warehouse.

    At most k_j stores connected to warehouse j.

    The objective is to determine which warehouses to open, and which of these
    warehouses should be connected to the various stores, such
    that the sum of the maintenance and supply costs is minimized.

    <a ref="https://www.csplib.org/Problems/prob034/">CSPLib</a>
    """

    def __init__(
        self,
        warehouses: List[str] = None,
        stores: int = 10,
        fixed_cost: int = 30,
        capacities: List[int] = None,
        supply_costs: List[List[int]] = None
    ):
        if warehouses is None:
            warehouses = ["Bonn", "Bordeaux", "London", "Paris", "Rome"]
        if capacities is None:
            capacities = [1, 4, 2, 1, 3]
        if supply_costs is None:
            supply_costs = [
                [20, 24, 11, 25, 30],
                [28, 27, 82, 83, 74],
                [74, 97, 71, 96, 70],
                [2, 55, 73, 69, 61],
                [46, 96, 59, 83, 4],
                [42, 22, 29, 67, 59],
                [1, 5, 73, 59, 56],
                [10, 73, 13, 43, 96],
                [93, 35, 63, 85, 46],
                [47, 65, 55, 71, 95]
            ]
        # Data
        self.warehouses: List[str] = warehouses
        self.stores: int = stores
        self.fixed_cost: int = fixed_cost
        self.capacities: List[int] = capacities
        self.supply_costs: List[List[int]] = supply_costs

        # Solver parts
        self.model: Model = None
        self.supplier = None    # supplier[s]: index of the warehouse serving store s
        self.open = None        # open[w]: 1 if warehouse w is opened
        self.cost = None        # cost[s]: connection cost paid for store s
        self.tot_cost = None    # total cost: fixed costs of open warehouses + connection costs

        self.modelling()

    def get_model(self) -> Model:
        """
        Public accessor.
        """
        return self.model

    def modelling(self) -> None:
        """
        Modelling of the Warehouse Location Problem.
        """
        nb_warehouses = len(self.warehouses)
        nb_stores = self.stores
        self.model = Model("Warehouse Location")

        # supplier[s]: the warehouse that serves store s
        self.supplier = self.model.intvars(nb_stores, 0, nb_warehouses - 1)
        # open[w]: true if warehouse w is opened
        self.open = [self.model.boolvar(name=f"open_{w}") for w in range(nb_warehouses)]
        # cost[s]: connection cost of store s, between 0 and the largest cost in the table
        max_cost = max(max(row) for row in self.supply_costs)
        self.cost = self.model.intvars(nb_stores, 0, max_cost)
        # tot_cost: upper bound = every warehouse opened and every store at its dearest connection
        max_total = self.fixed_cost * nb_warehouses + sum(max(row) for row in self.supply_costs)
        self.tot_cost = self.model.intvar(0, max_total, name="tot_cost")

        # constant 1, used to say "open[supplier[s]] = 1" with an element constraint
        one = self.model.intvar(1, name="one")
        for s in range(nb_stores):
            # the warehouse serving store s is open: open[supplier[s]] = 1
            # (pychoco's signature is element(value, table, index), not (table, index, value))
            self.model.element(one, self.open, self.supplier[s]).post()
            # the cost of store s is read from its row of the table: cost[s] = supply_costs[s][supplier[s]]
            self.model.element(self.cost[s], self.supply_costs[s], self.supplier[s]).post()

        for w in range(nb_warehouses):
            # served[w]: number of stores served by warehouse w, at most its capacity
            served = self.model.intvar(0, self.capacities[w], name=f"served_{w}")
            self.model.count(w, self.supplier, served).post()
            # an open warehouse serves at least one store (never pay for an idle one)
            self.model.arithm(served, ">=", self.open[w]).post()

        # tot_cost = fixed_cost * (number of open warehouses) + sum of the connection costs
        coefficients = [self.fixed_cost] * nb_warehouses + [1] * nb_stores
        self.model.scalar(self.open + self.cost, coefficients, "=", self.tot_cost).post()

        # minimise the total cost; each call to solve() then returns a strictly cheaper solution
        self.model.set_objective(self.tot_cost, maximize=False)
        # stop the search after 60 s overall (the last solution is then not proven optimal)
        self.model.get_solver().limit_time("60s")

    def next_solution(self) -> Optional[List[int]]:
        """
        Return the next solution found as an array of int
        where each element is the supplier of each store, in the order of declaration.
        An additional element is added at the end of the array, representing the total cost.

        If no solution is found, return None.
        """
        solver = self.model.get_solver()
        if solver.solve():
            suppliers = [self.supplier[s].get_value() for s in range(self.stores)]
            total_cost = self.tot_cost.get_value()
            return suppliers + [total_cost]
        else:
            return None


def main() -> None:
    print("Warehouse Location Problem")
    pb = WarehouseLocation()
    print("Run solving step")
    solution_count = 0
    while True:
        solution = pb.next_solution()
        if solution is None:
            break
        solution_count += 1
        stores = pb.stores
        for i in range(stores):
            print(f"Store #{i + 1} is supplied by {pb.warehouses[solution[i]]}")
        print(f"Total cost: {solution[stores]}")
        print()
    if solution_count == 0:
        print("No solution found")


if __name__ == "__main__":
    main()
from ortools.linear_solver import pywraplp

def solve_transportation(supply_nodes, demand_nodes, costs, capacities=None):
    """
    supply_nodes: dict {Name: SupplyAmount}
    demand_nodes: dict {Name: DemandAmount}
    costs: dict {(Source, Destination): UnitCost}
    capacities: dict {(Source, Destination): MaxCapacity} (Optional)
    """
    solver = pywraplp.Solver.CreateSolver('GLOP')
    
    # 0. BALANCE SUPPLY AND DEMAND WITH DUMMY NODES
    total_supply = sum(supply_nodes.values())
    total_demand = sum(demand_nodes.values())

    # If supply > demand → add a dummy store to absorb excess supply
    if total_supply > total_demand:
        dummy_store = "Dummy_Sink"
        demand_nodes[dummy_store] = total_supply - total_demand
        for factory in supply_nodes:
            costs[factory, dummy_store] = 0  # cost to store excess = 0

    # If demand > supply → add a dummy factory to fill missing demand
    elif total_demand > total_supply:
        dummy_factory = "Dummy_Source"
        supply_nodes[dummy_factory] = total_demand - total_supply
        for store in demand_nodes:
            costs[dummy_factory, store] = 1000  # high penalty for unmet demand

    # 1. Decision Variables
    x = {}
    for factory, store in costs:
        max_capacity = capacities.get((factory, store), solver.infinity()) if capacities else solver.infinity()
        x[factory, store] = solver.NumVar(0, max_capacity, f'x_{factory}_{store}')

    # 2. Objective
    objective = solver.Objective()
    for factory, store in costs:
        objective.SetCoefficient(x[factory, store], costs[factory, store])
    objective.SetMinimization()

    # 3a. Demand constraints
    for store_name, demand_amount in demand_nodes.items():
        constraint = solver.RowConstraint(demand_amount, demand_amount, f'demand_{store_name}')
        for factory_name in supply_nodes:
            if (factory_name, store_name) in x:
                constraint.SetCoefficient(x[factory_name, store_name], 1)

    # 3b. Supply constraints
    for factory_name, supply_amount in supply_nodes.items():
        constraint = solver.RowConstraint(0, supply_amount, f'supply_{factory_name}')
        for store_name in demand_nodes:
            if (factory_name, store_name) in x:
                constraint.SetCoefficient(x[factory_name, store_name], 1)

    # 4. Solve
    status = solver.Solve()

    # 5. Output
    if status == pywraplp.Solver.OPTIMAL:
        print(f"Success! Total Cost: ${solver.Objective().Value():.2f}\n")
        for (factory, store) in x:
            if x[factory, store].solution_value() > 0:
                print(f"Ship {x[factory, store].solution_value():.1f} units from {factory} -> {store}")
    else:
        print("No optimal solution found.")


# --- TEST EXAMPLE ---
factories = {'NYC': 100, 'LA': 50}        # Supply
stores = {'Chicago': 80, 'Miami': 50}     # Demand (demand > supply, triggers dummy)
shipping_costs = {
    ('NYC', 'Chicago'): 4, ('NYC', 'Miami'): 10,
    ('LA', 'Chicago'): 7, ('LA', 'Miami'): 5
}

solve_transportation(factories, stores, shipping_costs)

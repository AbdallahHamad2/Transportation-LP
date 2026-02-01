from ortools.linear_solver import pywraplp

def solve_transportation(supply_nodes, demand_nodes, costs, capacities=None):
    """
    supply_nodes: dict {Name: SupplyAmount}
    demand_nodes: dict {Name: DemandAmount}
    costs: dict {(Source, Destination): UnitCost}
    capacities: dict {(Source, Destination): MaxCapacity} (Optional)
    """
    solver = pywraplp.Solver.CreateSolver('GLOP')
    
    # 1. Decision Variables
    x = {}
    for supply, demand in costs:
        cap = capacities.get((supply, demand), solver.infinity()) if capacities else solver.infinity()
        x[supply, demand] = solver.NumVar(0, cap, f'x_{supply}_{demand}')

    # 2. Objective: Minimize total cost
    objective = solver.Objective()
    for supply, demand in costs:
        objective.SetCoefficient(x[supply, demand], costs[supply, demand])
    objective.SetMinimization()

    # 3. Constraints
    # 3a. Demand must be fully satisfied
    for demand, amount in demand_nodes.items():
        constraint = solver.RowConstraint(amount, amount, f'demand_{demand}')
        for supply in supply_nodes:
            if (supply, demand) in x:
                constraint.SetCoefficient(x[supply, demand], 1)

    # 3b. Supply cannot exceed available amount (≤ supply)
    for supply, amount in supply_nodes.items():
        constraint = solver.RowConstraint(0, amount, f'supply_{supply}')
        for demand in demand_nodes:
            if (supply, demand) in x:
                constraint.SetCoefficient(x[supply, demand], 1)

    # 4. Solve
    status = solver.Solve()

    if status == pywraplp.Solver.OPTIMAL:
        print(f"Success! Total Cost: ${solver.Objective().Value():.2f}\n")
        for (s, d) in x:
            if x[s, d].solution_value() > 0:
                print(f"Ship {x[s, d].solution_value():.1f} units from {s} to {d}")
    else:
        print("No optimal solution found.")


# --- EXAMPLE USAGE ---
factories = {'NYC': 100, 'LA': 50}        # Supply
stores = {'Chicago': 80, 'Miami': 40}     # Demand
shipping_costs = {
    ('NYC', 'Chicago'): 4, ('NYC', 'Miami'): 10,
    ('LA', 'Chicago'): 7, ('LA', 'Miami'): 5
}

solve_transportation(factories, stores, shipping_costs)

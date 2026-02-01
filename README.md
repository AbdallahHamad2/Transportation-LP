# Cost-Optimal Transportation Planning via Linear Programming

A professional optimization engine developed in Python using **Google OR-Tools** to solve the classical Transportation Problem. This project focuses on minimizing system-wide logistics costs while managing supply limits, demand requirements, and route capacities.

## 🧮 Mathematical Formulation

The solver addresses a Linear Programming (LP) model defined as follows:

### Objective Function
Minimize the total shipping cost $Z$:
$$\min Z = \sum_{i \in \text{Sources}} \sum_{j \in \text{Destinations}} c_{ij} \cdot x_{ij}$$

### Constraints
1.  **Supply Fulfillment:** The total outflow from any source $i$ cannot exceed its available capacity.
    $$\sum_{j} x_{ij} \leq \text{Supply}_i \quad \forall i \in \text{Sources}$$

2.  **Demand Satisfaction:** The total inflow to any destination $j$ must meet its exact requirement.
    $$\sum_{i} x_{ij} = \text{Demand}_j \quad \forall j \in \text{Destinations}$$

3.  **Boundary Conditions:** Flow must be non-negative and respect edge-level capacity limits.
    $$0 \leq x_{ij} \leq \text{Capacity}_{ij} \quad \forall (i,j) \in \text{Arcs}$$



## Technology Stack
- **Language:** Python 3.x
- **Optimization Engine:** Google OR-Tools (pywraplp)
- **Solver:** GLOP (Google Linear Optimization Package)
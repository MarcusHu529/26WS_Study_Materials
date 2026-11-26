## Problem 1
### a) Representing a solution
Simulated Annealing (SA) works with a candiate solution and repeatedly modifies it.
This can represent the candiate solution: $$s=(v_0,v_1,\ldots,v_k)$$
Representing a solution as a sequence of cells from the starting position to the goal. It makes the complete path explicit and allows individual sectopns to be momdified easily and also makes it straightforward to check whether the path contains obstacles or illegal transitions. Its disadvantage is that modifying the path may requrie updating multiple cells to maintain connectivity.
### b) Initial solution and feasibility
An initial feasible solution can be generated using A*. The resulting path is used as the initial candidate solution for Simulated Annealing. This guarantees that the initial path connects the start and goal without passing through obstacles.
Using A* to generate the initial solution guarantees feasibility. However, if A* already finds an optimal path, Simulated Annealing has no opportunity to improve its objective value. Therefore, generating an initial feasible path using a simpler method, such as a randomized feasible-path construction, may be more appropriate.
### c) Neighborhood of a solution
The neighborhood N(s) consists of candidate paths obtained by applying small modifications to the current path. Possible operations include inserting a valid intermediate cell, removing an unnecessary cell, or replacing a section with another valid route. Every neighboring solution must preserve the start and goal and satisfy the movement constraints.
### d) Evaluation function
The evaluation function g(s) is the path cost, defined as the number of moves from the start to the goal. The objective is to minimize g(s), thereby finding the shortest valid path
### e) SA  vs A*
###### Completeness
- **A star** Complete under standard conditions, such as a finite graph with positive edge costs. It will find a solution if one exists.
- **SA:** Does not generally guarantee finding a solution. It is a stochastic local-search algorithm. It may get stuck exploring unproductive paths or terminate without finding a solution.
###### Optimality
- **A star**: Guarantees an optimal solution when using an admissible heuristic under the standard search conditions.
- **SA:** Does not generally guarantee an optimal solution. It may find a good solution, but it can terminate with a suboptimal one.
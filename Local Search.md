## Recap
### Problem modeling
Before choosing an algorithm, we need to define the problem
1. **Search Space S:**  All possible candidate solutions
2. **Candidate solution:** Possible answer to the problem
3. **Evaluation function:** Measure the quality of a candidate, wether a candidate is valid
4. **Hard constraints:** constraints that must be satisfied
5. **Soft constraints:** constraints that preferably to follow for high quality
6. **Feasible solution:** A candidate solution that satisfy all hard constraints
**Example:**
- **SAT:** Find a Boolean aassignment satisfying a logical formula. With n variables, there are $2^n$ possible assignments.
- **TSP:** Find a tour visiting every city exactly once while minimizing total distance.
### Traditional search algorithms
###### Uniformed search
Algorithms that do not use estimates of the remaining distance to the goal.

| Algorithm | Main Idea                                    |
| --------- | -------------------------------------------- |
| BFS       | Expand shallowest nodes first                |
| DFS       | Explore deeply before backtracking           |
| IDDFS     | Repeated depth-limited DFS                   |
| UCS       | Expand the node with lowest accumulated cost |
###### Informed search
**Heuristic** $$h(n)=\text{estimated remaining cost} $$
**Comparisons:**
$$ \begin{aligned} \text{UCS: }&f(n)=g(n)\\ \text{Greedy: }&f(n)=h(n)\\ \text{A*: }&f(n)=g(n)+h(n) \end{aligned}$$
- g(n): Actual accumulated cost from the starting node to n.
- h(n): Estimated remaining cost to the goal.
- f(n): Evaluation function used to prioritize nodes.
### Dynamic programming
DP solves a problem through solving smaller subproblems.
1. **Optimal substructure:** An optimal solution can be constructed from optimal subproblem solutions.
2. **Overlapping subproblems:** The same subproblems occur repeatedly.
## What is Local Search?
**Difference between traditional search and local search:**
- Traditional search focuses on exploring paths through states to reach a goal.
- Local Search focuses on improving thequality of a candidate solution.
### The central idea
1. Pick a solution from the search space and evaluate its merit. Call it the **current solution**.
2. Apply a transformation to generate a new solution.
3. If the new solution is better, replace the current solution; otherwise discard it.
4. Repeat until no transformation in the given set improves the current solution.
### Three importans terms
#### Current solution 
$$s_c \in S$$
The current candidate solution $s_c$ belongs to the entire search space S
#### Transformation
$$s_{new} = T(s_{current})$$
New solution $s_n$ equal to current solution $s_c$ modified by transformation operation $T(s_c)$
#### Neighborhood
The neighborhood contains the solutions that can be generated from the currrent solution using the permitted transformtions.
For example, if our current tour is:$$A\rightarrow B\rightarrow C\rightarrow D\rightarrow A$$
A transformation might swap the positions of two cities, producing a different tour.
The resulting tour is a neighbor, provided that this transformation is part of our neighborhood definition.
**Important:** Neighborhood is not necessarily every other solution in the search space. It is determined by the transformations we permit.
### Which solution is better?
A evaluation function is needed to determine whether the new solution is better that current solutions
For TSP, suppose:$$ eval(s)=\text{total distance of tour }s $$
Because we want to minimize distance:$$eval(s_n)<eval(s_c)$$
means the new solution is better.
Therefore:$$ s_c\leftarrow s_n $$
Update the current solution to the new one. If the new solution has a greater distance, we discard it.


## Hill Climbing and Local Optima
### What is Hill Climbing?
Hill climbing uses iterative improvement technique.
1. Start with one current solution.
2. Select a neighbor.
3. If the neighbor is better, move to it.
4. Otherwise, test another neighbor.
5. Terminate when no further improvement is possible or time runs out.
Only moving uphill might no lead to the best solution.
### Local optimum vs. Global optimum
###### Local optimum
A solution is locally optimal if no solution in its neighborhood is better. $$ \boxed{eval(s^*)\leq eval(s),\quad \forall s\in N(s^*)} $$
The evaluation of current solution $s^*$ is less than or equal to the evaluation of every neighboring solution eval(s).
###### Global optimum
A solution is globally optimal if no solution other in the search sapce is better:$$ \boxed{eval(s^*)\leq eval(s),\quad \forall s\in S} $$
A global optimum is also a local optimum (assuming its neighborhood is contained in the search space), but a local optimum is not necessarily global.
### Why does Hill Climbing get stuck?
1. It usually terminates at locally optimal solutions.
2. It does not accept intermediate worse solutions.
3. It cannot tell how far the local optimum is from the global optimum.
4. The result depends on the initial configuration
5. In general, it is not possible to provide an upper bound for computation time.
**Plateau**
A plateau is a flat region where neighboring solutions have the same evaluation value. There is no better neighbor, but the current solution might not be globally optimal either, which means Hill Climbing can stop even when it has not found the global optimum.
### Iterated Hill Climber
1. Generate a random initial solution.
2. Run Hill Climbing until reaching a local optimum.
3. Record the result if it is better than the best solution found so far.
4. Restart from another random initial solution.
5. Repeat for a fixed number of attempts
This only increases the chance of finding a better solution, it dose not guarantee finding the global optimum.
## Transformations and neighborhoods
It determines which solutions the algorithm can reach in one step. A poorly designed transformation might make it hard to find good solutions, even if they exist.
- If transformations always return uniformly random solutions, the search becomes essentially enumerative and may revisit previously explored solutions.
- If transformations always return the current solution, the algorithm makes no progress.
## GSAT - Local Search for SAT
1. Generate a random truth assignment.
2. Check whether the formula is satisfied.
3. If not, flip one variable.
4. Select the flip that produces the largest decrease in the number of unsatisfied clauses.
5. Repeat until the formula is satisfied or the maximum number of flips is reached.
**Important:** GSAT evaluates a solution by counting its unsatisfied clauses. Fewer unsatisfied clauses means a better solution.
- It does not necessarily stop when all neighboring solutions are worse.
- It can accept a worsening move by selecting the least bad flip.
- This allows it to move away from a local optimum.
However, GSAT can still get trapped in cycles or fail to find a satisfying assignment within its maximum number of flips.
## 2-opt for TSP
1. Select two edges in the current tour.
2. Remove these edges.
3. Reconnect the tour using two different edges.
4. Evaluate the new tour.
5. Keep it if its total distance is shorter.
2-opt terminates when it has checked the neighborhood and found no improving 2-opt transformation. The resulting tour is called **2-optimal**. This does not guarantee global optimality.
## Simulated Annealing
Simulated Annealing (SA) addresses this problem by allowing the algorithm to occasionally accept worse solutions.
### Core intuition
The key idea is to control the probability of accepting a worse solution using a parameter called **temperature** T.
- **High T:** More likely to accept worse solutions
- **Low T:** Less likely to accept worse solutions
Two phases:

- **Early stage - Exploration:** High temperature allows the algorithm to explore different regions and escape local optima.
- **Later stage - Exploitation**: Temperature decreases, making the algorithm increasingly selective about accepting worse solutions.

Eventually, when temperature approaches zero, behave increasingly like ordinary Hill Climbing.
### Acceptance probability
For a minimization problem: $$ P(\text{accept})= e^{-\frac{\Delta E}{T}}$$
- $\Delta E=E_{\text{new}}-E_{\text{current}}$: increase in cost.
- T: current temperature.
- e: Euler's number, approximately 2.718.

For a fixed worsening cost $\Delta E>0$:
$$\lim_{T\to 0^+}e^{-\Delta E/T}=0$$
This means worsening moves become increasingly unlikely to be accepted.

**Important:**
- If the new solution is better or equal, accept it.
- If it is worse, use the probability above to decide whether to accept it.
SA gradually decreases temperature so that it can explore the search space early and escape local optima, then become increasingly selective later and converge toward a good solution.
### Cooling schedules
###### Geometric cooling
$$T_t=T_0\alpha^t$$
- $T_0$: initial temperature.
- t: iteration or cooling step.
- $\alpha$: cooling factor, usually between 0.8 and 0.99.
###### Linear cooling
$$T_t=T_0-ct$$
- Temperature decreases by a fixed amount c at every step.
- It is simple, but it can cool too quickly at low temperatures.
###### Logarithmic cooling
$$T_t=\frac{T_0}{\ln(1+t)}$$
This schedule has a theoretical global convergence guarantee under the required assumptions, but it is extremely slow in practice.
###### Comparison

| Schedule    | Main characteristic                          |
| ----------- | -------------------------------------------- |
| Geometric   | Common practical choice                      |
| Linear      | Simple, but may cool too quickly             |
| Logarithmic | Theoretical convergence guarantee, very slow |
### Choosing SA parameters
1. **Initial temperature** $T_{\max}$**:** Choose it so that approximately 80% of worsening moves are initially accepted.
2. **Minimum temperature** $T_{\min}$**:** Set it close to zero.
3. **Cooling factor** $\alpha$**:** A common starting value is 0.95. Lower values produce faster, coarser searches.
4. **Inner-loop length:** Determines how many moves are attempted at each temperature.
###### Initia temperature
Formula for estimating initial temperature:$$T_{\max}\approx-\frac{\Delta}{\ln(0.8)}$$
Here, $\Delta$ is the average cost increase observed in a pilot run of worsening moves.
Ordinary Hill Climbing accepts only improving moves. Simulated Annealing can accept both improving and worsening moves.

|Temperature schedule|Likely behavior|
|---|---|
|High initial T + slow cooling|Broad exploration, then gradual exploitation|
|High initial T + fast cooling|Broad initial exploration, but premature exploitation|
|Low initial T|Limited exploration; behaves like Hill Climbing|
## Tabu Search
### Core intuition
Tabu search remembers recent moves or solutions and temporarily forbidding them.
### Tabu List
A Tabu List records recently performed moves, such as the move from A to B, and temporarily forbids repeating them or reversing them. This encourages the algorithm to explore new areas of the search space and helps prevent cycling between previously visited solutions.
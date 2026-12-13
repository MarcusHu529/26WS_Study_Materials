## 1. Tabu Search for Job-Shop Scheduling
### 1. Representation
Represent a candidate solution $x$ as a **tuple of machine permutations**—one job ordering per machine:$$x = (\pi_{M_1}, \pi_{M_2}, \pi_{M_3})$$where each $\pi_{M_k}$ is a permutation of $\{J_1, J_2, J_3\}$ (e.g., $\pi_{M_1} = (J_1, J_2, J_3)$).
- **Design choice & feasibility:** This representation is compact and makes neighbourhood moves (swapping jobs on a machine) straightforward. However, **it does not guarantee feasibility**: combining certain machine orders with the fixed job-precedence rules creates circular dependencies (deadlocks), as we saw when $M_1$ orders $J_2 \to J_1$ and $M_2$ orders $J_1 \to J_2$.
- _(Alternative worth mentioning:)_ An **operation-based representation** (a permutation of the multiset $\{J_1, J_1, J_1, J_2, J_2, J_2, J_3, J_3, J_3\}$, where the $k$-th occurrence of $J_i$ denotes Job $i$'s $k$-th operation) is always feasible, but introduces redundancy (many lists decode to the same schedule).
### 2. Evaluation Function
Given a feasible schedule $x$, compute the earliest start time of each operation as:$$\text{start}(o) = \max\big(\text{finish}(\text{job\_pred}(o)),\; \text{finish}(\text{machine\_pred}(o))\big), \qquad \text{finish}(o) = \text{start}(o) + \text{dur}(o)$$The **makespan** is $C_{\max}(x) = \max_{o} \text{finish}(o)$.
- **Fitting into the maximisation framework:** Standard Tabu Search maximises $eval(x)$. Since we want to minimise $C_{\max}(x)$, define:$$eval(x) = -C_{\max}(x) \quad \text{(or } M - C_{\max}(x) \text{ for a large constant } M\text{)}$$Maximising $-C_{\max}(x)$ is mathematically equivalent to minimising $C_{\max}(x)$.
### 3. Initial Solution & Makespan of the Natural Ordering
- **Generating a feasible starting schedule:** Assign the **same job ordering** (e.g., $(J_1, J_2, J_3)$) to every machine. This is guaranteed to be deadlock-free because all machine-precedence edges go strictly from lower to higher job indices ($J_1 \to J_2 \to J_3$), while job-precedence edges stay within the same job—so no cycle can form.
- **Makespan of $(J_1, J_2, J_3)$ on every machine:**

| **Job** | **Operation** | **Machine** | **Duration** | **Waits for (Job / Machine)**           | **Start** | **Finish** |
| ------- | ------------- | ----------- | ------------ | --------------------------------------- | --------- | ---------- |
| **J1**  | Op 1          | M1          | 3            | — / —                                   | 0         | 3          |
| **J1**  | Op 2          | M2          | 2            | $(J_1, M_1)$ at 3 / —                   | 3         | 5          |
| **J1**  | Op 3          | M3          | 2            | $(J_1, M_2)$ at 5 / —                   | 5         | 7          |
| **J2**  | Op 1          | M2          | 2            | — / $(J_1, M_2)$ at 5                   | 5         | 7          |
| **J2**  | Op 2          | M1          | 3            | $(J_2, M_2)$ at 7 / $(J_1, M_1)$ at 3   | 7         | 10         |
| **J2**  | Op 3          | M3          | 1            | $(J_2, M_1)$ at 10 / $(J_1, M_3)$ at 7  | 10        | 11         |
| **J3**  | Op 1          | M1          | 2            | — / $(J_2, M_1)$ at 10                  | 10        | 12         |
| **J3**  | Op 2          | M3          | 3            | $(J_3, M_1)$ at 12 / $(J_2, M_3)$ at 11 | 12        | 15         |
| **J3**  | Op 3          | M2          | 1            | $(J_3, M_3)$ at 15 / $(J_2, M_2)$ at 7  | 15        | **16**     |
The makespan of the natural ordering is **$C_{\max} = 16$** (so $eval(x) = -16$).
### 4. Neighborhood and Tabu List
- **Neighbourhood move:** Swap two **adjacent** jobs on a single machine $M_k$ (e.g., swapping $(J_1, J_2)$ to $(J_2, J_1)$ on $M_1$). For 3 machines with 3 jobs each, there are $2$ adjacent pairs per machine, giving $3 \times 2 = 6$ neighbours per step. _(Swapping any two jobs on a machine is also valid and gives $3 \times \binom{3}{2} = 9$ neighbours.)_
- **Tabu list:** Store the **move attribute** $(M_k, \{J_i, J_j\})$ (the machine and pair of jobs just swapped), or specifically the reverse swap $(M_k, J_j \to J_i)$ so the algorithm cannot immediately undo the swap.
- **Sensible tabu tenure:** With only 6 adjacent-swap neighbours (or 9 general swaps), the tenure must be small—around **$2$ to $3$ iterations** (consistent with the lecture's $\sqrt{n}$ to $n$ guideline, where $n$ is the number of machines/jobs). If the tenure were too large (e.g., $\ge 6$), almost all moves would be blocked simultaneously.
### 5. Aspiration Criterion
- **Criterion:** Override the tabu status of a neighbour $y$ if it produces a makespan strictly better than the best schedule found so far:$$C_{\max}(y) < C_{\max}(best) \quad \Longleftrightarrow \quad eval(y) > eval(best)$$(Plus **aspiration by default**: if all feasible neighbours are tabu, pick the least-recently-tabu move so the search never stalls.)
- **Concrete example:** Suppose the best makespan found so far is $C_{\max}(best) = 12$. At iteration $t=4$, we swapped $(J_1, J_2)$ on $M_1$, making that swap tabu for 3 iterations. At iteration $t=6$, after changing the order on $M_3$, swapping $(J_1, J_2)$ back on $M_1$ is still tabu, **but** it now yields a schedule with $C_{\max}(y) = 11 < 12$. Because $11 < 12$, the aspiration criterion overrides the tabu restriction and accepts the move.
### 6. Handling Infeasible Neighbors (Deadlocks)
- **Detection:** Model the candidate schedule as a directed graph (disjunctive graph) where nodes are the 9 operations and directed edges represent both job-precedence and machine-order constraints. A schedule is feasible **if and only if** the graph is a DAG (no cycles), which can be checked in $O(V + E)$ time via **topological sort** (Kahn's algorithm or DFS).
- **Handling:** The cleanest approach in Tabu Search is **filtering/discarding**: exclude any neighbour that contains a cycle from the admissible neighbourhood $N^*(x)$ (equivalently, assign it $eval(y) = -\infty$ so it is never selected).
## 2. The 3-iteration SAT trace
### Iteration $t = 7$
**State:** $x = (1, 0, 1, 1, 0, 1)$, $eval(x) = 11$, $M = [1, 5, 4, 3, 2, 6]$, $H = [2, 4, 6, 3, 2, 5]$, $best = 12$.
- **(a) Tabu status** ($7 - M(i) \le 4 \iff M(i) \ge 3$):
    - **Tabu:** $x_2 (7-5=2)$, $x_3 (7-4=3)$, $x_4 (7-3=4)$, $x_6 (7-6=1)$
    - **Non-tabu:** $x_1 (7-1=6)$, $x_5 (7-2=5)$
- **(b) Evaluate non-tabu flips:**
    - Flip $x_1 \to (0, 0, 1, 1, 0, 1)$: loses $C_1 (-3)$ and $C_5 (-1) \implies eval = 7$.
    - Flip $x_5 \to (1, 0, 1, 1, 1, 1)$: all satisfied clauses unchanged $\implies eval = 11$.
    - **No improving non-tabu move** (none $> 11$).
- **(c) Check aspiration criterion** ($eval(x') > best = 12$):
    - Flip $x_2 \to (1, 1, 1, 1, 0, 1)$: satisfies $C_2 (+3)$, falsifies $C_7 (-1) \implies eval = \mathbf{13} > 12$.
    - **Aspiration applies!** (For completeness, the other tabu flips give $x_3: 9$, $x_4: 11$, $x_6: 11$.)
- **(e) Move & Update:**
    - **Move:** Flip $x_2$ (via **aspiration criterion**).
    - $x \leftarrow (1, 1, 1, 1, 0, 1)$, $eval(x) = 13$.
    - $best \leftarrow 13$.
    - $M \leftarrow [1, \mathbf{7}, 4, 3, 2, 6]$; $H \leftarrow [2, \mathbf{5}, 6, 3, 2, 5]$.
    - $t \leftarrow 8$.
### Iteration $t = 8$
**State:** $x = (1, 1, 1, 1, 0, 1)$, $eval(x) = 13$, $M = [1, 7, 4, 3, 2, 6]$, $H = [2, 5, 6, 3, 2, 5]$, $best = 13$.
- **(a) Tabu status** ($8 - M(i) \le 4 \iff M(i) \ge 4$):
    - **Tabu:** $x_2 (8-7=1)$, $x_3 (8-4=4)$, $x_6 (8-6=2)$
    - **Non-tabu:** $x_1 (8-1=7)$, $x_4 (8-3=5)$, $x_5 (8-2=6)$
- **(b) Evaluate non-tabu flips:**
    - Flip $x_1 \to (0, 1, 1, 1, 0, 1)$: loses $C_1 (-3), C_5 (-1)$, gains $C_7 (+1) \implies eval = 10$.
    - Flip $x_4 \to (1, 1, 1, 0, 0, 1)$: loses $C_4 (-2) \implies eval = 11$.
    - Flip $x_5 \to (1, 1, 1, 1, 1, 1)$: no clause changes $\implies eval = 13$.
    - **No improving non-tabu move** (none $> 13$).
- **(c) Check aspiration criterion** ($eval(x') > best = 13$):
    - Flip $x_6 \to (1, 1, 1, 1, 0, 0)$: gains $C_7 (+1)$, $C_6$ stays satisfied via $\neg x_5 \implies eval = \mathbf{14} > 13$.
    - **Aspiration applies!** (Other tabu flips: $x_2: 11$, $x_3: 11$.)
- **(e) Move & Update:**
    - **Move:** Flip $x_6$ (via **aspiration criterion** — reaches the global optimum, all clauses satisfied).
    - $x \leftarrow (1, 1, 1, 1, 0, 0)$, $eval(x) = 14$.
    - $best \leftarrow 14$.
    - $M \leftarrow [1, 7, 4, 3, 2, \mathbf{8}]$; $H \leftarrow [2, 5, 6, 3, 2, \mathbf{6}]$.
    - $t \leftarrow 9$.
### Iteration $t = 9$
**State:** $x = (1, 1, 1, 1, 0, 0)$, $eval(x) = 14$, $M = [1, 7, 4, 3, 2, 8]$, $H = [2, 5, 6, 3, 2, 6]$, $best = 14$.
- **(a) Tabu status** ($9 - M(i) \le 4 \iff M(i) \ge 5$):
    - **Tabu:** $x_2 (9-7=2)$, $x_6 (9-8=1)$
    - **Non-tabu:** $x_1 (9-1=8)$, $x_3 (9-4=5)$, $x_4 (9-3=6)$, $x_5 (9-2=7)$
- **(b) Evaluate non-tabu flips:**
    - Flip $x_1 \to (0, 1, 1, 1, 0, 0)$: loses $C_1 (-3), C_5 (-1) \implies eval = 10$.
    - Flip $x_3 \to (1, 1, 0, 1, 0, 0)$: loses $C_3 (-2) \implies eval = 12$.
    - Flip $x_4 \to (1, 1, 1, 0, 0, 0)$: loses $C_4 (-2) \implies eval = 12$.
    - Flip $x_5 \to (1, 1, 1, 1, 1, 0)$: loses $C_6 (-1) \implies eval = 13$.
    - **All non-tabu flips lead to a worse solution** ($< 14$).
- **(c) Check aspiration criterion** ($eval(x') > best = 14$):
    - **Does not apply** — $14$ is already the maximum possible weight, so no tabu move can exceed $best = 14$.
- **(d) Frequency-based memory** ($eval'(x') = eval(x') - 0.7 \cdot H(i)$):

|**Non-tabu flip**|**eval(x′)**|**H(i)**|**Penalty (0.7⋅H(i))**|**Adjusted Score eval′(x′)**|
|---|---|---|---|---|
|Flip $x_1$|10|2|$1.4$|$8.6$|
|Flip $x_3$|12|6|$4.2$|$7.8$|
|Flip $x_4$|12|3|$2.1$|$9.9$|
|**Flip $x_5$**|**13**|**2**|**$1.4$**|**$11.6$**|

- **(e) Move & Update:**
    - **Move:** Flip $x_5$ (highest adjusted score $11.6$, via **frequency-based diversification**).
    - $x \leftarrow (1, 1, 1, 1, 1, 0)$, $eval(x) = 13$.
    - $best$ remains $14$.
    - $M \leftarrow [1, 7, 4, 3, \mathbf{9}, 8]$; $H \leftarrow [2, 5, 6, 3, \mathbf{3}, 6]$.
    - $t \leftarrow 10$.
## 1. Why Tabu Search?
### 1. Local Search
Suppose we want to maximize an evaluation function:$$\max_{x \in S} eval(x)$$Read this as:
- $x$: a candidate solution.
- $S$: the entire solution space.
- $eval(x)$: the quality or score of solution $x$.
- $\max$: find the solution with the highest score.
Local Search works by repeatedly examining the neighborhood of the current solution.
The neighborhood $N(x)$ is the set of solutions reachable from $x$ through one permitted move.

For example, suppose our current solution is:$$x = (0,1,1)$$If one move means flipping exactly one bit, its neighborhood is:$$N(x)= \begin{cases} (1,1,1)\\ (0,0,1)\\ (0,1,0) \end{cases}$$The algorithm evaluates these neighbors and selects a better one.
**The problem:** What happens when none of the neighbors has a better evaluation? 
- We reach a local optimum.
A local optimum is better than all its immediate neighbors, but it is not necessarily the best solution in the entire search space.
### 2. Simulated Annealing
Instead of always rejecting worse solutions, SA can accept a worse move with a certain probability.

Its temperature $T$ controls this probability:
- High $T$: more exploration; worse moves are more likely to be accepted.
- Low $T$: more exploitation; worse moves become less likely to be accepted.

However, SA does not remember which solutions or moves it has previously explored.
### 3. The idea of Tabu Search
1. Maintain a memory of recently examined solutions or moves.
2. Mark them as _tabu_ (forbidden) for subsequent steps.
3. Force the search to explore other areas of the solution space.
###### This is the fundamental difference:
| Algorithm           | How it escapes local optima                      |
| ------------------- | ------------------------------------------------ |
| Hill Climbing       | Cannot escape without additional mechanisms      |
| Simulated Annealing | Probabilistically accepts worse moves            |
| Tabu Search         | Uses memory to prevent returning to recent moves |
**One important detail**: Tabu Search is deterministic. Given the same starting solution, memory and tie-breaking rules, it follows the same sequence of moves.
## 2. Tabu Search - High-Level Algorithm
The algorithm is:$$\begin{aligned} &\text{init } x;\ best \leftarrow x;\ T \leftarrow \emptyset\\ &\textbf{repeat}\\ &\quad N^*(x)\leftarrow \{y\in N(x)\mid y\notin T\ \text{or aspiration}(y)\}\\ &\quad x\leftarrow \arg\max_{y\in N^*(x)}eval(y)\\ &\quad \textbf{if }eval(x)>eval(best)\textbf{ then}\\ &\qquad best\leftarrow x\\ &\quad \textbf{update }T\\ &\textbf{until halting criterion}\\ &\text{return }best \end{aligned}$$
### 1. Initialization
$$x;\quad best\leftarrow x;\quad T\leftarrow\emptyset$$
#### Three variables:
|Variable|Meaning|
|---|---|
|$x$|Current solution|
|$best$|Best solution found so far|
|$T$|Tabu list (memory), initially empty|
- Notice that `current solution` and `best solution` are different concepts.
- The current solution describes where the algorithm is exploring now.
- The best solution records the highest-quality solution discovered throughout the entire search.
- This distinction is essential because Tabu Search may deliberately move to a worse solution.
### 2. Admissible neighborhood
$$N^*(x)= \{y\in N(x)\mid y\notin T \text{ or aspiration}(y)\}$$
"The admissible neighborhood of x consists of neighbors that are either not tabu or satisfy the aspiration criterion."

**There are two possibilities:**
1. $y\notin T$: The neighbor is not forbidden, so we can consider it.
2. $aspiration(y)$: The neighbor is tabu, but it satisfies a special condition allowing us to override the restriction.
### 3. Best-admissible move
$$x\leftarrow\arg\max_{y\in N^*(x)}eval(y)$$
- $\max$: maximum evaluation value.
- $\arg\max$: the argument (solution) that produces the maximum value.
- $y\in N^*(x)$: consider only admissible neighbors.
#### Example
|Neighbor|Evaluation|Tabu?|
|---|---|---|
|A|90|Yes|
|B|75|No|
|C|60|No|
|D|85|No|
The algorithm selects D, with evaluation 85. It does not select A because A is tabu.
Notice that it doesn't matter whether 85 is worse than the current solution. The algorithm still moves to D.
### 4. Update the best solution
$$\text{if }eval(x)>eval(best)$$
If the newly selected solution is better than the best solution discovered so far, update `best`. Otherwise, preserve the previous best.
### 5. Update the tabu list
After making a move, update the memory:
- Add the newly performed move.
- Expire old tabu entries.
## 3. Energy Landscape - How Tabu Search escapes local optima
Imagine the search has reached a local optimum. There are no improving neighbors, but Tabu Search must still move.
It therefore:
1. Examines the neighborhood.
2. Excludes tabu moves.
3. Selects the best remaining neighbor.
4. Accepts that move even if its evaluation is worse.
This can force the search to move away from its current local optimum.
![[Pasted image 20261209214613.png]]
###### Comparison with Simulated Annealing
- SA escapes *probabilistically via temperature*. 
- Tabu search escapes *deterministically via memory*. 
- *Neither guarantees* the global optimum.

*Tabu Search prioritizes continuing exploration over immediately improving the current solution.*
## 4. Tabu Seach and SAT
### 1. Understanding the SAT problem
SAT stands for Boolean Satisfiability Problem
A SAT problem asks:
*Can we assign TRUE (1) or FALSE (0) to Boolean variables so that all logical clauses become satisfied?*
Suppose 8 variables: $$x=(0,1,1,1,0,0,0,1)$$Each position represents one Boolean variable.
For example:
- $x_1=0$
- $x_2=1$
- $x_3=1$
- $x_4=1$
And so on.
The evaluation function measures how good an assignment is.
In this lecture, it is a weighted sum of satisfied clauses, and we want to maximize it.
The initial assignment has:$$eval(x)=27$$
### 2. Defining the neighborhood
For eight variables, there are eight possible moves.
For example, the current assignment is:$$x=(0,1,1,1,0,0,0,1)$$Flipping the third variable produces:$$x'=(0,1,0,1,0,0,0,1)$$Suppose this gives:$$eval(x')=31$$
This is an improving move.
At this initial stage, Tabu Search behaves just like Hill Climbing: it selects the best neighbor.
But now comes the important difference.
### 3. Recency-based Memory
A memory vector:$$M=(M(1),M(2),\ldots,M(n))$$Each entry records the iteration when its corresponding variable was most recently flipped.$$M(i)=j$$where $j$ is the most recent iteration in which the $i$-th bit was flipped.
Initially:$$M=(0,0,0,0,0,0,0,0)$$
Suppose we flip variable 3 during iteration 1:$$M=(0,0,1,0,0,0,0,0)$$This tells us that variable 3 was most recently flipped at iteration 1.
Notice that **the memory records the action, not the current value of the variable**.
## 5. Tabu Tenure - How long does a move remain forbidden?
**Key idea**: If we permanently forbid every move we have made, eventually the algorithm might run out of available moves. Instead, we only remember recent moves.
### 1. Two interpretations of memory
##### Variant 1: Store the iteration number
$$M(i)=j$$Here, $j$ is the iteration when variable $i$ was last flipped.
To determine whether a move is tabu:$$t-M(i)\leq tenure$$Where:
- $t$: current iteration.
- $M(i)$: last iteration when variable $i$ was flipped.
- $tenure$: number of iterations the move remains forbidden.
If: $$t-M(i)>tenure$$the move is no longer tabu.
##### Variant 2: Store the remaining tabu duration
Instead of storing the iteration number, store how many iterations remain before a move becomes available again.

For example:$$M=(0,0,5,0,0,0,0,0)$$This means variable 3 remains unavailable for five iterations.
At every iteration, all nonzero entries decrease by one.

**Difference**
- The two variants represent the same basic idea, but use different bookkeeping.
- The lecturer notes that *Variant 1 is used in most implementations*.
### 2. The sliding-window interpretation
Suppose the tabu tenure is:$$tenure=4$$This means the four most recent moves are temporarily blocked.

As the algorithm progresses:
- A new move enters the tabu window.
- Older moves remain forbidden.
- The oldest move eventually expires.
- That move becomes available again.
Think of it as a moving window over the search history.

**Why is this useful?**
It prevents the algorithm from immediately reversing recent decisions while still allowing old moves to be reused later.
### 3. Choosing the tenure
|Short tenure|Long tenure|
|---|---|
|Higher cycling risk|Lower cycling risk|
|More local exploration|Broader exploration|
|Stronger exploitation|Weaker exploitation|
$$\sqrt{n}\ \text{to}\ n$$
where $n$ is the problem size.
For TSP, the slides mention that $3n$ has been found empirically effective.
These are practical guidelines, not mathematical guarantees.
## 6. Applying memory to SAT
We will now combine three things:
1. Current solution and its evaluation.
2. Neighborhood generation by flipping one bit.
3. Recency-based memory to determine admissible moves.
*Next Concept*: Sometimes a tabu move should be allowed because it produces an exceptionally good solution.
### 1. Aspiration criterion
A tabu move is allowed if it produces a solution that improves the best solution found so far:$$eval(y) > eval(best)$$
- $y$: the candidate solution reached by the tabu move.
- $best$: the best solution found so far.
- $eval(\cdot)$: the solution's evaluation.
**Example**
Suppose:
- Current best evaluation = 95.
- A tabu move produces a candidate with evaluation 100.
Normally, the move is forbidden. But because $100 > 95$, the aspiration criterion allows it.
**The key distinction**: we do not allow the move merely because it might lead to a good future solution. We allow it because *the candidate solution itself is already better than our best-so-far solution.*

### 2. Long-term memory - frequency-based memory
##### 1. Recency-based vs. frequency-based memory
|                | Recency-based memory $M$       | Frequency-based memory $H$     |
| -------------- | ------------------------------ | ------------------------------ |
| What it stores | When a move was last performed | How often a move was performed |
| Purpose        | Prevent cycling                | Encourage diversification      |
| Time horizon   | Short                          | Longer                         |
For SAT, both memories track variable flips.
##### 2. Frequency-based memory notation
$$H(i)=j$$
"Variable $i$ has been flipped $j$ times within the last $h$ iterations."
Here:
- $H$: frequency memory vector.
- $i$: variable index.
- $j$: number of flips.
- $h$: memory horizon, the number of recent iterations considered.

For example:$$H=(5,7,11,3,9,8,1,6)$$This means variable 3 was flipped 11 times, while variable 7 was flipped only once, within the selected horizon.
**Interpretation:** Variable 3 has been used frequently; variable 7 has been used relatively rarely.
*The underlying principle is:*
- High frequency → apply a larger penalty.
- Low frequency → apply a smaller penalty.
- This encourages the algorithm to explore less frequently used moves.
##### 3. How frequency memory influences move selection
The lecture uses a modified evaluation function:$$eval'(x')=eval(x')-penalty(x')$$The penalty makes frequently used moves less attractive.

#### Example
|Variable flipped|Evaluation|Frequency $H(i)$|
|---|---|---|
|2|30|7|
|3|33|11|
|7|31|1|
Suppose the current solution has $eval(x)=35$. Three admissible moves are available.
The lecture defines the penalty as:$$penalty(x')=0.7H(i)$$
$$eval'(x')=eval(x')-0.7H(i)$$

|Variable|Calculation|Modified evaluation|
|---|---|---|
|2|$30-0.7(7)=30-4.9$|25.1|
|3|$33-0.7(11)=33-7.7$|25.3|
|7|$31-0.7(1)=31-0.7$|**30.3**|
$$\boxed{x'=\text{flip variable 7}}$$
###### Why this matters
Notice the difference between the original and modified evaluations:
- Without frequency penalties, variable 3 would be selected because $33$ is the highest evaluation.
- With frequency penalties, variable 7 is selected because $30.3$ is the highest modified evaluation
This is **diversification**: the algorithm sacrifices some immediate solution quality to encourage exploration of less frequently used moves.
## 7. Tabu Search for the Travelling Salesperson Problem (TSP)
In SAT, a move means flipping one Boolean variable. In TSP, a move means swapping two cities in a tour.
If a TSP has 8 cities, how many possible two-city swaps are there?$$\binom{n}{2}=\frac{n!}{2!(n-2)!}$$In TSP:
- A **solution** is a complete tour (an ordering of cities).
- A **move** is a swap of two cities.
- A **neighbor** is the new tour produced by one swap.
- The neighborhood contains 28 possible swaps when $n=8$.

|Memory|SAT|TSP|
|---|---|---|
|Recency $M$|Last flip iteration for each variable|Last swap iteration for each city pair|
|Frequency $H$|Number of flips per variable|Number of swaps per city pair|
For TSP, the lecture represents these memories using **upper triangular matrices**. This avoids storing both $(i,j)$ and $(j,i)$, since they represent the same swap.
### 1. TSP Memory update
Apply recency and frequency memory to TSP:
- **Recency memory:** records when a particular city pair was last swapped.
- **Frequency memory:** records how often that pair was swapped within the memory horizon.
### 2. A specific TSP implementation
The lecture introduces a particular implementation based on **2-interchange moves** (Knox, 1994).
- A tour is considered tabu if **both added edges of the interchange are on the tabu list**.
- This differs from simply marking the swapped city pair as tabu.
- A 2-interchange removes two edges and adds two new edges. The implementation records the added edges as tabu. A candidate tour is considered tabu when **both of its added edges are on the tabu list**.
**Exact mechanism**
1. Perform a 2-interchange.
2. Add the two newly created edges to the tabu list.
3. Ignore the deleted edges when updating the list.
4. A candidate tour is tabu if **both of its added edges are already on the tabu list**.
The tabu list has a fixed size. When it is full, the oldest entry is replaced.

The lecture also introduces an aspiration list:
- Initially, aspiration values are set to large values.
- A candidate can override its tabu status if both added edges pass the aspiration test.
- The candidate tour's length must be better than both corresponding aspiration values.
## 8. Simulated Annealing vs. Tabu Search
| Dimension        | Simulated Annealing                   | Tabu Search                                          |
| ---------------- | ------------------------------------- | ---------------------------------------------------- |
| Escape mechanism | Probabilistically accepts worse moves | Deterministically accepts worse moves when necessary |
| Determinism      | Stochastic                            | Deterministic                                        |
| Memory           | No explicit search memory             | Tabu list and optional frequency memory              |
| Uphill moves     | Possible at any time                  | Used when no improving admissible move exists        |
Both algorithms:
- Work with complete solutions.
- Can be stopped at any iteration and return a feasible solution.
- Require parameter tuning.
- Do not guarantee finding the global optimum.
#### Computation comparison
|Algorithm|Evaluation calls per iteration|
|---|---|
|SA|$O(1)$|
|Tabu Search|$O(\|N(x)\|)$|
For example, in TSP with 1,000 cities:$$|N(x)|=\binom{1000}{2}=499,500$$Tabu Search may therefore evaluate approximately 500,000 candidate tours in one iteration, while SA evaluates just one.

| Aspect             | Simulated Annealing       | Tabu Search                          |
| ------------------ | ------------------------- | ------------------------------------ |
| Move selection     | Random neighbor           | Best admissible neighbor             |
| Worse moves        | Probabilistically         | When necessary, deterministically    |
| Memory             | No explicit search memory | Tabu list; optional frequency memory |
| Nature             | Stochastic                | Deterministic, given tie-breaking    |
| Cost per iteration | $O(1)$ evaluations        | $O(\|N(x)\|)$ evaluations            |
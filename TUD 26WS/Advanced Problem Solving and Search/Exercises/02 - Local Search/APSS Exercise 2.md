## Problem 1
![[Pasted image 20261122134117.png]]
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
## Problem 2
### 1) GSAT trace
$A_0=(x_1=F,\ x_2=T,\ x_3=F)$
- $C_1=(x_1\lor x_2)=F\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=T \lor F=T$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=F \lor F \lor F=F$
Flip $x_1$
$A_0=(x_1=T,\ x_2=T,\ x_3=F)$
- $C_1=(x_1\lor x_2)=T\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=F \lor F=F$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=T \lor F \lor F=T$
Flip $x_2$
$A_0=(x_1=F,\ x_2=F,\ x_3=F)$
- $C_1=(x_1\lor x_2)=F\lor F=F$ 
- $C_2=(\neg x_1\lor x_3)=T \lor F=T$
- $C_3=(\neg x_2\lor \neg x_3)=T \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=F \lor T \lor F=T$
Flip $x_3$
$A_0=(x_1=F,\ x_2=T,\ x_3=T)$
- $C_1=(x_1\lor x_2)=F\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=T \lor T=T$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor F=F$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=F \lor F \lor T=T$

- Flip $x_1$: 1 unsatisfied clauses
- Flip $x_2$: 1 unsatisfied clauses
- Flip $x_3$: 1 unsatisfied clauses
All three flips produce exactly **one unsatisfied clause**, equal to the current assignment's count.
Therefore, all three are tied as the best available moves. GSAT can choose any of them through its tie-breaking mechanism (for example, randomly).
### 2) Local optimum
If GSAT chooses to flip $x_1$, $C_2$ will become unsatified
**Start from $A_1=(T,T,F)$**
Flip $x_1$
$A_1=(x_1=F,\ x_2=T,\ x_3=F)$
- $C_1=(x_1\lor x_2)=F\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=T \lor F=T$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=F \lor F \lor F=F$
Flip $x_2$
$A_1=(x_1=T,\ x_2=F,\ x_3=F)$
- $C_1=(x_1\lor x_2)=T\lor F=T$ 
- $C_2=(\neg x_1\lor x_3)=F \lor F=F$
- $C_3=(\neg x_2\lor \neg x_3)=T \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=T \lor T \lor F=T$
Flip $x_3$
$A_1=(x_1=T,\ x_2=T,\ x_3=T)$
- $C_1=(x_1\lor x_2)=T\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=F \lor T=T$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor F=F$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=T \lor F \lor T=T$
**Then from $A_2=(T,F,F)$**
Flip $x_1$
$A_2=(x_1=F,\ x_2=F,\ x_3=F)$
- $C_1=(x_1\lor x_2)=F\lor F=F$ 
- $C_2=(\neg x_1\lor x_3)=T \lor F=T$
- $C_3=(\neg x_2\lor \neg x_3)=T \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=F \lor T \lor F=T$
Flip $x_2$
$A_2=(x_1=T,\ x_2=T,\ x_3=F)$
- $C_1=(x_1\lor x_2)=T\lor T=T$ 
- $C_2=(\neg x_1\lor x_3)=F \lor F=F$
- $C_3=(\neg x_2\lor \neg x_3)=F \lor T=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=T \lor F \lor F=T$
Flip $x_3$
$A_2=(x_1=T,\ x_2=F,\ x_3=T)$
- $C_1=(x_1\lor x_2)=T\lor F=T$ 
- $C_2=(\neg x_1\lor x_3)=F \lor T=T$
- $C_3=(\neg x_2\lor \neg x_3)=T \lor F=T$
- $C_4=(x_1\lor \neg x_2 \lor x_{3})=T \lor T \lor T=T$
The assignment $A_3=(T,F,T)$ is a local optimum because no single-variable flip can reduce the number of unsatisfied clauses below zero. It is also a global optimum because all four clauses are satisfied.
### 3) Stochastic acceptance
$$eval(v_c)=107,\qquad eval(v_n)=104,\qquad T=5$$
Here:
- $v_c$: current assignment.
- $v_n$: neighboring assignment.
- $T$: temperature.
- The neighbor has a lower evaluation value, so it is a worse solution.
The random draw is: r=0.61$$ \Delta=eval(v_c)-eval(v_n)=107-104=3$$ $$p=e^{-\Delta/T}=e^{-3/5}=0.54881163609=54.88\%$$
The algorithm has approximately a 54.88% probability of accepting this worsening move.
The acceptance rule is:
- If $r<p$: accept the move.
- If $r\geq p$: reject the move.
$$0.61>0.5488$$
the move is **rejected**.
### 4) Role of temperature
$T=1$
 $$p=e^{-\Delta/T}=e^{-3/1}=0.04978706836=4.98\%$$
 $T=10$
 $$p=e^{-\Delta/T}=e^{-3/1}=0.74081822068=74.08\%$$
 $T=100$
 $$p=e^{-\Delta/T}=e^{-3/1}=0.97044553354=97.04\%$$
 As temperature increases, the algorithm becomes more likely to accept worsening moves.
- **Low temperature:** More selective; mostly accepts improving moves.
- **High temperature:** More exploratory; frequently accepts worsening moves.
- **As temperature approaches infinity:** The probability of accepting a worsening move approaches 1.

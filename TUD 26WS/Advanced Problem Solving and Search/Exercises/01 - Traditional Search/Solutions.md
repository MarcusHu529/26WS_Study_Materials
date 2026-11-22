+# APSS Tutorial 01 — Standard Answers

[[A-Star Search and Dynamic Programming - Tutorial 01.pdf|Tutorial sheet]] · A* search, dynamic programming, and state-space shortest paths.

## Problem 1 — A* Search

### (a) Heuristic

Use Manhattan distance:

$$
h(n)=|x_n-x_G|+|y_n-y_G|.
$$

This is appropriate because movement is only up, down, left, and right. It is admissible because it ignores walls and therefore never overestimates the remaining number of moves.

A* evaluates:

$$
f(n)=g(n)+h(n),
$$

where $g(n)$ is the cost from the start to $n$, $h(n)$ is the estimated remaining cost, and $f(n)$ estimates the total path cost through $n$.

### (b) Explored cells

A* keeps an OPEN set of discovered, unexpanded cells and a CLOSED set of expanded cells. It expands an OPEN cell with the smallest $f$.

The exact explored set depends on tie-breaking and neighbor order. With ties resolved by smaller $h$, and neighbors considered up, right, down, left, the CLOSED cells are:

| Grid row | Explored columns |
| --- | --- |
| 1 | 9–11, 13–16 |
| 2–4 | 9–11, 13 |
| 5 | 9–11, 13 |
| 6 | 4–13 |
| 7–11 | 4 |
| 12 | 1–4 |
| 13–15 | 1 |

Black cells are obstacles. Other traversable cells remain unexplored in this particular run.

### (c) Shortest path and optimality

One shortest path, with 1-indexed $(\text{row},\text{column})$ coordinates, is:

$$
\begin{aligned}
&(15,1)\rightarrow(14,1)\rightarrow(13,1)\rightarrow(12,1)\\
&\rightarrow(12,2)\rightarrow(12,3)\rightarrow(12,4)\\
&\rightarrow(11,4)\rightarrow\cdots\rightarrow(6,4)\\
&\rightarrow(6,5)\rightarrow\cdots\rightarrow(6,13)\\
&\rightarrow(5,13)\rightarrow\cdots\rightarrow(1,13)\\
&\rightarrow(1,14)\rightarrow(1,15)\rightarrow(1,16).
\end{aligned}
$$

Move up in column 1, right to column 4, up to row 6, right to column 13, up to row 1, then right to the cheese.

This path is optimal because all moves have equal positive cost and Manhattan distance is admissible.

### (d) Path length

$$
(16-1)+(15-1)=15+14=\boxed{29\text{ moves}}.
$$

The displayed path achieves this lower bound, so it is shortest.

## Problem 2 — Dynamic Programming: Coin Change

Given:

$$
C=\{1,4,6\},\qquad n=8.
$$

### (a) Algorithm

Define:

$$
dp[x]=\text{minimum number of coins required to make amount }x.
$$

Base case:

$$
dp[0]=0.
$$

Recurrence:

$$
\boxed{
dp[x]=1+\min_{\substack{c\in C\\c\le x}}dp[x-c]
}
$$

Assume the final coin has denomination $c$. Then make the remaining amount $x-c$ optimally, and add one coin.

Algorithm:

    dp[0] = 0
    for x = 1 to n:
        dp[x] = infinity
        for each coin c in C:
            if c <= x:
                dp[x] = min(dp[x], dp[x - c] + 1)
    return dp[n]

Store the coin that obtains the minimum if reconstruction is required. If no denomination can be used, the amount remains impossible with value infinity.

### (b) Full table and reconstruction

| Amount $x$ | Valid comparison | $dp[x]$ |
| --- | --- | --- |
| $0$ | Base case | $0$ |
| $1$ | $dp[0]+1$ | $1$ |
| $2$ | $dp[1]+1$ | $2$ |
| $3$ | $dp[2]+1$ | $3$ |
| $4$ | $\min(dp[3]+1,dp[0]+1)$ | $1$ |
| $5$ | $\min(dp[4]+1,dp[1]+1)$ | $2$ |
| $6$ | $\min(dp[5]+1,dp[2]+1,dp[0]+1)$ | $1$ |
| $7$ | $\min(dp[6]+1,dp[3]+1,dp[1]+1)$ | $2$ |
| $8$ | $\min(dp[7]+1,dp[4]+1,dp[2]+1)$ | $2$ |

$$
\boxed{dp=[0,1,2,3,1,2,1,2,2]},\qquad \boxed{dp[8]=2}.
$$

Reconstruction:

$$
dp[8]=dp[4]+1,\qquad dp[4]=dp[0]+1,
$$

so:

$$
\boxed{8=4+4}.
$$

The solution uses two coins.

### (c) Complexity

Let $m=|C|$ be the number of denominations:

$$
\boxed{\text{Time}=O(nm)},\qquad
\boxed{\text{Space}=O(n)}.
$$

Storing predecessor coins for reconstruction remains $O(n)$.

### (d) Greedy comparison

Greedy takes the largest coin no larger than the remaining amount:

$$
8=6+1+1,
$$

which uses three coins. DP returns:

$$
8=4+4,
$$

which uses two.

| Algorithm | Coins | Number of coins |
| --- | --- | --- |
| Greedy | $6+1+1$ | $3$ |
| Dynamic programming | $4+4$ | $2$ |

Greedy makes a local choice and is not guaranteed to be globally optimal for arbitrary denominations. DP compares all valid predecessor states and guarantees the minimum.

## Problem 3 — Bridge-Crossing Problem

| Person | Crossing time |
| --- | --- |
| A | $1$ minute |
| B | $2$ minutes |
| C | $5$ minutes |
| D | $10$ minutes |

At most two people cross with the torch; a pair crosses at the slower person's speed.

### State-space shortest-path algorithm

Represent a state as:

$$
v=(S,t),
$$

where $S\subseteq\{A,B,C,D\}$ is the set of people on the destination side and $t$ is the torch location.

$$
v_{\text{start}}=(\varnothing,\text{Start}),
\qquad
v_{\text{goal}}=(\{A,B,C,D\},\text{Destination}).
$$

There are $2^4=16$ distributions of people and two torch locations:

$$
\boxed{2\cdot2^4=32\text{ states}}.
$$

A crossing group $G$ has cost:

$$
w(G)=\max_{p\in G}t_p.
$$

If the torch is at Start, select $G\subseteq P\setminus S$ with $1\le|G|\le2$ and move to $(S\cup G,\text{Destination})$. If it is at Destination, select $G\subseteq S$ with $1\le|G|\le2$ and move to $(S\setminus G,\text{Start})$.

The state graph has cycles, so use Dijkstra's algorithm. Initialize:

$$
D[v_{\text{start}}]=0
$$

and all other distances to infinity. For every legal transition $u\rightarrow v$, relax:

$$
\boxed{D[v]\leftarrow\min(D[v],D[u]+w(u,v))}.
$$

### Optimal sequence

| Step | Action | Cost | Total |
| --- | --- | --- | --- |
| 1 | A and B cross | $2$ | $2$ |
| 2 | A returns | $1$ | $3$ |
| 3 | C and D cross | $10$ | $13$ |
| 4 | B returns | $2$ | $15$ |
| 5 | A and B cross | $2$ | $17$ |

$$
\boxed{2+1+10+2+2=17\text{ minutes}}.
$$

### Why DP compares routes

The optimal-path trace does not show every comparison that establishes optimality. The algorithm compares and retains only the cheapest route to each complete state.

For example, the state:

$$
v=(\{A,B\},\text{Destination})
$$

is reached directly by $AB\rightarrow$ at cost $2$, or by:

$$
A\rightarrow,\quad A\leftarrow,\quad AB\rightarrow
$$

at cost:

$$
1+1+2=4.
$$

Therefore:

$$
D[v]=\min(2,4)=2.
$$

The $4$-minute route is discarded. Both routes leave the same people on both sides and the torch in the same place, so their possible future actions and costs are identical.

More generally, if routes reach the same state at costs $12$ and $9$, every continuation of cost $c$ gives:

$$
12+c>9+c.
$$

Keep the $9$-minute route. This is the principle of optimality: a state must contain every fact that determines future legal actions and costs.

### Complexity

For $N$ people:

$$
V=2^{N+1}=O(2^N),
\qquad
E=O(2^N N^2).
$$

Dijkstra with a binary heap takes:

$$
\boxed{O((V+E)\log V)=O(2^N N^3)}
$$

time. Its space is $O(V+E)$ if every edge is stored; generate transitions on demand to avoid storing the full edge set.

## Key ideas for revision

| Concept | What to remember |
| --- | --- |
| A* | Expand the state with smallest $f(n)=g(n)+h(n)$. |
| Admissible heuristic | Never overestimates the optimal remaining cost. |
| Manhattan distance | Suitable for a four-direction grid. |
| DP state | Contains information needed for all future decisions. |
| DP recurrence | Compares valid choices and stores the best result. |
| Greedy | A locally optimal choice need not be globally optimal. |
| Principle of optimality | Discard a more expensive route to the same complete state. |
| State graph | Represents legal configurations and transitions. |
| Dijkstra | Finds shortest paths with nonnegative edge costs. |

**Important distinction:** Coin change has a natural increasing order because $dp[x]$ depends only on smaller amounts. Bridge crossing has cycles, so it needs a state-space shortest-path method such as Dijkstra, not one left-to-right DP table.

## Sources

- [APSS Study conversation](chatgpt-conversation://6ade5e8f-395c-83eb-a308-d21a1a4a1cc9): standard answers, bridge-state comparison, and the explanation of dominated routes.
- [[A-Star Search and Dynamic Programming - Tutorial 01.pdf|Tutorial 01]].


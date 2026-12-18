## 1. Graph Decompositions, Multicuts & the Minimum Cost Multicut Problem
### 1. Intuition & Motivation
In the previous lecture, *pixel classification* assigned a class label to each pixel independently or with spatial smoothness. Why isn't that enough for every vision task?

Consider segmenting individual neurons in a 3D electron microscopy volume image ($\sim 32\text{ nm/voxel}$, Slide 3). Every neuron looks the same on the inside (identical grayscale texture), and there are hundreds of them touching each other—so components are *indistinguishable by appearance*. You cannot assign a fixed class like "Neuron #47" to a pixel based on its appearance. Instead, you need to decide for *pairs of neighboring pixels* whether they belong to the *same* component or *distinct* components.
- _Watch out:_ Pure image segmentation has **no class labels**. It only decides "same vs. distinct component," not "what object is this." Even a perfect `neuron` vs. `background` classifier merges touching neurons into one blob, and the number of neurons varies per image.

To model this mathematically, we represent the image as a *pixel grid graph* $G = (V, E)$, *where nodes $V$ are pixels and edges $E$ connect adjacent pixels.* Cutting an edge means "these two pixels belong to different components." However, we cannot cut edges arbitrarily: if you trace a closed loop (a **cycle**) of pixels and cross a boundary _once_ into a different component, you _must_ cross a boundary at least one more time to get back to the component where you started.
### 2. Formal Definitions
Let $G = (V, E)$ be any undirected graph.
- **Component (Cluster):** A subgraph $G' = (V', E')$ of $G$ is called a **component** of $G$ iff $G'$ is non-empty, **node-induced** (i.e., $E' = E \cap \binom{V'}{2}$), and connected. _(Plain words: once you pick $V'$, you **must** keep every original edge with both endpoints in $V'$. You cannot drop an edge between two nodes in the same component.)_
- **Decomposition (Clustering):** A partition $\Pi$ of the node set $V$ is called a **decomposition** of $G$ iff for every $U \in \Pi$, the induced subgraph $\left(U, E \cap \binom{U}{2}\right)$ is connected (and thus a component of $G$). Let $D_G$ denote the set of all decompositions of $G$.
	- _Watch out:_ "Connected" means a **path** exists inside $U$ (not necessarily a direct edge). For example, in `A — B — C`, `{{A, C}, {B}}` is invalid because `{A, C}` is disconnected. Also, $\Pi$ is **one** decomposition; $|\Pi|$ is its number of **components** (not "number of decompositions").
- **Multicut:** A subset $M \subseteq E$ of edges is called a **multicut** of $G$ iff for every cycle $C \subseteq E$ of $G$:$$\vert{}C \cap M\vert{} \neq 1$$
	- Let $M_G$ denote the set of all multicuts of $G$.
	- _Watch out:_ $|C \cap M|$ does **not** need to be even. With 3+ components, a cycle can cross 3 boundaries (e.g., `{{A}, {B}, {C, D}}` cuts 3 edges of a square). Even-only holds when there are at most 2 components.
- **Bijection Lemma:** For any decomposition $\Pi \in D_G$, the set of edges straddling distinct components is a multicut of $G$ (said to be _induced_ by $\Pi$). The map from decompositions to induced multicuts is a **bijection** from $D_G$ to $M_G$. _(Unlike node labels, multicuts avoid label-swapping symmetry: swapping "group 1" and "group 2" yields the exact same $M$.)_

To turn this into an optimization problem, we encode any multicut as a binary edge vector:
- **Characteristic Function (Slide 9, Eq. 2):** For any decomposition $\Pi$ of $G$, let $y^\Pi \in \{0,1\}^E$ be the characteristic function of the multicut induced by $\Pi$, defined by:$$\forall e \in E: \quad y_e^\Pi = 0 \iff \exists U \in \Pi : e \subseteq U \tag{2}$$
    Equivalently, $y_e = 1$ means edge $e = \{u, v\}$ is **cut** ($u$ and $v$ are in distinct components), and $y_e = 0$ means $e$ is **not cut** ($u$ and $v$ are in the same component).
- **Cycle Inequalities Lemma (Slide 8, Eq. 1):** For any $y \in \{0,1\}^E$, the edge set $y^{-1}(1) = \{e \in E \mid y_e = 1\}$ is a multicut of $G$ **iff**:$$\forall (V_C, E_C) \in \text{cycles}(G) \; \forall e \in E_C: \quad y_e \le \sum_{f \in E_C \setminus \{e\}} y_f \tag{1}$$
    Let $Y_G \subseteq \{0,1\}^E$ denote the set of all $y$ satisfying Eq. (1).
- **Minimum Cost Multicut Problem (Slide 8):** Given a graph $G = (V, E)$ and edge costs $c \in \mathbb{R}^E$ (positive **or** negative), solve:$$\min_{y \in Y_G} \underbrace{\sum_{e \in E} c_e y_e}_{=: \varphi(y)} \quad \text{subject to Eq. (1)}$$_(Note: $c_e$ is paid iff the incident pixels $v, w$ of $e = \{v, w\}$ are put in distinct components. These costs can be learned from data, e.g., $c_e = -f_\theta(x_e)$ or $c_e = -\langle \theta, x_e \rangle$.)_
### 3. Symbol & Mechanism Breakdown
- **$\binom{V'}{2}$:** Prof. Andres's notation for the set of all 2-element subsets of $V'$. Intersecting it with $E$ means "keep every edge from $G$ whose _both_ endpoints lie in $V'$."

- **Why does Eq. (1) enforce $\vert{}C \cap M\vert{} \neq 1$?**
    Read Eq. (1) aloud: _"For every cycle $(V_C, E_C)$ in $G$ and every edge $e$ in that cycle, the binary decision $y_e$ must be less than or equal to the sum of the binary decisions $y_f$ over all other edges $f$ in the cycle."_
    - If $y_e = 0$: the inequality $0 \le \sum_{f \in E_C \setminus \{e\}} y_f$ is automatically satisfied because $y_f \in \{0,1\}$.
    - If $y_e = 1$: the inequality forces $\sum_{f \in E_C \setminus \{e\}} y_f \ge 1$, meaning **at least one other edge** $f$ in the same cycle must also be cut ($y_f = 1$).
    - Thus, it is impossible for a cycle to have _precisely one_ cut edge ($\vert{}E_C \cap y^{-1}(1)\vert{}$ can be $0, 2, 3, \dots$, never $1$).
    - _Watch out:_ A cycle of $k$ edges generates **$k$ separate inequalities** (one per edge $e$ on the left). Each inequality only blocks the *one* bad case where $e$ is the sole cut edge in that cycle. We use $\le$ instead of $\neq$ because ILPs only allow linear $\le, \ge, =$ constraints.
- **Golden Rule for Total Cost $\varphi(y)$:**
    - **Only sum cut (dotted) edges ($y_e = 1$).** Never add uncut (solid) edges ($y_e = 0$).
    - Merging everything into 1 giant component ($y = \mathbf{0}$) is a valid multicut and **always** has total cost $\varphi(\mathbf{0}) = 0$.
    - _Notation:_ $y$ is a **binary vector**, not a cost; $\varphi(y)$ is the scalar cost.
- **Sign Convention of $c_e \in \mathbb{R}$:**
    - Unlike smoothness weights $c'_{\{v,w\}} \ge 0$ in pixel classification, multicut edge costs **must allow both signs**:
        - $c_e < 0$: **reward** for cutting $e$ (encourages separating the two pixels, e.g., strong evidence of a cell membrane between them).
        - $c_e > 0$: **penalty** for cutting $e$ (encourages keeping the two pixels in the same component).
    - _Extreme cases (connected graph with $n$ nodes):_ If all $c_e > 0$, $y^* = \mathbf{0}$ (1 component, $\varphi = 0$). If all $c_e < 0$, $y^* = \mathbf{1}$ ($n$ singleton components).
### 4. Concrete Numerical Example
Look at the $4 \times 5$ pixel grid in Slide 5:
- Almost every edge has cost $c_e = +2$ (strong preference to stay together).
- Along the middle horizontal cut (5 vertical edges separating the top two rows from the bottom two rows), four edges have cost $c_e = -1$ (green, wanting to be cut), and one edge in the 4th column has cost $c_e = +2$ (red, noisy/missing membrane evidence).

Let's compare three candidate solutions:
1. **Cut nothing ($y = 0$):** Valid multicut (1 component). Total cost $\varphi(y) = 0$.
2. **Cut _only_ the four $-1$ edges:** Naive cost would be $-4$, **but this is infeasible!** Consider the 4-edge cycle containing the 3rd-column $-1$ edge and the 4th-column $+2$ edge: only 1 edge in that cycle would be cut, violating Eq. (1) ($1 \not\le 0$).
3. **Cut the entire middle row (the four $-1$ edges _plus_ the one $+2$ edge):** Valid multicut (2 components: top half and bottom half). Total cost:$$\varphi(y) = (-1) + (-1) + (-1) + (+2) + (-1) = -2 < 0$$Because $-2 < 0$, the optimal solution bridges the noisy $+2$ gap to cleanly separate the top and bottom components.
- _Quick variations:_ If the noisy edge is **$+5$**, cutting all 5 costs $+1 > 0$ (and detouring costs even more), so $y^* = \mathbf{0}$ ($\varphi = 0$) wins. If it is **$+4$**, both solutions cost $0$, so the optimum is not unique.
## 2: Local Search — Greedy Joining & Greedy Moving (Slides 6, 10–15)
### 1. Intuition & Motivation
In the previous lecture, binary smooth pixel classification reduced to Minimum $st$-Cut and could be solved **exactly** in polynomial time via Max-Flow. By contrast, the **Minimum Cost Multicut Problem** is **NP-hard** in general, and a pixel grid graph has exponentially many cycle inequalities (Eq. 1).

To find good feasible solutions efficiently, we use **local search** directly in the space of valid decompositions $D_G$ (by the Bijection Lemma, every $\Pi \in D_G$ satisfies Eq. 1 automatically, so we never need to check it). _Note: local search is fast, but does **not** guarantee the global optimum._ The lecture introduces two complementary moves:
1. **Greedy Joining:** Start with every pixel in its own singleton component and repeatedly **merge** the best pair of neighboring components.
2. **Greedy Moving:** Starting from a decomposition (e.g., where greedy joining got stuck), repeatedly **move** individual nodes across component boundaries to refine the shapes.
### 2. Greedy Joining
**Formal Definitions:** Let $G = (V, E)$ be any graph.
- Two disjoint node subsets $B, C \subseteq V$ are **neighboring** in $G$ iff there exist $b \in B$ and $c \in C$ such that $\{b, c\} \in E$.
- For any decomposition $\Pi$ of $G$, the set of all neighboring pairs of components is:$$\mathcal{E}_\Pi = \left\{\{B, C\} \in \binom{\Pi}{2} \;\middle\vert{}\; \exists b \in B \; \exists c \in C : \{b, c\} \in E\right\} \tag{3}$$
- For any $\{B, C\} \in \mathcal{E}_\Pi$, the decomposition obtained by **joining** $B$ and $C$ is:$$\text{join}_{BC}[\Pi] = (\Pi \setminus \{B, C\}) \cup \{B \cup C\} \tag{4}$$
**Algorithm:**

```
Π' = greedy-joining(Π)
    choose {B, C} ∈ argmin_{{B', C'} ∈ E_Π}  φ(y^{join_{B'C'}[Π]}) - φ(y^Π)
    if φ(y^{join_{BC}[Π]}) - φ(y^Π) < 0
        Π' := greedy-joining(join_{BC}[Π])
    else
        Π' := Π
```
##### Mechanism & Limitation
- **Why neighboring (!) components only?** Joining **never adds new edges** to $G$. If $B$ and $C$ have no edge between them, $B \cup C$ is disconnected (e.g., joining `{A}` and `{C}` in `A — B — C` gives `{{A, C}, {B}}`), so $\text{join}_{BC}[\Pi]$ is **not** a valid decomposition in $D_G$.
- **Package deal _(Watch out!)_:** Joining $B$ and $C$ turns **all** edges between them uncut at the same time. You cannot pick one edge and leave another cut (that would violate a cycle inequality).
- **Total cost $\varphi$ vs. cost change $\Delta \varphi$ _(Watch out!)_:**$$\Delta \varphi_{BC} = \varphi(y^{\text{join}_{BC}[\Pi]}) - \varphi(y^\Pi) = -\sum_{\substack{e = \{b,c\} \in E \\ b \in B,\; c \in C}} c_e$$
	- $\Delta \varphi$ is the **change** from the _current_ $\Pi$. Never re-count edges already merged inside $B$ or $C$.
	- _Safest check:_ Compute $\varphi_{\text{new}}$ and $\varphi_{\text{old}}$ by summing **only cut (dotted) edges**, then subtract ($\varphi_{\text{new}} - \varphi_{\text{old}}$).
- **Initialization & termination:** Because components only grow and $\vert{}\Pi\vert{}$ drops by $1$ at every step, we typically initialize with the finest decomposition $\Pi_0 = \{\{v\} \mid v \in V\}$ ($n$ components). It runs **at most $n - 1$ steps** (not $n$!) and always terminates. If all $c_e \le 0$, it stops immediately at $\Pi_0$.
- **Limitation:** Greedy joining can never undo a merge—if an early merge puts a pixel into the wrong component, greedy joining has no way to split it back out.
### 3. Greedy Moving
To refine boundaries after greedy joining terminates, we consider moving a single node $a$ from its current component $U_a$ to a neighboring component $U$—or into a brand-new singleton component ($U = \emptyset$).

**Topological Subtlety (Slide 6, Sources 28–30):** What happens if removing node $a$ from its current component $U_a$ breaks $U_a \setminus \{a\}$ into two or more disconnected pieces (i.e., $a$ is a **cut node** / articulation point of $U_a$)? To ensure the result is still a valid decomposition in $D_G$, those disconnected pieces must become separate components.

**Formal Definitions:**
- **Coarsest Decomposition:** A decomposition $\Pi$ of $G$ is called **coarsest** iff for every $U \in \Pi$, the induced component $(U, E \cap \binom{U}{2})$ is maximal.
- **Uniqueness Lemma:** For any graph $G$, the coarsest decomposition is unique; we denote it by $\Pi_G^*$. _(Intuitively, $\Pi_G^*$ is just the set of connected components of $G$.)_
- For any decomposition $\Pi$ of $G$ and any node $a \in V$, let $U_a \in \Pi$ be the unique component containing $a$, and define:$$\mathcal{N}_a = \{\emptyset\} \cup \{W \in \Pi \mid a \notin W \wedge \exists w \in W : \{a, w\} \in E\} \tag{5}$$$$G_a = \left(U_a \setminus \{a\},\; E \cap \binom{U_a \setminus \{a\}}{2}\right) \tag{6}$$
- For any target $U \in \mathcal{N}_a$, the decomposition obtained by **moving** $a$ to $U$ is:$$\text{move}_{aU}[\Pi] = (\Pi \setminus \{U_a, U\}) \cup \{U \cup \{a\}\} \cup \Pi_{G_a}^* \tag{7}$$
**Algorithm (Slide 15):**
```
Π' = greedy-moving(Π)
    choose (a, U) ∈ argmin_{a' ∈ A, U' ∈ N_{a'}}  φ(y^{move_{a'U'}[Π]}) - φ(y^Π)
    if φ(y^{move_{aU}[Π]}) - φ(y^Π) < 0
        Π' := greedy-moving(move_{aU}[Π])
    else
        Π' := Π
```
##### Symbol Breakdown of Eq. (7)
- **Plain analogy ("folder of boxes"):** Think of $\Pi$ as a folder and each component as a box. $\mathcal{N}_a$ holds **existing boxes** $W \in \Pi$ (not raw nodes inside $U_a$!) plus the empty box $\emptyset$.
	- _Watch out ($\emptyset$ vs. $\{\emptyset\}$):_ $\emptyset$ is an empty folder (0 boxes). $\{\emptyset\}$ is a folder containing 1 empty box. Example: for $\Pi = \{\{A, B, C\}, \{D\}\}$ on a $2 \times 2$ square, $\mathcal{N}_C = \{\emptyset, \{D\}\}$ (not $\{\{\emptyset\}, \{D\}\}$), and $\mathcal{N}_B = \{\emptyset\}$.
- $\Pi \setminus \{U_a, U\}$: Remove both the old source component $U_a$ and the old target component $U$ (note: if $U = \emptyset$, $\emptyset \notin \Pi$, so only $U_a$ is removed).
- $\cup \{U \cup \{a\}\}$: Insert the updated target component containing $a$ (if $U = \emptyset$, this creates a new singleton component $\{a\}$).
- $\cup \Pi_{G_a}^*$: Replace the leftover nodes $U_a \setminus \{a\}$ with the connected components of their induced subgraph $G_a$.
    - Normal move ($a$ is not a cut node, $\vert{}U_a\vert{} > 1$, $U \neq \emptyset$): $\vert{}\Pi\vert{}$ stays the **same**.
    - If $U_a = \{a\}$ (last node leaves), $G_a$ is empty, so $\Pi_{G_a}^* = \emptyset$ and $\vert{}\Pi\vert{}$ **decreases** by $1$.
    - If $a$ is a cut node of $U_a$ (or if $U = \emptyset$ and $\vert{}U_a\vert{} > 1$), $\vert{}\Pi\vert{}$ **increases**.
## 3: Escaping Local Optima — The Kernighan–Lin Technique 
### 1. Intuition & Motivation
Both `greedy-joining` and `greedy-moving` stop immediately as soon as no single step strictly lowers $\varphi(y)$. This gets trapped in **sub-optimal fixed points** (local minima)—just like naïve local search in pixel classification got trapped when flipping two coupled pixels one by one temporarily increased the cost.

The **Kernighan–Lin (1970)** technique generalizes greedy moving to escape such traps:
- Instead of stopping when the best available move increases cost ($\delta > 0$), we **tentatively execute** the best move anyway and keep building a sequence of moves (moving each node in $A$ at most once).
- After building the full sequence, we look back at the cumulative cost changes and permanently apply only the **best prefix** of $\hat{t}$ moves—if that prefix achieves a net cost reduction.
### 2. Concrete Numerical Example
Consider a graph with two components $B = \{b_1, b_2, b_3\}$ and $C = \{c_1, c_2\}$ and edge costs:
- Internal bond: $c_{\{b_1, b_2\}} = +5$ (strong preference for $b_1, b_2$ to stay together).
- Attraction to $C$: $c_{\{b_1, c_1\}} = +3$, $c_{\{b_2, c_2\}} = +3$.
- Repulsion from $b_3$: $c_{\{b_1, b_3\}} = -1$, $c_{\{b_2, b_3\}} = -1$, and $c_{\{b_3, c_1\}} = -10$.

Initial cut edges are $\{b_1, c_1\}, \{b_2, c_2\}, \{b_3, c_1\}$, giving initial cost $\varphi = 3 + 3 - 10 = -4$.
- **Why `greedy-joining` is stuck:** Joining $B$ and $C$ gives $\Delta_{BC} = -(3 + 3 - 10) = +4 > 0$ (rejected).
- **Why `greedy-moving` is stuck:** Moving $b_1$ alone to $C$ cuts $\{b_1, b_2\}$ ($+5$) and $\{b_1, b_3\}$ ($-1$), and uncuts $\{b_1, c_1\}$ ($-3$), so $\delta_1 = +5 - 1 - 3 = +1 > 0$. By symmetry, moving $b_2$ alone also gives $+1 > 0$.
- **How Kernighan–Lin escapes:**
    1. **Move 1 ($t=0$):** Tentatively move $b_1 \to C$. Cost rises by $\delta_1 = +1$ (total cost $-3$). Lock $b_1$ so it cannot move back.
    2. **Move 2 ($t=1$):** Now that $b_1$ is in $C$, moving $b_2 \to C$ uncuts $\{b_1, b_2\}$ ($-5$) and $\{b_2, c_2\}$ ($-3$), and cuts $\{b_2, b_3\}$ ($-1$). Cost drops by $\delta_2 = -5 - 3 - 1 = -9$ (total cost $-12$).
    3. **Select prefix:** Cumulative change after $2$ moves is $\delta_1 + \delta_2 = +1 + (-9) = -8 < 0$. KL accepts the first $\hat{t} = 2$ moves and escapes the local minimum.
### 3. Formal Algorithm

```
Π' = greedy-moving-kl(Π)
    Π_0 := Π
    δ_0 := 0
    A_0 := A
    t   := 0
    repeat
        choose (a_t, U_t) ∈ argmin_{a ∈ A_t, U ∈ N_a}                                                φ(y^{move_{aU}[Π_t]}) -   φ(y^{Π_t})   (build sequence of moves)
        
        Π_{t+1} := move_{a_t U_t}[Π_t]
        δ_{t+1} := φ(y^{Π_{t+1}}) - φ(y^{Π_t})
        A_{t+1} := A_t \ {a_t}                                                              (move a_t only once)
        t := t + 1
    until A_t = ∅

    t̂ := min argmin_{t' ∈ {0, ..., |A|}}  ∑_{τ=0}^{t'} δ_τ     (choose sub-sequence)
    
    if ∑_{τ=0}^{t̂} δ_τ < 0
        Π' := greedy-moving-kl(Π_{t̂})                                                       (recurse)
    else
        Π' := Π                                                                             (terminate)
```
_(Note: Slide 17 writes $\min \arg\min$ deliberately. $\arg\min$ returns the **set** of indices $t'$ tied for the minimum cumulative sum; $\min$ picks the **smallest** index among ties to break ties deterministically.)_
### 4. Symbol & Mechanism Breakdown
- **$A_t$ (Remaining movable nodes):** Initially $A_0 = A$ (the set of candidate nodes, e.g., $V$ or the boundary nodes of a pair of neighboring components as in Slide 6). At each step we remove $a_t$ ($A_{t+1} = A_t \setminus \{a_t\}$) so every node is moved **at most once** per inner pass.
	- _Why lock?_ Without locking, after an uphill move ($\delta_1 = +1$), the algorithm could immediately move $a_t$ right back ($\delta_2 = -1$), causing an **infinite loop**. Locking also guarantees each inner pass finishes in $|A|$ steps.
- **$\delta_{t+1} = \varphi(y^{\Pi_{t+1}}) - \varphi(y^{\Pi_t})$:** The incremental cost change of the $(t+1)$-th move. Unlike plain `greedy-moving`, $\delta_{t+1}$ is **allowed to be positive or zero** (there is no `if < 0` check inside the `repeat` loop).
- **$\sum_{\tau=0}^{t'} \delta_\tau$ (Telescoping cumulative change):** Notice that by telescoping,
$$\sum_{\tau=0}^{t'} \delta_\tau = \varphi(y^{\Pi_{t'}}) - \varphi(y^{\Pi_0})$$
    which is simply the net change in objective from the starting decomposition $\Pi_0 = \Pi$ to $\Pi_{t'}$
- **Outer recursion & termination:**
	- If the best prefix $\hat{t}$ has cumulative sum **$< 0$**, KL **recurses** on $\Pi_{\hat{t}}$ (it does _not_ terminate yet!) with all nodes unlocked again ($A_0 := A$).
	- If the best cumulative sum is **$\ge 0$** (e.g., $\hat{t} = 0$), KL terminates and returns the **original decomposition $\Pi$** (not the number $0$).
	- Because $D_G$ is finite and every recursive call strictly decreases $\varphi$, KL is **guaranteed to terminate**.
	- _Optimality vs. speed:_ KL is **still a heuristic**—it does **not** guarantee the global optimum (e.g., escaping might require moving the same node twice in one pass). Compared to exact ILP, its main advantage is **speed and scalability**.
## 4: Semantic Image Segmentation — Joint Graph Decomposition & Node Labeling
### 1. Intuition & Motivation
We now have two separate models from CV1, and each has a blind spot:
- **Pixel Classification** assigns a class label to each pixel, but has **no way to separate neighboring pixels of the same class into distinct instances** (e.g., two pedestrians standing right next to each other in a street scene both get the label `pedestrian` and blur into one blob).
- **Image Decomposition (Multicut)** separates pixels into distinct connected components, but has **no way to assign a semantic class label** to those components (or enforce that all pixels in the same component share a consistent class decision).

**Semantic image segmentation** (often called _panoptic_ or _instance-aware semantic segmentation_ in modern CV) solves both jointly: it simultaneously outputs a **graph decomposition** (which pixels belong to the same object instance) and a **node labeling** (which semantic class each pixel has), without needing artificial thin boundary classes between touching instances.
### 2. Formal Formulation _(Lecture Content, Slide 20)_
Given an undirected pixel grid graph $G = (V, E)$ and a finite set of class labels $L$:
1. **Feasible decompositions** are encoded by multicuts $y \in Y_G$:$$Y_G := \left\{ y : E \to \{0,1\} \;\middle\vert{}\; \forall C \in \text{cycles}(G)\; \forall e \in C : \; y_e \le \sum_{f \in C \setminus \{e\}} y_f \right\}$$
2. **Feasible node labelings** are encoded by one-hot binary vectors $z \in Z_{VL}$:$$Z_{VL} := \left\{ z : V \times L \to \{0,1\} \;\middle\vert{}\; \forall v \in V : \; \sum_{l \in L} z_{vl} = 1 \right\}$$
3. **Arbitrary edge orientation:** Choose an arbitrary orientation $(V, A)$ of the undirected edges $E$, meaning for each $v, w \in V$, $\{v, w\} \in E$ iff **either** $(v, w) \in A$ **or** $(w, v) \in A$ (not both). _(Why? Spatial order matters—e.g., `sky` above `road` vs. `road` above `sky`. Fixing $(v, w)$ removes ambiguity when $c'_{vwll'} \neq c'_{vwl'l}$, and counts each edge **only once**.)_
4. **Cost functions:**
    - Unary labeling costs $c : V \times L \to \mathbb{R}$
    - Pairwise **cut** costs $c' : A \times L^2 \to \mathbb{R}$
    - Pairwise **join** costs $c'' : A \times L^2 \to \mathbb{R}$
The **Joint Graph Decomposition and Node Labeling Problem** is:$$\min_{(y, z) \in Y_G \times Z_{VL}} \;\; \underbrace{\sum_{v \in V} \sum_{l \in L} c_{vl} z_{vl}}_{\text{Unary labeling cost}} \;+\; \underbrace{\sum_{(v,w) \in A} \sum_{(l, l') \in L^2} c'_{vwll'} \, z_{vl} z_{wl'} \, y_{\{v,w\}}}_{\text{Pairwise cost when } v,w \text{ are separated}} \;+\; \underbrace{\sum_{(v,w) \in A} \sum_{(l, l') \in L^2} c''_{vwll'} \, z_{vl} z_{wl'} \, (1 - y_{\{v,w\}})}_{\text{Pairwise cost when } v,w \text{ are joined}}$$
### 3. Symbol & Mechanism Breakdown
- **One-hot constraint $\sum_{l \in L} z_{vl} = 1$:** Since $z_{vl} \in \{0,1\}$, every pixel $v$ must pick **exactly one** class label $l \in L$ (so $z_{vl} = 1$ for its chosen label and $0$ for all others).
	- _Watch out:_ $z$ is a **binary label variable**, **not** the 3D $z$-axis. Example for 3 labels: `(0, 1, 0)` is valid; `(1, 1, 0)` and `(0, 0, 0)` are invalid.
- **Interaction indicators $z_{vl} z_{wl'} y_{\{v,w\}}$ and $z_{vl} z_{wl'} (1 - y_{\{v,w\}})$:**
    - Read aloud: _"For every oriented edge $(v, w) \in A$ and every ordered pair of labels $(l, l') \in L^2$, the product $z_{vl} z_{wl'}$ equals $1$ iff $v$ has label $l$ AND $w$ has label $l'$."_
    - If edge $\{v, w\}$ is **cut** ($y_{\{v,w\}} = 1$): the second term turns ON and we pay $c'_{vwll'}$; the third term is multiplied by $1 - 1 = 0$ and turns OFF.
    - If edge $\{v, w\}$ is **not cut** ($y_{\{v,w\}} = 0$): the second term turns OFF and the third term turns ON, so we pay $c''_{vwll'}$.
- **How this couples labels and components (Concrete Example):**
    - Suppose we want every connected component to represent a single object class (e.g., all pixels of one car must be labeled `car`). We can set $c''_{vwll'} = +\infty$ (or a huge positive penalty) whenever $l \neq l'$. Then two neighbors with _different_ labels can never be in the same component ($y_{\{v,w\}}$ is forced to $1$).
    - Meanwhile, if $l = l' = \text{pedestrian}$, setting $c'_{vwll'} < c''_{vwll'}$ (e.g., $c' = -5, c'' = +2$) encourages cutting—allowing two touching pedestrians to be **two distinct components** with the _same_ class label!
- **Strict generalization of both prior models:**
    - Recover **multicut**: set $|L| = 1$, $c = 0$, $c'' = 0$, and $c' = c_e$.
    - Recover **pixel classification**: set $c'_{vwll'} = c''_{vwll'}$ (then $y + (1 - y) = 1$, so $y$ cancels out).
### 4. Adapting Local Search
Because the joint problem is also NP-hard, we adapt `greedy-joining` and `greedy-moving` to optimize $(y, z)$ together:
1. **Initialization:** Start with the finest decomposition $\Pi_0$ (each pixel is a singleton component), and initialize every pixel's label optimally with respect to the unary costs $c$ alone (ignoring $c'$ and $c''$).
2. **Adapted `greedy-joining` (until termination):** For every pair of neighboring components, compute the cost change resulting from:
    - (i) joining the two components, followed by
    - (ii) re-labeling the nodes of the newly joined component by greedily changing one node's label at a time until no single-node relabeling lowers the cost.
        Accept the best strictly improving join+relabel step and repeat. _(Why evaluate together? Checking **only** the join first would reject merging a noisy `ped` pixel into a `car` component due to the huge $c''$ penalty. Join + relabel reveals the true net cost drop.)_
3. **Adapted `greedy-moving` (until termination):** For every node at a component boundary, compute the cost change resulting from moving that node to a neighboring component, followed by a locally optimal change of its label. Accept the best strictly improving move+relabel step and repeat.
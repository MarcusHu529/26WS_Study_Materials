Source: [[slides-clustering.pdf|ML Clustering slides]]

## 1. Graphs, Clusters, and Clusterings

**Goal:** Partition the node set of a graph $G = (V, E)$ into **connected** clusters without knowing the number, size, or any other property of the clusters in advance, using binary variables **only on the edges** $E$ (instead of all $\binom{\lvert V \rvert}{2}$ pairs).

### Core Definitions

- **Graph:** A pair $G = (V, E)$ of a finite set $V$ of **nodes** and a set $E \subseteq \binom{V}{2}$ of **edges**.
- **Cluster:** A graph $G' = (U, E')$ is called a **cluster** of $G$ iff $G'$ is:
  - **non-empty** ($U \neq \emptyset$),
  - a **subgraph** ($U \subseteq V$),
  - **node-induced**, i.e. $E' = E \cap \binom{U}{2}$ (keeps all edges of $G$ whose endpoints both lie in $U$), and
  - **connected** (every pair of nodes in $U$ is connected by a path inside $G'$).
- **Clustering:** A partition $\Pi$ of the node set $V$ is called a **clustering** of $G$ iff for every $U \in \Pi$, the subgraph $\big(U, E \cap \binom{U}{2}\big)$ induced by $U$ is connected (and thus a cluster of $G$).
- **Notation:** $C_G$ denotes the set of all clusterings of $G$.

### Worked Mini-Example (4-Node Path)

For `a --- b --- c --- d`:
- $\Pi_1 = \{\{a\}, \{b, c, d\}\} \in C_G$: singletons like $\{a\}$ are trivially connected, and $\{b, c, d\}$ induces `b --- c --- d`.
- $\Pi_2 = \{\{a, d\}, \{b, c\}\} \notin C_G$: $\{b, c\}$ is connected, but $\{a, d\}$ has no edge between $a$ and $d$ ($E \cap \binom{\{a, d\}}{2} = \emptyset$), so it is disconnected.

_Watch out:_
1. **Internal vs. mutual connectivity:** A clustering only requires each cluster $U \in \Pi$ to be connected **internally**; distinct clusters do **not** need edges between them.
2. **Reduction to Partitioning:** Every set partition of $V$ is a valid clustering of $G$ iff $G$ is a **complete graph** ($E = \binom{V}{2}$, every pair directly **adjacent**) — merely being a "connected graph" (like a path) is not enough.
3. **Notation:** A clustering $\Pi$ is a set of subsets — always include outer braces, e.g. $\Pi = \{\{a, b\}, \{c\}\}$.

---

## 2. Multicuts and Cycle Inequalities

### Multicut Definition and Bijection

- **Multicut:** For any graph $G = (V, E)$, an edge subset $M \subseteq E$ is called a **multicut** of $G$ iff for every cycle $(V_C, E_C)$ of $G$:
  $$
  |E_C \cap M| \neq 1.
  $$
  Let $M_G$ denote the set of all multicuts of $G$.
- **Why $|E_C \cap M| \neq 1$?** Cutting exactly one edge $e = \{a, b\}$ on a cycle claims $a$ and $b$ lie in distinct clusters, yet the remaining uncut edges of the cycle still form a path connecting $a$ and $b$ in the same cluster — a contradiction.
- **Bijection Lemma:** For any clustering $\Pi \in C_G$, the set of edges straddling distinct clusters
  $$
  M_\Pi := \big\{ \{a, b\} \in E \;\big|\; \forall U \in \Pi : a \notin U \vee b \notin U \big\}
  $$
  is a multicut of $G$ (said to be **induced** by $\Pi$). The map $\Pi \mapsto M_\Pi$ is a **bijection** from $C_G$ to $M_G$.
  - *Inverse intuition:* Deleting $M$ from $G$ leaves $(V, E \setminus M)$, whose connected components uniquely recover $\Pi$.

_Watch out:_
1. The multicut condition is $|E_C \cap M| \neq 1$ — **not** "$> 1$" and **not** "even". A cycle may have $0$ cut edges (all nodes in one cluster) or any count $\ge 2$, including odd counts like $3$ (e.g. on a 4-cycle `a-b-c-d-a`, $M = \{\{a,d\}, \{d,c\}, \{c,b\}\}$ gives $\Pi = \{\{a,b\}, \{c\}, \{d\}\}$).
2. **Trees (no cycles):** If $G$ is a tree, every edge subset $M \subseteq E$ satisfies the cycle condition vacuously, so $M_G = 2^E$ and $|M_G| = 2^{|E|}$ (not $|E|$).

### Binary Encoding and Cycle Inequalities

Represent any multicut $M = y^{-1}(1)$ by its **characteristic function** $y \in \{0, 1\}^E$:
- $y_e = 0 \iff$ endpoints of $e$ belong to the **same** cluster ($e \notin M$, uncut).
- $y_e = 1 \iff$ endpoints of $e$ belong to **distinct** clusters ($e \in M$, cut).

> **0/1 Convention Reversal:** This is the exact **opposite** of the `set partition problem` in Lecture 07 (where $y_{\{a,b\}} = 1$ meant same subset).

- **Characterization Lemma:** For any $y \in \{0, 1\}^E$, the set $y^{-1}(1)$ is a multicut of $G$ iff $y$ satisfies all **cycle inequalities**:
  $$
  \forall (V_C, E_C) \in \operatorname{cycles}(G)\ \forall e \in E_C : \quad y_e \le \sum_{e' \in E_C \setminus \{e\}} y_{e'}.
  $$
  - If $y_e = 0$, the inequality holds trivially ($0 \le \text{RHS}$).
  - If $y_e = 1$, it enforces $\sum_{e' \in E_C \setminus \{e\}} y_{e'} \ge 1$ (if $e$ is cut, at least one other edge on the cycle must also be cut).

_Watch out:_ Always write the binary decision variables ($y_{e_1} \le y_{e_2} + y_{e_3} + y_{e_4}$), not bare edge names ($e_1 \le e_2 + e_3 + e_4$).

---

## 3. Learning and Inferring Clusterings

### Constrained Data Formulation

Using the Lecture 06 framework $T = (S, X, x, \mathcal{Y})$:
- **Samples (edges):** $S = E$.
- **Feasible labelings:**
  $$
  \mathcal{Y} = \left\{ y \in \{0, 1\}^E \;\middle|\; \forall (V_C, E_C) \in \operatorname{cycles}(G)\ \forall e \in E_C : y_e \le \sum_{e' \in E_C \setminus \{e\}} y_{e'} \right\}.
  $$

_Watch out:_ Why is clustering **unsupervised** under Lecture 06's definition ($\forall e \in E\ \forall b \in \{0, 1\}\ \exists y \in \mathcal{Y} : y_e = b$)? Do **not** just say "$y$ is unknown" — exhibit the two extreme feasible vectors:
- $y^{(0)} = (0, \dots, 0) \in \mathcal{Y}$ (no edges cut; $0 \le 0$ holds on every cycle),
- $y^{(1)} = (1, \dots, 1) \in \mathcal{Y}$ (all edges cut; every simple cycle has $|E_C| \ge 3$, so $1 \le |E_C| - 1$ holds).

### Supervised Learning vs. Inference

Using the same probabilistic graphical model as in [[Partitioning Notes]]:
1. **Supervised learning (fixed ground-truth $y$, optimize $\theta$):**
   $P(Z \mid Y)$ does not depend on $\theta$ and cancels in the posterior $P(\Theta \mid X, Y, Z) \propto \prod_{e \in E} P(Y_e \mid X_e, \Theta) \prod_{v} P(\Theta_v)$. Thus even with exponentially many cycles in $G$, supervised learning decouples across edges and reduces to convex **$l_2$-regularized logistic regression**.
2. **Inference (fixed $\theta$, optimize $y$) — (Minimum Cost) Multicut Problem:**
   $P(Z \mid Y)$ depends on $y$ and remains active, coupling all edges via the cycle inequalities:
   $$
   \begin{aligned}
   \min_{y \in \{0, 1\}^E} \quad & \sum_{e \in E} \underbrace{(-f_\theta(x_e))}_{=:\, c_e}\, y_e \\
   \text{subject to} \quad & \forall (V_C, E_C) \in \operatorname{cycles}(G)\ \forall e \in E_C : \quad y_e \le \sum_{e' \in E_C \setminus \{e\}} y_{e'}.
   \end{aligned}
   $$
   - **Sign interpretation ($c_e$ = cost of cutting edge $e$):**
     - $c_e < 0$: cutting edge $e$ gives a **reward** (model prefers endpoints in **distinct** clusters, $y_e = 1$).
     - $c_e > 0$: cutting edge $e$ incurs a **penalty** (model prefers endpoints in the **same** cluster, $y_e = 0$).

### Worked Mini-Example (Triangle)

Triangle with $c_{e_1} = +5$, $c_{e_2} = +3$, $c_{e_3} = -4$:
- **Unconstrained optimum:** $y = (0, 0, 1)$ (cost $-4$), **infeasible** because it violates $y_{e_3} \le y_{e_1} + y_{e_2}$ ($1 \le 0$).
- **Optimal feasible multicut:** $y^* = (0, 1, 1)$ (cut $e_2$ and $e_3$), total cost $\varphi(y^*) = +3 + (-4) = -1 < 0$, clustering $\Pi^* = \{\{a, b\}, \{c\}\}$.

---

## 4. Chordal Cycles, Equivalence to Set Partition, and NP-Hardness

### Redundancy of Chordal Cycles

A **chord** of a cycle $C_3$ is an edge $\{a, b\} \in E \setminus E_{C_3}$ joining two non-adjacent nodes of $C_3$. A cycle with a chord is **chordal**; one without any chord is **chordless**.

```text
      e
  o-------o
 /   C1    \
a ========= b    <-- chord {a, b} splits C3 into shorter cycles C1 and C2
 \   C2    /
  o-------o
```

- **Theorem (Chopra & Rao 1993):** In the minimum cost multicut problem, the cycle inequalities are **redundant for chordal cycles** (enforcing them on **chordless cycles** alone is sufficient).
- **Proof sketch (induction on cycle length):** Chord $\{a, b\}$ splits $C_3$ into two strictly shorter cycles $C_1, C_2$. By induction, cycle inequalities hold for $C_1$ and $C_2$. For any $e \in C_1 \setminus \{\{a, b\}\}$:
  $$
  \begin{aligned}
  y_e &\le \sum_{e' \in C_1 \setminus \{e\}} y_{e'} = y_{\{a, b\}} + \sum_{e' \in C_1 \setminus \{e, \{a, b\}\}} y_{e'} \\
  &\le \sum_{e' \in C_2 \setminus \{\{a, b\}\}} y_{e'} + \sum_{e' \in C_1 \setminus \{e, \{a, b\}\}} y_{e'} = \sum_{e' \in C_3 \setminus \{e\}} y_{e'}.
  \end{aligned}
  $$
  The chord variable $y_{\{a, b\}}$ cancels out; the case $e \in C_2 \setminus \{\{a, b\}\}$ is analogous.

### Equivalence on Complete Graphs and Hardness

- **Lemma (Chopra & Rao 1993):** On a **complete graph** $G = (V, E)$ with costs $c$, $y^*$ is optimal for the multicut problem with costs $c$ iff $y' = 1 - y^*$ is optimal for the **set partition problem** on $V$ with costs $-c$.
  - **Proof sketch:**
    1. In a complete graph, every cycle of length $\ge 4$ has a diagonal chord, so the **chordless cycles are precisely the triangles**: $y_{\{a, c\}} \le y_{\{a, b\}} + y_{\{b, c\}}$.
    2. Substituting $y = 1 - y'$ transforms the constraints into the transitivity inequalities $y'_{\{a, b\}} + y'_{\{b, c\}} - 1 \le y'_{\{a, c\}}$.
    3. Substituting $y = 1 - y'$ transforms the objective into:
       $$
       \sum_{e \in E} c_e y_e = \sum_{e \in E} c_e (1 - y'_e) = \underbrace{\sum_{e \in E} c_e}_{\text{constant}} + \sum_{e \in E} (-c_e)\, y'_e.
       $$
- **Theorem:** The **minimum cost multicut problem is NP-hard** (follows directly from the NP-hardness of the set partition problem and the equivalence lemma above).

### Special Tractable Graphs (Recognition Cues)

- **Tree (0 cycles):** No cycle constraints ($\mathcal{Y} = \{0, 1\}^E$). Exact global optimum in $O(|E|)$ time via the sign rule: $y^*_e = 1 \iff c_e < 0$.
- **Unicyclic graph (exactly 1 cycle $C$):** Apply the sign rule to all edges. Edges outside $C$ are already exact. On $C$, the sign rule only fails when **exactly 1 edge** $e^* \in C$ has $c_{e^*} < 0$. Exact optimal repair compares just two options:
  1. Un-cut $e^*$ ($|E_C \cap M| = 0$, cost on $C$ is $0$), vs.
  2. Keep $e^*$ cut and also cut $e_{\min} = \operatorname*{argmin}_{e' \in E_C \setminus \{e^*\}} c_{e'}$ ($|E_C \cap M| = 2$, cost on $C$ is $c_{e^*} + c_{e_{\min}}$).

---

## 5. Local Search Algorithms on Graphs

Define $\varphi(y) := \sum_{e \in E} c_e y_e$ and let $y^\Pi \in \{0, 1\}^E$ be the characteristic vector of $M_\Pi$. Restricting operations to **adjacent clusters** and preserving connectivity generalizes the Partitioning heuristics to graphs.

### 5.1 Greedy Joining (`greedy-joining-mc`)

- **Adjacency restriction:** Two clusters $B', C' \in \Pi$ may be joined only if there exists an edge $\{b, c\} \in E$ with $b \in B'$ and $c \in C'$ (otherwise $B' \cup C'$ would be disconnected).
- **Algorithm:**
  - Choose $\{B, C\} \in \operatorname*{argmin}_{\{B', C'\} \in \binom{\Pi}{2} \,:\, \exists \{b,c\} \in E : b \in B' \wedge c \in C'} \big(\varphi(y^{\operatorname{join}_{B'C'}[\Pi]}) - \varphi(y^\Pi)\big)$.
  - If $\Delta \varphi < 0$, recurse on $\operatorname{join}_{BC}[\Pi]$; else stop and return $\Pi$.
- **Initial cost & $\Delta \varphi$ sign:**
  - Starting from singletons $\Pi_0 = \{\{v\} \mid v \in V\}$ cuts **all** edges, so $\varphi(y^{\Pi_0}) = \sum_{e \in E} c_e$.
  - Joining $B$ and $C$ **uncuts** every cross-edge ($y_e : 1 \to 0$), so:
    $$
    \Delta \varphi = \varphi(y^{\operatorname{join}_{BC}[\Pi]}) - \varphi(y^\Pi) = -\sum_{\substack{\{b, c\} \in E \\ b \in B,\; c \in C}} c_{\{b, c\}}.
    $$

_Watch out:_
1. **Check all adjacent pairs:** Each step takes `argmin` over **all** adjacent cluster pairs in $\Pi$, not just neighbors of the most recently merged cluster.
2. **Terminology:** Non-mergeable pairs are **not adjacent / not neighboring** (merging them would be **disconnected**), not "disjoint" (all distinct clusters in a partition are disjoint).

### 5.2 Greedy Moving & Kernighan–Lin (Extension on Graphs)

- **Valid targets for node $a$ (in cluster $U_a$):** Only adjacent clusters or a new singleton:
  $$
  \mathcal{N}_a = \{\emptyset\} \cup \{W \in \Pi \mid a \notin W \wedge \exists w \in W : \{a, w\} \in E\}.
  $$
- **Handling cut nodes:** If removing $a$ disconnects $G_a = \big(U_a \setminus \{a\},\; E \cap \binom{U_a \setminus \{a\}}{2}\big)$, replace $U_a \setminus \{a\}$ by its unique **coarsest decomposition** $\Pi^*_{G_a}$ (its connected components):
  $$
  \operatorname{move}_{aU}[\Pi] = \big(\Pi \setminus \{U_a, U\}\big) \cup \{U \cup \{a\}\} \cup \Pi^*_{G_a}.
  $$
- **Cost change:** Because no edges exist between distinct components of $\Pi^*_{G_a}$, only edges incident to $a$ flip:
  $$
  \Delta \varphi = \sum_{\substack{w \in U_a \setminus \{a\} \\ \{a, w\} \in E}} c_{\{a, w\}} - \sum_{\substack{u \in U \\ \{a, u\} \in E}} c_{\{a, u\}}.
  $$
- **`greedy-moving-kl`:** Analogous to Partitioning — lock each moved node once per pass, allow temporary uphill moves ($\delta_{t+1} \ge 0$), and commit the optimal prefix $\hat{t}$ if its cumulative change is $< 0$.

---

## 6. Partial Optimality

**Goal:** Prove the exact optimal values $y^*_e$ for a subset of edges **before** solving the NP-hard multicut problem, decomposing the graph into smaller independent subproblems.

### Cut Condition

- **Notation (boundary / cut of $U$):** For any graph $G = (V, E)$ and $U \subseteq V$:
  $$
  \partial U := \big\{ \{u, a\} \in E \;\big|\; u \in U \wedge a \notin U \big\}.
  $$
- **Proposition:** Let $G = (V, E)$ with $V \neq \emptyset$ and $c : E \to \mathbb{R}$. If there exists $U \subseteq V$ such that
  $$
  \forall e \in \partial U : \quad c_e \le 0,
  $$
  then **there exists an optimal solution** $y^*$ to the minimum cost multicut problem for $G$ and $c$ such that
  $$
  \forall e \in \partial U : \quad y^*_e = 1.
  $$

### Why It Works (2-Step Proof Intuition)

Given any optimal multicut $M^*$, form $M' := M^* \cup \partial U$:
1. **Feasible ($M' \in M_G$):** Every cycle leaves and re-enters $U$ an even number of times ($|E_C \cap \partial U| \in \{0, 2, 4, \dots\}$), so adding $\partial U$ to a valid multicut $M^*$ can never create a cycle with exactly $1$ cut edge.
2. **Non-increasing cost:** Every added edge $e \in \partial U \setminus M^*$ has $c_e \le 0$, so $\varphi(M') \le \varphi(M^*)$, making $M'$ optimal as well.

_Watch out:_
1. **Universal quantifier ($\forall$):** **Every** edge in $\partial U$ must satisfy $c_e \le 0$. A single negative edge $\{u, v\}$ cannot be fixed to $1$ using $U = \{u\}$ if another edge leaving $u$ has $c_{e'} > 0$.
2. **Zero-cost boundary edges are valid:** Because the condition is $c_e \le 0$ (not strictly $< 0$), edges with $c_e = 0$ satisfy the condition — which is also why the proposition states *there exists* an optimal solution (rather than *every* optimal solution).

---

## Partitioning vs. Clustering Summary

| Aspect | Lecture 07: `Partitioning` | Lecture 08: `Clustering` (`Multicut`) |
| --- | --- | --- |
| **Domain** | Finite set $A$ (= complete graph) | Arbitrary graph $G = (V, E)$ |
| **Samples $S$** | All pairs $\binom{A}{2}$ | Only edges $E$ |
| **0/1 convention** | $y_{\{a,b\}} = 1 \iff$ **same** subset | $y_e = 1 \iff$ **cut** (distinct clusters) |
| **Linear constraints** | Transitivity ($O(\lvert A \rvert^3)$) | Cycle inequalities (chordless cycles suffice) |
| **Supervised learning** | $l_2$-regularized logistic regression | $l_2$-regularized logistic regression |
| **Inference problem** | Set partition problem (`NP-hard`) | Minimum cost multicut problem (`NP-hard`) |
| **Greedy joining $\Delta \varphi$** | $+\sum c$ over any pair in $\binom{\Pi}{2}$ | $-\sum c$ over **adjacent** pairs only |
| **Greedy moving $\Delta \varphi$** | $+\sum_U - \sum_{W\setminus\{a\}}$ | $+\sum_{U_a\setminus\{a\}} - \sum_U$ (split cut nodes via $\Pi^*_{G_a}$) |

---

## Key Takeaways

- Graph clusterings $C_G$ are in **bijection** with multicuts $M_G = \{M \subseteq E \mid \forall (V_C, E_C) : |E_C \cap M| \neq 1\}$, characterized linearly by **cycle inequalities** $y_e \le \sum_{e' \in E_C \setminus \{e\}} y_{e'}$ with $y_e = 1$ meaning **cut**.
- Only **chordless cycles** are non-redundant (Chopra & Rao 1993); on complete graphs these are triangles, giving exact equivalence to the set partition problem (with costs $-c$, $y^* = 1 - y'$) and immediately proving **NP-hardness**.
- Local search (`greedy-joining-mc`, `greedy-moving`, `KL`) restricts moves to **adjacent** clusters and preserves connectivity (handling `cut nodes` via $\Pi^*_{G_a}$), with $\Delta \varphi$ signs reversed relative to Partitioning.
- **Partial optimality:** Whenever a full cut $\partial U$ satisfies $\forall e \in \partial U : c_e \le 0$, all edges in $\partial U$ can be fixed to $y^*_e = 1$ to decompose the problem into smaller subgraphs.

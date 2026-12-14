## 1. Trivial vs. Smooth Pixel Classification
### 1. Intuition & Motivation
In binary pixel classification (such as separating cell membranes from cell interiors in microscopy images), our goal is to *assign every pixel $v$ a binary class label $y_v \in \{0, 1\}$.*
- **The limitation of independent decisions:** If you classify each pixel solely from its own local appearance (e.g., intensity or a feature vector), image noise causes isolated misclassified speckles and broken boundaries.
- **The prior knowledge:** Neighboring pixels in real images are more likely to belong to the same class ($y_v = y_w$) than to different classes ($y_v \neq y_w$). To encode this, we keep a per-pixel preference term and add a _pairwise penalty_ whenever two neighboring pixels are assigned different labels.
### 2. Formal Formulation
Let $G = (V, E)$ be a pixel grid graph, $c: V \to \mathbb{R}$, and $c': E \to \mathbb{R}_0^+$.
- **Trivial pixel classification problem** (Eq. 1):$$\min_{y \in \{0,1\}^V} \sum_{v \in V} c_v y_v$$
- **Smooth pixel classification problem** (Eq. 2):$$\min_{y \in \{0,1\}^V} \underbrace{\sum_{v \in V} c_v y_v + \sum_{\{v,w\} \in E} c'_{\{v,w\}} \vert{}y_v - y_w\vert{}}_{\varphi(y)}$$Find a binary labeling $y$ over all pixels $V$ that minimizes $\varphi(y)$: the sum over all pixels $v$ of the unary cost $c_v$ times $y_v$, plus the sum over all neighboring pixel pairs $\{v, w\}$ in $E$ of the non-negative pairwise cost $c'_{\{v,w\}}$ times the absolute difference $\vert{}y_v - y_w\vert{}$.
##### Symbol & Structure Breakdown:
- **$G = (V, E)$ (Input / Structure):** An undirected pixel grid graph. $V$ is the set of pixels (vertices), and $E$ is the set of undirected edges $\{v, w\}$ connecting adjacent pixels (e.g., 4-neighborhood).
- **$y \in \{0, 1\}^V$ (Optimization Variable / Output):** The notation $B^A$ denotes the set of all functions from $A$ to $B$. So $y$ is a function $y: V \to \{0, 1\}$ (equivalently, a binary vector of length $\vert{}V\vert{}$), where $y_v \in \{0, 1\}$ is the decision for pixel $v$.
- **$c: V \to \mathbb{R}$ (Given Parameters — Unary Costs):** For each pixel $v$, $c_v$ is a real number (positive, negative, or zero). Notice how $c_v y_v$ behaves: if $y_v = 0$, pixel $v$ contributes $0$; if $y_v = 1$, pixel $v$ contributes $c_v$. Thus, $c_v$ is the _net cost of choosing label $1$ over label $0$_ at pixel $v$.
- **$c': E \to \mathbb{R}_0^+$ (Given Parameters — Pairwise Costs):** For each undirected edge $\{v, w\} \in E$, $c'_{\{v,w\}} \ge 0$ is a non-negative penalty.
- **$\vert{}y_v - y_w\vert{}$ (Disagreement Indicator):** Because $y_v, y_w \in \{0, 1\}$, this term equals $0$ when $y_v = y_w$ (neighbors agree) and $1$ when $y_v \neq y_w$ (neighbors disagree).
- **$\varphi(y)$ (Objective Function):** Maps any candidate labeling $y \in \{0, 1\}^V$ to its total scalar cost in $\mathbb{R}$.
### 3. Mechanisms& ML Connection
##### Where do $c_v$ values come from? 
Suppose $g: V \to C$ is a digital image, $X = \mathbb{R}^m$ is a feature space, $x_v^{(g)} \in X$ is the feature vector of pixel $v$, and $f: X \to \mathbb{R}$ is a learned score function (e.g., linear logistic regression). Setting$$c_v := -f(x_v^{(g)})$$
flips the sign on purpose. In logistic regression, $f(x_v^{(g)}) > 0$ means class $1$ is more likely. Because Eq. (1)–(2) _minimize_ cost, negating $f$ gives $c_v < 0$, which _rewards_ setting $y_v = 1$ by making the sum smaller.
##### Why must $c'_{\{v,w\}} \ge 0$? 
Non-negativity guarantees that disagreement is never rewarded—only penalized (or ignored if $0$). _Additional note:_ In ML/probabilistic modeling, the unary sum corresponds to the data-likelihood term, while the pairwise sum acts as a spatial regularizer (a pairwise Markov Random Field / Ising prior). Crucially, $c' \ge 0$ is also the exact mathematical assumption that will later allow us to solve Eq. (2) _globally and exactly_ via Minimum $st$-Cut.
### 4. Small Numerical Example
Consider a tiny 2-pixel graph: $V = \{v_1, v_2\}$, $E = \{\{v_1, v_2\}\}$.
- Unary costs: $c_{v_1} = -5$ (strong preference for class $1$), $c_{v_2} = +2$ (weak preference for class $0$).
- Pairwise penalty: $c'_{\{v_1, v_2\}} = 3$.
Evaluating $\varphi(y) = c_{v_1} y_{v_1} + c_{v_2} y_{v_2} + c'_{\{v_1, v_2\}} \vert{}y_{v_1} - y_{v_2}\vert{}$ over all $2^2 = 4$ labelings $(y_{v_1}, y_{v_2})$:

| **$(y_{v_1}, y_{v_2})$** | **Unary Sum** | **Pairwise Term**                 | **Total φ(y)** |
| ------------------------ | ------------- | --------------------------------- | -------------- |
| $(0, 0)$                 | $0 + 0 = 0$   | $3 \cdot \Vert{}0 - 0\Vert{} = 0$ | $0$            |
| $(1, 0)$                 | $-5 + 0 = -5$ | $3 \cdot \Vert{}1 - 0\Vert{} = 3$ | $-2$           |
| $(0, 1)$                 | $0 + 2 = 2$   | $3 \cdot \Vert{}0 - 1\Vert{} = 3$ | $5$            |
| $(1, 1)$                 | $-5 + 2 = -3$ | $3 \cdot \Vert{}1 - 1\Vert{} = 0$ | $-3$           |
- Under **trivial** classification ($c' = 0$), the optimum is $(1, 0)$ with cost $-5$.
- Under **smooth** classification ($c' = 3$), the disagreement penalty ($+3$) outweighs $v_2$'s individual preference for $0$ ($+2$), so $v_1$ pulls $v_2$ into class $1$, making $(1, 1)$ optimal with cost $-3$.
## 2. Local Search & Its Limitation
### 1. Intuition & Motivation
Because Eq. (2) couples all pixels together, brute-force search over all $2^{\vert{}V\vert{}}$ labelings is *intractable* (for a tiny $100 \times 100$ image, $2^{10{,}000}$ is astronomically large).
##### What is the simplest greedy heuristic you could try? 
Start with _some_ initial labeling $y$ (e.g., all zeros, or the trivial classification), visit pixels one by one, and ask: _"If I flip just this single pixel's label, does the total objective $\varphi(y)$ strictly decrease?"_ If yes, accept the flip and repeat until no single-pixel flip can improve $\varphi(y)$.
### 2. Formal Formulation
**Single-Pixel Flip Transformation:**
For any pixel $v \in V$, define $T_v : \{0, 1\}^V \to \{0, 1\}^V$ such that for any labeling $y : V \to \{0, 1\}$ and any pixel $w \in V$:$$T_v(y)(w) = \begin{cases} 1 - y_w & \text{if } w = v \\ y_w & \text{otherwise} \end{cases}$$Apply the transformation $T_v$ to the labeling $y$—producing a new labeling function—and evaluate that new labeling at pixel $w$. If $w$ is the target pixel $v$, flip its binary value ($1 - y_w$); otherwise, leave $y_w$ unchanged.
##### Symbol & Structure Breakdown:
- **$T_v$ (Operator / Higher-Order Function):** Maps a function $y \in \{0, 1\}^V$ to another function $T_v(y) \in \{0, 1\}^V$ that differs from $y$ _only_ at index $v$.
- **$1 - y_w$:** Algebraic binary flip ($1 - 0 = 1$, $1 - 1 = 0$).
##### Local Search Algorithm
```
Initially, y : V → {0, 1} and W = V
while W ≠ ∅
    W' := ∅
    for each v ∈ W
        if φ(T_v(y)) - φ(y) < 0
            y := T_v(y)
            W' := W' ∪ {w ∈ V | {v, w} ∈ E}
    W := W'
```
##### Symbol & Structure Breakdown of the Algorithm:
- **$W \subseteq V$ (Active / Working Set):** The set of candidate pixels whose single-pixel flip might still improve $\varphi(y)$. Initially $W = V$ because every pixel must be checked at least once.
- **$W' \subseteq V$ (Next-Round Working Set):** Accumulates only the pixels whose neighborhood changed during the current sweep, so the next `while` iteration doesn't waste time re-checking pixels whose local environment is unchanged.
- **$\varphi(T_v(y)) - \varphi(y) < 0$ (Strict Descent Condition):** Accepts the flip _only_ if the objective strictly decreases.
### 3. Mechanisms & Trade-offs
- **Why does the algorithm always terminate? _(Additional Explanation)_** The state space $\{0, 1\}^V$ is finite ($2^{\vert{}V\vert{}}$ possible labelings). Because every accepted flip _strictly_ decreases $\varphi(y)$ (no ties allowed), the algorithm can never revisit a previously seen labeling $y$. Therefore, it must terminate in finitely many steps with $W = \emptyset$.
- **Strengths & Limitations:**
    - **Pro:** Easy to implement and generalizes directly to more than two classes (e.g., $y: V \to \{0, 1, \dots, k-1\}$ by testing all $k-1$ alternative labels at pixel $v$).
    - **Con:** Even for just two classes, it **does not guarantee a global optimum**—it can get trapped in a _local optimum_ where no single-pixel flip improves $\varphi(y)$, even though flipping a _group_ of pixels simultaneously would strictly lower $\varphi(y)$.
- **Connection to ML / Optimization _(Additional Explanation)_:** This is discrete **coordinate descent** (specifically, Iterated Conditional Modes / ICM in MRF literature). Just like continuous gradient descent on a non-convex function, greedy coordinate-wise descent only guarantees a _coordinate-wise local minimum_, not a global one. This exact limitation motivates the next major idea in the lecture: reducing binary smooth pixel classification to **Minimum $st$-Cut**, which finds the _global_ optimum exactly.
## 3. Reducing Smooth Pixel Classification to Minimum st-Cut
### 1. Intuition & Motivation
Local search failed becasue it could only flip one pixel at a time. —it couldn't "see" that flipping $\{v_1, v_2\}$ _together_ avoids the pairwise penalty.

To solve Eq. (2) *globally* and *exactly*, we want an optimization problem that natively partitions a graph into two groups (label $0$ vs. label $1$) while paying a non-negative cost for edges crossing between the two groups. That problem is the *Minimum st-Cut Problem*.

**The geometric intuition:**
- Introduce two special terminal nodes: a *source* $s$ (representing class $0$) and a *sink* $t$ (representing class $1$).
- Every pixel $v \in V$ will end up either on the $s$-side ($y_v = 0$) or on the $t$-side ($y_v = 1$).
- Cutting a pixel away from its preferred terminal pays its unary cost; separating two neighboring pixels pays their pairwise cost $c'_{\{v,w\}}$.
### 2. Formal Definitions
##### Networt:
A 5-tuple $N = (V, E, s, t, \gamma)$ is called a **network** iff $(V, E)$ is a directed graph, $s, t \in V$ with $s \neq t$, and $\gamma : E \to \mathbb{R}_0^+$.
- $s$ is the **source**, $t$ is the **sink**, and $\gamma_e \ge 0$ is the **capacity** of directed edge $e \in E$.
##### Minimum $st$-Cut Problem (Eqs. 3-5)
$$\min_{x \in \{0,1\}^V} \sum_{vw \in E} \gamma_{vw} (1 - x_v) x_w$$
$$\text{subject to } x_s = 0, \quad x_t = 1$$
Find a binary assignment $x$ over all nodes $V$—with the source fixed to $0$ and the sink fixed to $1$—that minimizes the sum of capacities $\gamma_{vw}$ over all directed edges $vw \in E$ that cross from a $0$-node ($x_v = 0$) to a $1$-node ($x_w = 1$).
##### Symbol & Structure Breakdown:
- $vw \in E$: Shorthand for the directed edge $(v, w)$ from tail $v$ to head $w$.
- $(1 - x_v) x_w$ (Directed Cut Indicator): Since $x_v, x_w \in \{0, 1\}$, this product equals $1$ **if and only if** $x_v = 0$ and $x_w = 1$.
    - If $x_v = x_w$ (same side), $(1 - x_v)x_w = 0$.
    - If $x_v = 1$ and $x_w = 0$ (edge goes _backward_, from sink side to source side), $(1 - 1)\cdot 0 = 0$. **Direction matters.**
- **$\gamma_{vw} \ge 0$:** Every edge capacity must be **non-negative**.
### 3. The Reduction Lemma & Construction
##### The obstacles to Overcome:
In smooth pixel classification, $\varphi(y) = \sum_{v \in V} c_v y_v + \sum_{\{v,w\} \in E} c'_{\{v,w\}} \vert{}y_v - y_w\vert{}$, we have two mismatches with Eq. (3):
1. Unary costs $c_v \in \mathbb{R}$ can be **negative**, but network capacities $\gamma_e$ must be **non-negative**.
2. Pairwise terms $\vert{}y_v - y_w\vert{}$ are **undirected**, whereas Eq. (3) uses directed indicators $(1 - x_a) x_b$.
##### The Algebraic Rewrites
1. For any pixel $v$ with $c_v < 0$, rewrite $c_v y_v = (-c_v)(1 - y_v) + c_v$. Now the coefficient $(-c_v) > 0$ is strictly positive, and the leftover $+c_v$ is a constant independent of $y$.
2. For any binary $y_v, y_w \in \{0, 1\}$, $\vert{}y_v - y_w\vert{} = (1 - y_v) y_w + (1 - y_w) y_v$ (at most one of the two directed terms is $1$, and it is $1$ iff $y_v \neq y_w$).
Substituting both into $\varphi(y)$ gives Eq. (6):$$\varphi(y) = \sum_{v \in V : c_v > 0} c_v y_v + \sum_{v \in V : c_v < 0} (-c_v)(1 - y_v) + \underbrace{\sum_{v \in V : c_v < 0} c_v}_{\text{constant}} + \sum_{\{v,w\} \in E} c'_{\{v,w\}} \big( y_v(1 - y_w) + (1 - y_v) y_w \big)$$
##### Constructing the Network $N = (V', E', s, t, \gamma)$ (Eqs. 7–11):
- **Nodes:** $V' = V \cup \{s, t\}$.
- **Directed Edges & Capacities:**
    - For every $v \in V$ with $c_v > 0$: add edge $(s, v)$ with capacity $\gamma_{(s,v)} = c_v$.
    - For every $v \in V$ with $c_v < 0$: add edge $(v, t)$ with capacity $\gamma_{(v,t)} = -c_v$.
    - _(Pixels with $c_v = 0$ need no terminal edge.)_
    - For every undirected pixel-grid edge $\{v, w\} \in E$: add **both** directed edges $(v, w)$ and $(w, v)$ with capacity $\gamma_{(v,w)} = \gamma_{(w,v)} = c'_{\{v,w\}}$.
##### Why the Reduction is Exact?
Map any feasible cut assignment $x \in \{0, 1\}^{V'}$ (with $x_s = 0, x_t = 1$) to $y \in \{0, 1\}^V$ via $y_v = x_v$ for all $v \in V$. This is a **bijection** (pixels with $y_v = 0$ sit on the source side; pixels with $y_v = 1$ sit on the sink side).
Plugging $x_s = 0$ and $x_t = 1$ into the cut objective $\sum_{(a,b) \in E'} \gamma_{(a,b)} (1 - x_a) x_b$:
- For $(s, v)$ (where $c_v > 0$): $\gamma_{(s,v)}(1 - x_s)x_v = c_v(1 - 0)y_v = c_v y_v$.
- For $(v, t)$ (where $c_v < 0$): $\gamma_{(v,t)}(1 - x_v)x_t = (-c_v)(1 - y_v)\cdot 1 = (-c_v)(1 - y_v)$.
- For $(v, w)$ and $(w, v)$: $c'_{\{v,w\}}(1 - y_v)y_w + c'_{\{v,w\}}(1 - y_w)y_v = c'_{\{v,w\}} \vert{}y_v - y_w\vert{}$.
Summing all edges yields:
$$\sum_{(a,b) \in E'} \gamma_{(a,b)} (1 - x_a) x_b = \varphi(y) - \sum_{v \in V : c_v < 0} c_v$$
Because $-\sum_{v \in V : c_v < 0} c_v$ is a constant independent of $y$, $x^*$ minimizes the $st$-cut objective iff $y^*$ minimizes $\varphi(y)$.
### 4. Numerical Verification on Conterexample
Suppose: $V = \{v_1, v_2\}$, $c_{v_1} = -2$, $c_{v_2} = -2$, $c'_{\{v_1, v_2\}} = 5$.
- **Network $N$:**
    - $V' = \{s, v_1, v_2, t\}$
    - Since $c_{v_1} < 0$ and $c_{v_2} < 0$, add $(v_1, t)$ with capacity $2$ and $(v_2, t)$ with capacity $2$ (no edges from $s$).
    - Add $(v_1, v_2)$ and $(v_2, v_1)$, each with capacity $5$.
- **Constant shift:** $-\sum_{c_v < 0} c_v = -(-2 + -2) = +4$.

| Labeling $(y_{v_1}, y_{v_2})$ | Cut edges (0→1)        | Cut capacity | φ(y) | Check: φ(y)+4 |
| ----------------------------- | ---------------------- | ------------ | ---- | ------------- |
| $(0, 0)$                      | $(v_1, t), (v_2, t)$   | $2 + 2 = 4$  | $0$  | $0 + 4 = 4$   |
| $(1, 0)$                      | $(v_2, v_1), (v_2, t)$ | $5 + 2 = 7$  | $+3$ | $3 + 4 = 7$   |
| $(0, 1)$                      | $(v_1, v_2), (v_1, t)$ | $5 + 2 = 7$  | $+3$ | $3 + 4 = 7$   |
| $(1, 1)$                      | none                   | $0$          | $-4$ | $-4 + 4 = 0$  |
The minimum $st$-cut has capacity $0$ and immediately recovers the global optimum $y^* = (1, 1)$—completely bypassing the local-search trap.
## 4. Flux, Symmetric Networks & the Maximum st-Flow Problem
### 1. Intuition & Motivation
Think of a directed netwokr as a system of water pipes connecting a source $s$ (water reservoir) to a sink $t$ (drain), where each pipe $e$ has a maximum throughput capacity $\gamma_e$.
- An $st$-flow assigns a flow rate $f_e$ to every pipe such that:
    1. No pipe exceeds its capacity ($0 \le f_e \le \gamma_e$).
    2. Water is neither created nor destroyed at any intermediate junction $v \notin \{s, t\}$ (**flow conservation**: water flowing _in_ equals water flowing _out_).
- The Maximum $st$-Flow Problem asks: _What is the maximum net amount of water we can push from $s$ to $t$?_
Why do we care about water pipes when we actually want a **Minimum $st$-Cut**? Because the maximum amount of water you can push from $s$ to $t$ is bottlenecked by the narrowest set of pipes separating $s$ from $t$—which turns out to be the exact minimum $st$-cut. To prove that cleanly later, Prof. Andres first introduces a compact notation for **flux** across any subset of nodes $U \subseteq V$.
**Technical Note:** Throughout this excursus, capacities and flows are restricted to natural numbers ($\gamma, f \in \mathbb{N}_0^E$) rather than real numbers $(\mathbb{R}_0^+)^E$. This guarantees that the Ford-Fulkerson algorithm terminates.
### 2. Formal Definitions: Cut-Edge Shorthand & Flux
##### Directed Edge Set Between Subsets
For any directed graph $(V, E)$ and any two subsets $U \subseteq V$ and $W \subseteq V$, define:$$UW := \{uw \in E \mid u \in U \wedge w \in W\}$$This is the set of all directed edges starting in $U$ and ending in $W$. (Using $U^c := V \setminus U$ for the complement of $U$, $UU^c$ is the set of all edges leaving $U$, and $U^cU$ is the set of all edges entering** $U$.)
##### Definition 1 — Outflux, Influx, and Flux
For any directed graph $(V, E)$ and any $f \in \mathbb{N}_0^E$, define three maps $\varphi^+, \varphi^-, \varphi : 2^V \to \mathbb{Z}$ such that for every subset $U \in 2^V$:$$\varphi_U^+ = \sum_{uv \in UU^c} f_{uv} \qquad \text{(outflux of } U \text{)} \tag{12}$$$$\varphi_U^- = \sum_{vu \in U^cU} f_{vu} \qquad \text{(influx of } U \text{)} \tag{13}$$$$\varphi_U = \varphi_U^+ - \varphi_U^- \qquad \text{(net flux of } U \text{)} \tag{14}$$For a single node $u \in V$, we write $\varphi_u^+ := \varphi_{\{u\}}^+$, $\varphi_u^- := \varphi_{\{u\}}^-$, and $\varphi_u := \varphi_{\{u\}}$.
##### Lemma 1 — Additivity of Flux:
For any directed graph $(V, E)$, any $f \in \mathbb{N}_0^E$, and any subset $U \subseteq V$:$$\varphi_U = \sum_{u \in U} \varphi_u \tag{15}$$
#### Proof Walkthrough (Slide 14)
Intuitively, if you sum the net flux of every individual node inside $U$, any edge $uu' \in UU$ that starts _and_ ends inside $U$ is counted once as outflux (for $u$) and once as influx (for $u'$), so **all internal edges cancel out**, leaving only edges crossing the boundary of $U$.

Formally, splitting $UV = UU^c \cup UU$ and $VU = U^cU \cup UU$:$$\begin{aligned} \varphi_U &= \sum_{uv \in UU^c} f_{uv} - \sum_{vu \in U^cU} f_{vu} \\ &= \left(\sum_{uv \in UV} f_{uv} - \sum_{uu' \in UU} f_{uu'}\right) - \left(\sum_{vu \in VU} f_{vu} - \sum_{u'u \in UU} f_{u'u}\right) \\ &= \sum_{uv \in UV} f_{uv} - \sum_{vu \in VU} f_{vu} \\ &= \sum_{u \in U} \left( \sum_{vw \in \{u\}\{u\}^c} f_{vw} - \sum_{vw \in \{u\}^c\{u\}} f_{vw} \right) = \sum_{u \in U} \varphi_u \end{aligned}$$(Note: In the second-to-last line, any self-loop $uu$ would also cancel out between the two sums.)
### 3. Formal Definitions: Symmetric Networks & Maximum $st$-Flow
##### Definition 2 — Network:
A 5-tuple $N = (V, E, s, t, \gamma)$ is called a **network** iff:
- $(V, E)$ is a **symmetric** directed graph ($vw \in E \implies wv \in E$ for all $v, w \in V$)
- $s, t \in V$ with $s \neq t$ (source and sink)
- $\gamma \in \mathbb{N}_0^E$ (non-negative integer capacities)
**Remark 1:** Requiring $(V, E)$ to be symmetric is **no restriction**, because any missing reverse edge $wv$ can simply be added with capacity $\gamma_{wv} = 0$. (Why do this? It makes defining residual capacities and reverse-edge updates much cleaner in the next section.)
##### Definition 3 — $st$-Flow (Slide 15):
A map $f \in \mathbb{N}_0^E$ is called an **$st$-flow** in $N = (V, E, s, t, \gamma)$ iff:
- **Capacity constraint:** $\forall e \in E: \quad 0 \le f_e \le \gamma_e \tag{16}$
- **Flow conservation:** $\forall v \in V \setminus \{s, t\}: \quad \varphi_v = 0 \tag{17}$
##### Definition 4 — Maximum $st$-Flow Problem (Slide 16):
Given a network $N = (V, E, s, t, \gamma)$, solve:$$\max_{f \in \mathbb{N}_0^E} \sum_{sv \in E} f_{sv} - \sum_{vs \in E} f_{vs} \tag{18}$$subject to:$$\forall e \in E: \quad 0 \le f_e \le \gamma_e \tag{19}$$$$\forall v \in V \setminus \{s, t\}: \quad \sum_{vw \in E} f_{vw} = \sum_{uv \in E} f_{uv} \tag{20}$$Notice that the objective function in Eq. (18) is simply $\varphi_s$—the **net flux leaving the source $s$**.
### 4. Small Numerical Check
In the Slide 11–13 example, we have $U = \{v_1, v_4, v_8\}$ with edge flows $f_{v_7v_8}=7$, $f_{v_3v_4}=5$, $f_{v_4v_1}=9$, $f_{v_1v_6}=3$, and $f_{v_1v_2}=2$
##### Direct boundary calculation (Def. 1):
- Leaving $U$ ($UU^c$): $v_1v_6$ (3) and $v_1v_2$ (2) $\implies \varphi_U^+ = 3 + 2 = 5$.
- Entering $U$ ($U^cU$): $v_7v_8$ (7) and $v_3v_4$ (5) $\implies \varphi_U^- = 7 + 5 = 12$.
- Notice the internal edge $v_4v_1$ (9) is ignored!
- Net flux: $\varphi_U = 5 - 12 = -7$.
##### Via Lemma 1 (summing individual nodes):
- $\varphi_{v_1} = (3 + 2) - 9 = -4$
- $\varphi_{v_4} = 9 - 5 = +4$
- $\varphi_{v_8} = 0 - 7 = -7$
- Sum: $\varphi_{v_1} + \varphi_{v_4} + \varphi_{v_8} = -4 + 4 + (-7) = -7 = \varphi_U$.
## 5. Residual Capacities & Augmenting Paths
### 1. Intuition & Motivation
**How do we push flow from $s$ to $t$ until it reaches the maximum?**
The natural idea is to repeatedly find a path from $s$ to $t$ with leftover capacity and push more water through it.

The catch: **What if an early greedy choice blocks a better path?**
We need a way to **reroute (undo)** flow—taking back some flow already sent along an edge $vw$ and redirecting it elsewhere.

Mathematically, pushing $\delta$ units of flow along the _reverse_ edge $wv$ has the exact same net effect as _canceling_ $\delta$ units of flow on the forward edge $vw$. This is captured by the **residual capacity** $\overline{\gamma}_{vw}$.
### 2. Residual Capacities & Their Characterization
##### Definition 5 - Residual Capacity:
For any network $N = (V, E, s, t, \gamma)$ and any $st$-flow $f$ in $N$, define $\overline{\gamma} \in \mathbb{N}_0^E$ by:$$\forall vw \in E: \quad \overline{\gamma}_{vw} := \gamma_{vw} - f_{vw} + f_{wv} \tag{21}$$The number $\overline{\gamma}_e$ is called the **residual capacity** of edge $e$ with respect to $f$.
#### Symbol & Mechanism Breakdown
Looking at $\overline{\gamma}_{vw} = (\gamma_{vw} - f_{vw}) + f_{wv}$:
- $\gamma_{vw} - f_{vw}$: How much **additional** flow we can still push directly along $vw$.
- $+ f_{wv}$: How much existing flow on the reverse edge $wv$ we can **cancel/push back**, which frees up an extra $f_{wv}$ units of net movement in the $v \to w$ direction.
- Because $(V, E)$ is symmetric, both $vw$ and $wv$ are guaranteed to be in $E$.
##### Lemma 2 — Characterization of Residual Capacities
A map $\overline{\gamma} \in \mathbb{N}_0^E$ represents the residual capacities of _some_ $st$-flow in $N$ **if and only if**:$$\forall vw \in E: \quad \overline{\gamma}_{vw} + \overline{\gamma}_{wv} = \gamma_{vw} + \gamma_{wv} \tag{22}$$$$\forall v \in V \setminus \{s, t\}: \quad \sum_{vw \in \{v\}\{v\}^c} (\gamma_{vw} - \overline{\gamma}_{vw}) = 0 \tag{23}$$In that case, the map $\hat{f} \in \mathbb{N}_0^E$ defined by$$\forall vw \in E: \quad \hat{f}_{vw} = \max\{0, \gamma_{vw} - \overline{\gamma}_{vw}\} \tag{24}$$is such a valid $st$-flow.
#### Why does Lemma 2 matter?
In the Ford-Fulkerson algorithm, we **never track or update $f$ directly**—we only maintain and update $\overline{\gamma}$. Lemma 2 guarantees that as long as our updates keep $\overline{\gamma} \ge 0$ and preserve Eqs. (22) and (23), $\overline{\gamma}$ always corresponds to a valid $st$-flow, which we can reconstruct at the very end using Eq. (24).
### 3. Augmenting Paths & Flow Updates
##### Lemma 3 - Augmenting Path
Let $\overline{\gamma}$ be the residual capacities of an $st$-flow $f$ in $N$. Let $p = (v_0w_0, \dots, v_{n-1}w_{n-1})$ be a simple path in $(V, E)$ from $s$ to $t$ such that every edge along $p$ has **strictly positive** residual capacity:$$\forall j \in \{0, \dots, n-1\}: \quad \overline{\gamma}_{v_jw_j} > 0$$Such a path is called an **augmenting path** of $f$.

Let the bottleneck (minimum residual capacity along $p$) be:$$\delta := \min_{j \in n} \overline{\gamma}_{v_jw_j} \tag{25}$$Update the residual capacities to $\overline{\gamma}' \in \mathbb{N}_0^E$ via:$$\forall vw \in E: \quad \overline{\gamma}'_{vw} = \begin{cases} \overline{\gamma}_{vw} - \delta & \text{if } vw \in p(n) \\ \overline{\gamma}_{vw} + \delta & \text{if } wv \in p(n) \\ \overline{\gamma}_{vw} & \text{otherwise} \end{cases} \tag{26}$$Then $\overline{\gamma}'$ are the residual capacities of a valid $st$-flow $f'$ in $N$ whose total flow value strictly increases by $\delta$:$$\varphi'_s = \varphi_s + \delta$$
#### Proof Idea
By Lemma 2, we only need to check that $\overline{\gamma}' \ge 0$ and satisfies Eqs. (22) and (23):
1. **Non-negativity:** Since $\delta$ is the minimum residual capacity on $p$, subtracting $\delta$ keeps every edge $\ge 0$.
2. **Eq. (22):** For every edge $vw$ on $p$, $\overline{\gamma}'$ decreases by $\delta$ on $vw$ and increases by $\delta$ on $wv$, so their sum is unchanged.
3. **Eq. (23):** Every intermediate node $v_j$ on $p$ loses $\delta$ on its outgoing path edge $v_jw_j$ and gains $\delta$ on the reverse edge $v_jv_{j-1}$ pointing back to its predecessor—they cancel out, keeping the sum $0$.
4. **Flow value increase:** At the source $s$, only the first edge $sw_0$ changes (by $-\delta$). Since $\varphi_s = \sum_{sw \in \{s\}\{s\}^c} (\gamma_{sw} - \overline{\gamma}_{sw})$, the net flux from $s$ increases to $\varphi'_s = \varphi_s + \delta$.
## 6. Max-Flow / Min-Cut Theorem & Ford-Fulkerson
We now connect **Maximum $st$-Flow** back to **Minimum $st$-Cut**—and therefore back to our original **Smooth Pixel Classification** problem.
### 1. $st$-Cutsets, $st$-Cuts & Weak Duality
##### Definition 6 — $st$-Cutset and $st$-Cut:
Let $(V, E)$ be a directed graph with $s, t \in V$, $s \neq t$:
- A subset of nodes $X \subseteq V$ is an **$st$-cutset** iff $s \in X$ and $t \notin X$.
- A subset of edges $Y \subseteq E$ is an **$st$-cut** iff there exists an $st$-cutset $X$ such that $Y = XX^c = \{vw \in E \mid v \in X \wedge w \notin X\}$.
##### Definition 7 — Minimum $st$-Cut Restated:
With $X := \{v \in V \mid x_v = 0\}$ (so $s \in X$ and $t \notin X$), the minimum $st$-cut objective from Slide 6 is identically the sum of capacities crossing from $X$ to $X^c$:$$\sum_{vw \in E} \gamma_{vw}(1 - x_v) x_w = \sum_{vw \in XX^c} \gamma_{vw} \tag{27–29}$$
##### Lemma 4 — Weak Duality (Slide 23):
For _every_ network $N = (V, E, s, t, \gamma)$, _every_ $st$-flow $f$, and _every_ $st$-cutset $X \subseteq V$:$$\varphi_s \le \sum_{vw \in XX^c} \gamma_{vw} \tag{30}$$_Intuition:_ No matter how you route water from $s$ to $t$, the total flow leaving $s$ can **never exceed** the capacity of any cut separating $s$ from $t$.
##### Proof (5 lines — worth knowing for the exam):
$$\begin{aligned} \varphi_s &= \sum_{v \in X} \varphi_v && \text{(by flow conservation Eq. 17, since } s \in X \text{ and } t \notin X \text{)} \\ &= \varphi_X && \text{(by Lemma 1)} \\ &\le \varphi_X^+ && \text{(since } \varphi_X = \varphi_X^+ - \varphi_X^- \text{ and } \varphi_X^- \ge 0 \text{ because } f \ge 0 \text{)} \\ &= \sum_{vw \in XX^c} f_{vw} && \text{(by Definition 1, Eq. 12)} \\ &\le \sum_{vw \in XX^c} \gamma_{vw} && \text{(by capacity constraint Eq. 16)} \end{aligned}$$
### 2. The Max-Flow / Min-Cut Theorem
##### Theorem 1:
For any network $N = (V, E, s, t, \gamma)$ and any $st$-flow $f$ in $N$, the following three statements are **equivalent**:
1. There exists an $st$-cut whose capacity equals $\varphi_s$.
2. The $st$-flow $f$ is **optimal** (a maximum $st$-flow).
3. **No augmenting path** of $f$ exists.
##### Moreover (How to extract the Minimum $st$-Cut!):
If $f$ is optimal, let $S \subseteq V$ be the set of all nodes **reachable from $s$** by a directed path with strictly positive residual capacities ($\overline{\gamma}_e > 0$), including $s$ itself. Then:
- $S$ is an $st$-cutset whose cut $SS^c$ has **minimum capacity**.
- Setting $x_v = 0 \iff v \in S$ (and $x_v = 1$ otherwise) gives an **exact optimal solution** to the minimum $st$-cut problem.
#### Proof Sketch
- **$(1) \implies (2)$:** Immediate from Lemma 4 (if a flow achieves the upper bound of some cut, no flow can be larger).
- **$(2) \implies (3)$:** Immediate from Lemma 3 (if an augmenting path existed, we could increase $\varphi_s$ by $\delta \ge 1$, contradicting optimality).
- **$(3) \implies (1)$:** Suppose no augmenting path exists, and define $S$ as the set of nodes reachable from $s$ via edges with $\overline{\gamma}_e > 0$:
    - Since no augmenting path exists, $t$ is not reachable, so $t \notin S$ (hence $S$ is a valid $st$-cutset).
    - For every edge $vw \in SS^c$ leaving $S$, we must have $\overline{\gamma}_{vw} = 0$ (otherwise $w$ would also be reachable from $s$ and belong to $S$).
    - Therefore:$$\varphi_s = \sum_{v \in S} \varphi_v = \varphi_S = \sum_{vw \in SS^c} (f_{vw} - f_{wv}) = \sum_{vw \in SS^c} (\gamma_{vw} - \overline{\gamma}_{vw}) = \sum_{vw \in SS^c} \gamma_{vw}$$
    - Thus the cut $SS^c$ has capacity equal to $\varphi_s$, proving $(1)$ and simultaneously proving the **moreover** part.
### 3. The Ford-Fulkerson Algorithm & Correctness
##### Algorithm 1 — Ford and Fulkerson, 1956
```
Input:  Network N = (V, E, s, t, γ)
Output: f : E → ℕ₀

for all vw ∈ E:
    γ̄_vw := γ_vw

while ∃ augmenting path p = (v₀w₀, ..., v_{n-1}w_{n-1}) wrt. γ̄:
    δ := min_{j ∈ n} γ̄_{v_j w_j}
    for all j ∈ n:
        γ̄_{v_j w_j} := γ̄_{v_j w_j} - δ
        γ̄_{w_j v_j} := γ̄_{w_j v_j} + δ

for all vw ∈ E:
    f_vw := max{0, γ_vw - γ̄_vw}
```
##### Theorem 2 — Termination and Optimality
Algorithm 1 terminates, and its output $f$ is a maximum $st$-flow in $N$.
- **Why it terminates:**
    - Because $\gamma \in \mathbb{N}_0^E$, every positive residual capacity is an integer $\ge 1$, so every augmenting path increases $\varphi_s$ by $\delta \ge 1$ (Lemma 3).
    - By Lemma 4 (using the trivial cut $X = \{s\}$), $\varphi_s$ is upper-bounded by $\sum_{vw \in \{s\}\{s\}^c} \gamma_{vw} < \infty$.
    - Thus, the `while` loop can run only finitely many times.
- **Why it is optimal:**
    - Initially $\overline{\gamma} = \gamma$ (residual capacities of the zero flow $f = 0$). By Lemma 3, $\overline{\gamma}$ remains the residual capacities of a valid $st$-flow after every iteration, so the final $f$ reconstructed via Lemma 2 is a valid $st$-flow.
    - When the `while` loop ends, no augmenting path exists. By Theorem 1 ($(3) \implies (2)$), $f$ is a maximum $st$-flow.
### 4. Closing the Loop: End-to-End Pipeline for Pixel Classification
1. Formulate binary **Smooth Pixel Classification** (Eq. 2) with unary costs $c_v \in \mathbb{R}$ and non-negative pairwise penalties $c'_{\{v,w\}} \ge 0$.
2. Construct the equivalent **Minimum $st$-Cut** network $N = (V', E', s, t, \gamma)$ (Eqs. 7–11), making it symmetric by adding zero-capacity reverse edges.
3. Run **Ford-Fulkerson** (Algorithm 1) on $N$ to obtain the final residual capacities $\overline{\gamma}$.
4. Find the set $S$ of all nodes reachable from $s$ using only edges with $\overline{\gamma}_e > 0$ (e.g., via BFS/DFS).
5. Output the **exact global optimum** $y^* \in \{0,1\}^V$ by setting $y^*_v = 0$ if $v \in S$, and $y^*_v = 1$ if $v \notin S$.
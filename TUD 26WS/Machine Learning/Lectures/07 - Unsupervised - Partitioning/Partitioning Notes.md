Source: [[ML Partitioning.pdf|ML Partitioning slides]]

## 1. Partitions, Equivalence Relations, and Transitivity Inequalities

**Goal:** Partition a finite set $A$ into subsets **without** knowing the number, size, or any other property of the subsets in advance. This is formulated as an **unsupervised learning problem** with respect to **constrained data**.

### Core Definitions

- **Partition:** A partition $\Pi \subseteq 2^A$ of a finite set $A$ is a collection of **non-empty**, **pairwise disjoint** subsets of $A$ whose **union equals $A$**.
- **Equivalence relation:** A binary relation $\equiv\ \subseteq A \times A$ that is:
  - **reflexive** ($a \equiv a$),
  - **symmetric** ($a \equiv b \implies b \equiv a$), and
  - **transitive** ($a \equiv b \wedge b \equiv c \implies a \equiv c$).

### Bijection and Linear Characterization

For any partition $\Pi$ of $A$, define the induced binary relation $\equiv_\Pi$ by:

$$
\forall a, a' \in A : \quad a \equiv_\Pi a' \iff \exists U \in \Pi : a \in U \wedge a' \in U.
$$

- **Bijection Lemma:** $\equiv_\Pi$ is an equivalence relation on $A$, and the map $\Pi \mapsto \equiv_\Pi$ is a **bijection** between all partitions of $A$ and all equivalence relations on $A$.
- **Characterization Lemma:** Let $\binom{A}{2}$ be the set of all unordered pairs $\{a, b\}$ of distinct elements in $A$ (size $\frac{\lvert A \rvert(\lvert A \rvert - 1)}{2}$). Relating $\equiv$ to $y : \binom{A}{2} \to \{0, 1\}$ via $y_{\{a, b\}} = 1 \iff a \equiv b$, equivalence relations on $A$ are characterized precisely by the linear **transitivity (triangle) inequalities**:

$$
\forall a \in A\ \forall b \in A \setminus \{a\}\ \forall c \in A \setminus \{a, b\} : \quad y_{\{a, b\}} + y_{\{b, c\}} - 1 \le y_{\{a, c\}}.
$$

- **Why only transitivity?** Reflexivity needs no variable, and symmetry is built into using **unordered** pairs $\{a, b\} = \{b, a\}$. For a fixed ordered triple $(a, b, c)$, the **only** combination in $\{0, 1\}^3$ that violates the inequality is $(y_{\{a,b\}}, y_{\{b,c\}}, y_{\{a,c\}}) = (1, 1, 0)$.

### Encoding as Constrained Data

Partitioning fits directly into the Lecture 06 framework $T = (S, X, x, \mathcal{Y})$:

- **Samples (pairs of elements):** $S = \binom{A}{2}$.
- **Feasible labelings:**
  $$
  \mathcal{Y} = \left\{ y : \binom{A}{2} \to \{0, 1\} \;\middle|\; \forall a \in A\ \forall b \in A \setminus \{a\}\ \forall c \in A \setminus \{a, b\} : y_{\{a,b\}} + y_{\{b,c\}} - 1 \le y_{\{a,c\}} \right\}.
  $$
- **Attributes and linear scoring model:** For a finite non-empty set of attributes $V$, let $X = \mathbb{R}^V$, $\Theta = \mathbb{R}^V$, and
  $$
  f_\theta(\hat{x}) = \sum_{v \in V} \theta_v \hat{x}_v = \langle \theta, \hat{x} \rangle.
  $$

_Watch out:_ Why is this **unsupervised** under Lecture 06's definition? Do not just say "pairs are flexible" — exhibit the two extreme feasible partitions: the **finest partition** $\Pi_0 = \{\{a\} \mid a \in A\}$ gives $y_s = 0$ for all $s \in S$, and the **coarsest partition** $\Pi_1 = \{A\}$ gives $y_s = 1$ for all $s \in S$. Hence every pair can take both $0$ and $1$.

---

## 2. Probabilistic Graphical Model

### Variables and Factorization

```text
                       +-------------------+
                       |        (Xs)       |
                       |         |         |
  +--------------+     |         v         |
  |    (Θv) -----+-----+----->  (Ys)       |
  |              |     |         |         |
  |    v ∈ V     |     |         |   s ∈ S |
  +--------------+     +---------|---------+
                                 v
                                (Z)
```

- $X_s$: random attribute vector $x_s \in \mathbb{R}^V$ of pair $s = \{a, b\} \in S$.
- $Y_s$: binary random decision $y_s \in \{0, 1\}$ of joining $\{a, b\} = s$.
- $\Theta_v$: real parameter $\theta_v \in \mathbb{R}$ for attribute $v \in V$.
- $Z$: random variable taking value $\mathcal{Z} \subseteq \{0, 1\}^S$ (set of feasible decisions; for partitioning, $Z = \mathcal{Y}$). $Z$ sits **outside** the plate because feasibility couples all $Y_s$ globally.

The assumed joint factorization is:

$$
P(X, Y, Z, \Theta) = P(Z \mid Y) \prod_{s \in S} P(Y_s \mid X_s, \Theta) \prod_{v \in V} P(\Theta_v) \prod_{s \in S} P(X_s).
$$

### Supervised Learning vs. Inference Posteriors

1. **Supervised learning (inferring $\Theta$ given $X, Y, Z$):**
   Because $Z$ depends only on $Y$ (conditionally independent of $X$ given $Y$), $P(Z \mid X, Y) = P(Z \mid Y)$ cancels between numerator and denominator. Dropping factors independent of $\Theta$:
   $$
   \begin{aligned}
   P(\Theta \mid X, Y, Z)
   &= \frac{P(Z \mid Y)\, P(Y \mid X, \Theta)\, P(X)\, P(\Theta)}{P(Z \mid X, Y)\, P(X, Y)} \\
   &= \frac{P(Y \mid X, \Theta)\, P(X)\, P(\Theta)}{P(X, Y)} \\
   &\propto P(Y \mid X, \Theta)\, P(\Theta) = \prod_{s \in S} P(Y_s \mid X_s, \Theta) \prod_{v \in V} P(\Theta_v).
   \end{aligned}
   $$
   **Key consequence:** The global constraint $Z = \mathcal{Y}$ **disappears completely** during supervised training; learning $\Theta$ decouples across individual pairs!

2. **Inference (inferring $Y$ given $X, Z, \Theta$):**
   Dropping factors independent of $Y$ ($P(X)$, $P(\Theta)$, $P(X, Z, \Theta)$), the factor $P(Z \mid Y)$ **depends on $Y$ and stays**:
   $$
   \begin{aligned}
   P(Y \mid X, Z, \Theta)
   &= \frac{P(Z \mid Y)\, P(Y \mid X, \Theta)\, P(X)\, P(\Theta)}{P(X, Z, \Theta)} \\
   &\propto P(Z \mid Y)\, P(Y \mid X, \Theta) = P(Z \mid Y) \prod_{s \in S} P(Y_s \mid X_s, \Theta).
   \end{aligned}
   $$
   **Key consequence:** The constraint $y \in \mathcal{Y}$ remains active and couples all pairwise decisions during inference.

---

## 3. Specific Distributions → Logistic Regression & Set Partition Problem

### Chosen Distributions

| Factor | Distribution | Formula |
| --- | --- | --- |
| $p_{Y_s \mid X_s, \Theta}$ | **Sigmoid** (base $2$) | $p_{Y_s \mid X_s, \Theta}(1) = \dfrac{1}{1 + 2^{-f_\theta(x_s)}}$, so $p_{Y_s \mid X_s, \Theta}(y_s) = \dfrac{2^{y_s f_\theta(x_s)}}{1 + 2^{f_\theta(x_s)}}$ |
| $p_{\Theta_v}$ | **Normal** ($\sigma \in \mathbb{R}^+$) | $p_{\Theta_v}(\theta_v) = \dfrac{1}{\sigma\sqrt{2\pi}} e^{-\theta_v^2 / (2\sigma^2)}$ |
| $p_{Z \mid Y}$ | **Uniform on subset** | $p_{Z \mid Y}(\mathcal{Z}, y) \propto 1$ if $y \in \mathcal{Z}$, else $0$ |

### Two Main Lemmas (via $-\log_2$)

1. **Supervised Learning = $l_2$-Regularized Logistic Regression (Convex):**
   $$
   \operatorname*{argmax}_{\theta \in \mathbb{R}^V} p_{\Theta \mid X, Y, Z}(\theta, x, y, \mathcal{Y}) = \operatorname*{argmin}_{\theta \in \mathbb{R}^V} \sum_{s \in S} \Big( -y_s f_\theta(x_s) + \log\big(1 + 2^{f_\theta(x_s)}\big) \Big) + \frac{\log e}{2\sigma^2} \|\theta\|_2^2.
   $$
   Here $\log$ is base $2$.

   _Watch out:_ The $l_2$ regularization term $\frac{\log e}{2\sigma^2}\|\theta\|_2^2$ comes directly from taking $-\log_2$ of the **Normal prior** $\prod_{v \in V} p_{\Theta_v}(\theta_v)$. Because $\sigma^2$ is in the **denominator**, a **smaller** $\sigma$ produces **stronger** regularization (narrower bell curve around $0$).

2. **Inference = Set Partition Problem (NP-hard):**
   With $\theta$ fixed, $\log(1 + 2^{f_\theta(x_s)})$ does not depend on $y$ and drops out, while $p_{Z \mid Y}(\mathcal{Y}, y)$ enforces $y \in \mathcal{Y}$:
   $$
   \begin{aligned}
   \operatorname*{argmin}_{y : \binom{A}{2} \to \{0, 1\}} \quad & \sum_{\{a, b\} \in S} \big(-\langle \theta, x_{\{a, b\}} \rangle\big)\, y_{\{a, b\}} \\
   \text{subject to} \quad & \forall a \in A\ \forall b \in A \setminus \{a\}\ \forall c \in A \setminus \{a, b\} : \quad y_{\{a, b\}} + y_{\{b, c\}} - 1 \le y_{\{a, c\}}.
   \end{aligned}
   $$
   - **Theorem:** The **set partition problem** is **NP-hard** (Chopra & Rao 1993, Bansal et al. 2004, Demaine et al. 2006).
   - **Sign check:** If $\langle \theta, x_{\{a,b\}} \rangle > 0$, then $p(y_{\{a,b\}} = 1) > 0.5$ and the cost $c_{\{a,b\}} = -\langle \theta, x_{\{a,b\}} \rangle < 0$, so minimizing $\sum c_{\{a,b\}} y_{\{a,b\}}$ prefers joining ($y_{\{a,b\}} = 1$).

---

## 4. Local Search Algorithms

Define the pairwise cost $c_{\{a, a'\}} := -\langle \theta, x_{\{a, a'\}} \rangle$ and linear objective $\varphi(y) := \sum_{\{a, a'\} \in S} c_{\{a, a'\}}\, y_{\{a, a'\}}$. For a partition $\Pi$, $\varphi(y^\Pi)$ equals the sum of costs of all **intra-subset pairs**.

### 4.1 Greedy Joining (`greedy-joining`)

- **Operator:** For distinct $B, C \in \Pi$, merge them into one subset:
  $$
  \operatorname{join}_{BC}[\Pi] = (\Pi \setminus \{B, C\}) \cup \{B \cup C\}.
  $$
  The cost change is the sum over **all** cross-pairs between $B$ and $C$:
  $$
  \Delta \varphi = \varphi(y^{\operatorname{join}_{BC}[\Pi]}) - \varphi(y^\Pi) = \sum_{b \in B} \sum_{c \in C} c_{\{b, c\}}.
  $$
- **Algorithm:** Typically starts from the **finest partition** $\Pi_0 = \{\{a\} \mid a \in A\}$ ($\varphi = 0$). Repeatedly pick $\{B, C\} \in \binom{\Pi}{2}$ minimizing $\Delta \varphi$; if $\Delta \varphi < 0$, apply the join and recurse; otherwise stop.
- **Limitation:** Subsets can only grow (number of subsets strictly decreases by $1$ each step) — early bad merges can never be undone.

### 4.2 Greedy Moving (`greedy-moving`)

- **Operator:** Move a single element $a \in A$ (currently in subset $W$) to target $U \in \Pi \cup \{\emptyset\}$ (where $U = \emptyset$ creates a new singleton $\{a\}$):
  $$
  \operatorname{move}_{aU}[\Pi] = \big(\Pi \setminus \{U\} \setminus \{W \in \Pi \mid a \in W\}\big) \cup \{U \cup \{a\}\} \cup \bigcup_{\{W \in \Pi \mid a \in W \wedge \{a\} \neq W\}} \{W \setminus \{a\}\}.
  $$
  When $U \neq W$, the cost change equals newly added edges minus broken edges:
  $$
  \Delta \varphi = \varphi(y^{\operatorname{move}_{aU}[\Pi]}) - \varphi(y^\Pi) = \sum_{u \in U} c_{\{a, u\}} - \sum_{w \in W \setminus \{a\}} c_{\{a, w\}}.
  $$
- **Algorithm:** Starts from any partition (e.g., the fixed point of `greedy-joining`). Repeatedly pick $(a, U) \in A \times (\Pi \cup \{\emptyset\})$ minimizing $\Delta \varphi$; if $\Delta \varphi < 0$, apply the move and recurse; otherwise stop.
- **Flexibility:** Can increase the number of subsets (moving $a$ to $\emptyset$), decrease it (emptying a singleton $\{a\}$), or keep it constant.

_Watch out:_
1. **Counting all affected edges:** Joining $B$ and $C$ activates **all** $\lvert B \rvert \cdot \lvert C \rvert$ cross-pairs. Moving $a$ from $W$ to $U$ breaks all edges $\{a, w\}$ for $w \in W \setminus \{a\}$ and activates all edges $\{a, u\}$ for $u \in U$ — do not miss edges!
2. **Why $\{a\} \neq W$ in $\operatorname{move}_{aU}[\Pi]$?** If $W = \{a\}$ is a singleton, omitting $\{a\} \neq W$ would insert $W \setminus \{a\} = \emptyset$ into $\Pi$, violating the requirement that a partition contains only **non-empty** subsets.

### 4.3 Greedy Moving with Kernighan–Lin (`greedy-moving-kl`)

- **Motivation:** Both `greedy-joining` and `greedy-moving` terminate as soon as no single step has $\Delta \varphi < 0$, getting stuck in suboptimal local minima where a temporary cost increase ($\delta_1 > 0$) would unlock a much larger decrease later ($\delta_2 \ll 0$).
- **Algorithm (one outer pass from $\Pi_0 = \Pi$):**
  1. Set $\delta_0 := 0$, $A_0 := A$, $t := 0$.
  2. **Build sequence of $\lvert A \rvert$ tentative moves** (`repeat ... until` $A_t = \emptyset$):
     - Pick the best move $(a_t, U_t)$ among unmoved elements $a \in A_t$ minimizing $\varphi(y^{\operatorname{move}_{aU}[\Pi_t]}) - \varphi(y^{\Pi_t})$ — **even if $\delta_{t+1} \ge 0$**.
     - Set $\Pi_{t+1} := \operatorname{move}_{a_t U_t}[\Pi_t]$ and $\delta_{t+1} := \varphi(y^{\Pi_{t+1}}) - \varphi(y^{\Pi_t})$.
     - **Lock $a_t$:** $A_{t+1} := A_t \setminus \{a_t\}$, $t := t + 1$.
  3. **Pick optimal prefix:**
     $$
     \hat{t} := \min \operatorname*{argmin}_{t' \in \{0, \dots, \lvert A \rvert\}} \sum_{\tau = 0}^{t'} \delta_\tau.
     $$
  4. **Commit or stop:** If $\sum_{\tau = 0}^{\hat{t}} \delta_\tau < 0$, recurse on $\Pi_{\hat{t}}$; otherwise terminate and return $\Pi$.

- **Why lock each moved element ($A_{t+1} := A_t \setminus \{a_t\}$)?**
  1. **Prevents oscillation / infinite loops:** Without locking, after an uphill move ($\delta_1 > 0$, e.g. $+1$), the greedy choice on the next step could immediately bounce $a_t$ right back ($\delta_2 = -\delta_1 < 0$, e.g. $-1$), cycling forever.
  2. **Guarantees finite termination:** Removing $a_t$ from $A_t$ ensures each inner pass executes exactly $\lvert A \rvert$ tentative moves.
- **Worked prefix example:** Suppose $\lvert A \rvert = 4$ with step changes $(\delta_0, \delta_1, \delta_2, \delta_3, \delta_4) = (0, +2, -6, +3, -2)$. Cumulative sums are $(0, +2, -4, -1, -3)$, so $\hat{t} = 2$ (cumulative change $-4 < 0$): KL commits $\Pi_2$ and recurses on $\Pi_2$.

_Watch out:_ On Slide 19/20, the printed line $\delta_{t+1} := \varphi(y^{\Pi_{t+1}}) - \varphi(y^{\Pi_t}) < 0$ has a copy-paste typo (`< 0` should not be there, because KL explicitly allows uphill moves $\delta_{t+1} \ge 0$). Also, in practice, candidate target subsets come from the current partition $\Pi_t \cup \{\emptyset\}$.

---

## Comparison of Local Search Algorithms

| Algorithm | Move type | Can change $\lvert \Pi \rvert$? | Escapes 1-step local minima? |
| --- | --- | --- | --- |
| `greedy-joining` | Merge two subsets $B, C$ | Only decreases by $1$ | No |
| `greedy-moving` | Move single element $a \to U$ | Increases, decreases, or unchanged | No |
| `greedy-moving-kl` | Best prefix of $\lvert A \rvert$ locked moves | Increases, decreases, or unchanged | Yes (allows temporary $\delta > 0$) |

---

## Key Takeaways

- Partitioning a set $A$ without knowing $k$ reduces to unsupervised learning on constrained data with $S = \binom{A}{2}$ and transitivity inequalities $y_{\{a,b\}} + y_{\{b,c\}} - 1 \le y_{\{a,c\}}$.
- In the graphical model, $P(Z \mid Y)$ cancels in **supervised learning** (yielding convex $l_2$-regularized logistic regression on pairs) but stays in **inference** (yielding the **NP-hard set partition problem**).
- Three progressive local search heuristics tackle inference: `greedy-joining` → `greedy-moving` → `greedy-moving-kl` (Kernighan–Lin).

Source: [[ML Unsupervised learning.pdf|ML Unsupervised Learning slides]]

## 1. Constrained Data

Previously, learning and inference used different data formats:
- **Supervised learning** used labeled data $(S, X, x, y)$, where every sample $s \in S$ has one fixed label $y_s \in \{0, 1\}$.
- **Unconstrained inference** used unlabeled data $(S, X, x)$, where no label is given and every labeling $y : S \to \{0, 1\}$ is feasible.

To handle missing labels during learning and structural constraints during inference, both problems are unified using **constrained data**.

### Definition

For:
- any finite, non-empty set $S$ (**set of samples**),
- any non-empty set $X$ (**attribute space**),
- any map $x : S \to X$ (assigning feature $x_s$ to sample $s$),
- any non-empty set $\mathcal{Y} \subseteq \{0, 1\}^S$ (**set of feasible labelings**),

the tuple $T = (S, X, x, \mathcal{Y})$ is called **constrained data**.

Here $\{0, 1\}^S$ denotes the set of all functions $y : S \to \{0, 1\}$, so $|\{0, 1\}^S| = 2^{|S|}$ and $1 \le |\mathcal{Y}| \le 2^{|S|}$.

### Special Cases of $\mathcal{Y}$

| Feasible set $\mathcal{Y}$                                        | Meaning                                                                                                                  |
| ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| $\mathcal{Y} = \{0, 1\}^S$                                        | **Unlabeled data** (no constraints; all $2^{\lvert S \rvert}$ labelings are allowed)                                     |
| $\lvert \mathcal{Y} \rvert = 1$, i.e. $\mathcal{Y} = \{\hat{y}\}$ | **Labeled data** (every sample's label is fixed)                                                                         |
| Non-trivial $\mathcal{Y} \subsetneq \{0, 1\}^S$                   | Encodes **finite structures**: maps (classification), equivalence relations (clustering/partitioning), orders (ordering) |

_Watch out:_ $\mathcal{Y} = \emptyset$ does **not** mean "unlabeled data". Unlabeled data has the **largest** feasible set $\mathcal{Y} = \{0, 1\}^S$. Empty $\mathcal{Y} = \emptyset$ would mean contradictory constraints with zero feasible solutions (an infeasible optimization problem), which is excluded by definition.

---

## 2. The Learning and Inference Problem

### Definition

Given:
- constrained data $T = (S, X, x, \mathcal{Y})$,
- a non-empty parameter space $\Theta \neq \emptyset$ and function family $f : \Theta \to \mathbb{R}^X$,
- a **regularizer** $R : \Theta \to \mathbb{R}_0^+$,
- a **loss function** $L : \mathbb{R} \times \{0, 1\} \to \mathbb{R}_0^+$,
- a **regularization parameter** $\lambda \in \mathbb{R}_0^+$,

the **learning and inference problem** is

$$
\min_{y \in \mathcal{Y}} \inf_{\theta \in \Theta} \quad \lambda R(\theta) + \frac{1}{|S|} \sum_{s \in S} L(f_\theta(x_s), y_s).
$$

A feasible solution consists of **both** a feasible labeling $y \in \mathcal{Y}$ and a parameter vector $\theta \in \Theta$.

- **Why $\min$ over $\mathcal{Y}$ but $\inf$ over $\Theta$?** Because $S$ is finite and $\mathcal{Y}$ is non-empty, $\mathcal{Y}$ is finite and non-empty, so a minimizer $y^* \in \mathcal{Y}$ is guaranteed to exist. In contrast, $\Theta$ can be infinite (e.g. $\mathbb{R}^d$), where the infimum may not be attained by any finite $\theta$ (e.g. logistic regression on linearly separable data with $\lambda = 0$).

### Two Special Cases

1. **Supervised learning problem** ($\mathcal{Y} = \{\hat{y}\}$ is a singleton): only $\theta$ is optimized.
   $$
   \inf_{\theta \in \Theta} \quad \lambda R(\theta) + \frac{1}{|S|} \sum_{s \in S} L(f_\theta(x_s), \hat{y}_s).
   $$
2. **Inference problem** ($\Theta = \{\hat{\theta}\}$ is a singleton): only $y$ is optimized.
   $$
   \min_{y \in \mathcal{Y}} \quad \sum_{s \in S} L(f_{\hat{\theta}}(x_s), y_s).
   $$
   Dropping the $y$-independent additive constant $\lambda R(\hat{\theta})$ and the positive scalar $\frac{1}{|S|} > 0$ changes the optimal value but leaves the optimal labeling $y^*$ ($\operatorname{argmin}$) unchanged. (Multiplying by a negative constant would reverse the ordering and is not allowed.)

---

## 3. Semi-Supervised vs. Unsupervised Learning

Both are defined purely in terms of whether any sample's label is fixed across all feasible labelings in $\mathcal{Y}$:

- **Semi-supervised learning** (some labels are fixed):
  $$
  \exists s \in S\ \exists b \in \{0, 1\}\ \forall y \in \mathcal{Y} : \quad y_s = b.
  $$
- **Unsupervised learning** (no label is fixed):
  $$
  \forall s \in S\ \forall b \in \{0, 1\}\ \exists y \in \mathcal{Y} : \quad y_s = b.
  $$

### Key Structural Observations

- **Exact logical negation:** Negating the semi-supervised condition gives $\forall s \in S\ \forall b \in \{0, 1\}\ \exists y \in \mathcal{Y} : y_s \neq b$. Because $b$ ranges over both values in $\{0, 1\}$, this is equivalent to the unsupervised condition. Every instance is therefore **either** semi-supervised **or** unsupervised.
- **Supervised $\subseteq$ Semi-supervised:** When $\mathcal{Y} = \{\hat{y}\}$, every sample's label is fixed, so the semi-supervised condition holds for every $s \in S$.
- **Constrained unsupervised learning:** Unsupervised learning does **not** require $\mathcal{Y} = \{0, 1\}^S$. For example, on $S = \{s_1, s_2\}$, $\mathcal{Y} = \{(0, 1), (1, 0)\}$ enforces $y_{s_1} \neq y_{s_2}$, yet every sample can take both $0$ and $1$, so it is unsupervised.

_Watch out:_ Do not confuse $|\mathcal{Y}| = 1$ with "no labels fixed". One element $\hat{y} \in \mathcal{Y}$ is a complete vector fixing **all** sample labels (`supervised`, hence a special case of `semi-supervised`). An `unsupervised` problem must have $|\mathcal{Y}| \ge 2$ so every sample can take both $0$ and $1$.

### Worked Mini-Example

Let $S = \{s_1, s_2, s_3\}$ and $\mathcal{Y} = \{(0, 0, 1),\ (1, 0, 0),\ (1, 0, 1)\}$.
- $s_1$ takes both $0$ and $1$; $s_3$ takes both $0$ and $1$.
- $s_2$ takes $0$ in every $y \in \mathcal{Y}$.
- Therefore the witness $s = s_2, b = 0$ satisfies the semi-supervised definition.

---

## 4. Linearizing the Inference Problem

Because each $y_s \in \{0, 1\}$ is binary, the inference objective can always be rewritten as an equivalent **linear** objective in $y$:

$$
\begin{aligned}
\operatorname*{argmin}_{y \in \mathcal{Y}} \quad & \sum_{s \in S} L(f_{\hat{\theta}}(x_s), y_s) \\
= \operatorname*{argmin}_{y \in \mathcal{Y}} \quad & \sum_{s \in S} \Big( y_s\, L(f_{\hat{\theta}}(x_s), 1) + (1 - y_s)\, L(f_{\hat{\theta}}(x_s), 0) \Big) \\
= \operatorname*{argmin}_{y \in \mathcal{Y}} \quad & \sum_{s \in S} y_s \underbrace{\Big( L(f_{\hat{\theta}}(x_s), 1) - L(f_{\hat{\theta}}(x_s), 0) \Big)}_{=:\, c_s} \\
= \operatorname*{argmin}_{y \in \mathcal{Y}} \quad & \sum_{s \in S} c_s y_s.
\end{aligned}
$$

- **Step 1 → 2:** Binary indicator trick. Setting $y_s = 1$ selects $L(f_{\hat{\theta}}(x_s), 1)$; setting $y_s = 0$ selects $L(f_{\hat{\theta}}(x_s), 0)$.
- **Step 2 → 3:** Expanding $(1 - y_s) L(f_{\hat{\theta}}(x_s), 0)$ produces the additive term $\sum_{s \in S} L(f_{\hat{\theta}}(x_s), 0)$, which does not depend on $y$ and is dropped without changing $\operatorname{argmin}$.
- **Meaning of $c_s$:** $c_s$ is the net change in loss when choosing $y_s = 1$ instead of $y_s = 0$.
  - $c_s < 0 \implies L(\cdot, 1) < L(\cdot, 0)$ (unconstrained minimizer sets $y_s = 1$, contributing $c_s < 0$).
  - $c_s > 0 \implies L(\cdot, 1) > L(\cdot, 0)$ (unconstrained minimizer sets $y_s = 0$, contributing $0$).

_Watch out:_
1. When expanding $(1 - y_s) L(f_{\hat{\theta}}(x_s), 0)$, the dropped constant is $\sum_{s \in S} L(f_{\hat{\theta}}(x_s), 0)$ — not just $1$.
2. When minimizing $c_s y_s$ with $c_s < 0$, picking $y_s = 1$ gives $c_s < 0$, which is **smaller** than $0$ (from $y_s = 0$).

### Why Inference Can Still Be Hard

- **Unconstrained ($\mathcal{Y} = \{0, 1\}^S$):** Even though $|\mathcal{Y}| = 2^{|S|}$ is as large as possible, inference is trivial in $O(|S|)$ time because each $y_s$ can be chosen independently using the sign of $c_s$.
- **Constrained ($y \in \mathcal{Y} \subsetneq \{0, 1\}^S$):** Even with a fixed supervised parameter $\hat{\theta}$ and a linear objective $\sum c_s y_s$, the constraint $y \in \mathcal{Y}$ **couples** the variables $y_s$ together. Decisions can no longer be made independently, while $|\mathcal{Y}|$ can still grow exponentially in $|S|$ (bounded by $2^{|S|}$), making inference a non-trivial — often NP-hard — combinatorial optimization problem.

_Watch out:_ The number of feasible labelings is $|\mathcal{Y}| \le 2^{|S|}$ (exponential in $|S|$), **not** $2^{|\mathcal{Y}|}$. And a large $|\mathcal{Y}|$ alone does not cause hardness — **variable coupling** from $y \in \mathcal{Y}$ does.

---

## Key Takeaways

- Constrained data $T = (S, X, x, \mathcal{Y})$ unifies supervised, semi-supervised, unsupervised learning, and structured inference.
- Semi-supervised ($\exists s\,\exists b\,\forall y : y_s = b$) and unsupervised ($\forall s\,\forall b\,\exists y : y_s = b$) partition all instances; supervised learning ($|\mathcal{Y}| = 1$) is a special case of semi-supervised learning.
- Any binary inference problem $\min_{y \in \mathcal{Y}} \sum_s L(f_{\hat{\theta}}(x_s), y_s)$ reduces to minimizing a linear objective $\sum_{s \in S} c_s y_s$ over $y \in \mathcal{Y}$.
- This linear-objective-over-$\mathcal{Y}$ form is the foundation for upcoming lectures on **Partitioning**, **Clustering (Multicut)**, and **Ordering**.

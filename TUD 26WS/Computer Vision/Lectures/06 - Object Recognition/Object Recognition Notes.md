## 1. Single Object Recognition (SOR)
### 1. Intuition & Motivation
Given a finite set of **image points** $D$ (e.g., detected body parts) and a template model of a **single** object with a finite set of **object points** $V$ (e.g., head, shoulders, foot), the goal is to decide which image point is an occurrence of which object point.

Real images introduce two imperfections that forbid a strict one-to-one bijection:
- **Clutter:** Not every image point is an occurrence of an object point (false detections or background points in $D$ must be left unassigned).
- **Occlusion:** Not every object point needs to occur in the image (missing or occluded parts in $V$ must be allowed to stay unmatched).
### 2. Formal Definitions
#### Feasible Set (Slide 4)
Let $D \neq \emptyset$ and $V \neq \emptyset$ be finite sets. Encode a matching by a binary vector $x \in \{0, 1\}^{D \times V}$, where $x_{dv} = 1$ **iff** object point $v \in V$ is matched to image point $d \in D$. The feasible set is:
$$X_{DV}^{\text{SOR}} := \left\{ x \in \{0, 1\}^{D \times V} \;\middle\vert{}\; \forall v \in V : \sum_{d \in D} x_{dv} \le 1 \;\wedge\; \forall d \in D : \sum_{v \in V} x_{dv} \le 1 \right\}$$
- $\forall v \in V : \sum_{d \in D} x_{dv} \le 1$: every object point occurs **at most once** ($\sum = 0$ encodes occlusion).
- $\forall d \in D : \sum_{v \in V} x_{dv} \le 1$: every image point is an occurrence of **at most one** object point ($\sum = 0$ encodes clutter).

#### Partial Quadratic Assignment Problem (Slides 3, 5)
Fix a total order $<$ on $D$ and define the set of **ordered pairs** $D^2_< := \{(d, d') \in D^2 \mid d < d'\}$. Given **labeling costs** $c : D \times V \to \mathbb{R}$ and **assignment costs** $c' : D^2_< \times V^2 \to \mathbb{R}$, the **single object recognition problem** with respect to $D, V, c, c'$ is:
$$\min_{x \in X_{DV}^{\text{SOR}}} \left\{ \sum_{d \in D} \sum_{v \in V} c_{dv}\, x_{dv} \;+\; \sum_{(d, d') \in D^2_<} \sum_{v \in V} \sum_{v' \in V \setminus \{v\}} c'_{dd'vv'}\, x_{dv}\, x_{d'v'} \right\}$$
- **Distance-based pairwise cost (fixed scale, Slide 6):** If objects appear at the same scale and model distances $\delta_{\{v, v'\}} \in \mathbb{R}^+$ are known, one may set:
  $$c'_{dd'vv'} = \xi\Big(\lVert r_d - r_{d'} \rVert - \delta_{\{v, v'\}}\Big)$$
  where $r_d \in \mathbb{R}^2$ is the position of image point $d$, $\lVert \cdot \rVert : \mathbb{R}^2 \to \mathbb{R}_0^+$ is a norm (e.g., Euclidean norm $\lVert (a, b) \rVert_2 = \sqrt{a^2 + b^2}$), and $\xi : \mathbb{R} \to \mathbb{R}$ is a convex function with its minimum at $0$ ($\forall s \in \mathbb{R} : \xi(0) \le \xi(s)$) and $\xi(0) < 0$. Example: $\xi(s) = \lvert s \rvert - 2$.

#### Partial Cubic Assignment Problem (Scale Invariance, Slides 7–8)
Let $D^3_< := \{(d, d', d'') \in D^3 \mid d < d' < d''\}$ be the set of ordered triples, and let $c'' : D^3_< \times V^3 \to \mathbb{R}$. The **partial cubic assignment problem** is:
$$\min_{x \in X_{DV}^{\text{SOR}}} \left\{ \sum_{d \in D} \sum_{v \in V} c_{dv}\, x_{dv} \;+\; \sum_{(d, d', d'') \in D^3_<} \sum_{\substack{v, v', v'' \in V \\ \text{pairwise distinct}}} c''_{dd'd''vv'v''}\, x_{dv}\, x_{d'v'}\, x_{d''v''} \right\}$$
- **Scale-invariant ratio cost example (Slide 8):** For object points head $h$, shoulders $s$, hip $p$, define the model length ratio $\rho := \delta_{\{h, s\}} / \delta_{\{s, p\}}$. Then:
  $$c''_{dd'd''hsp} = \xi\left( \frac{\lVert r_d - r_{d'} \rVert}{\lVert r_{d'} - r_{d''} \rVert} - \rho \right)$$
  (and analogously for the other orderings of $h, s, p$). Angles or side ratios do not change under uniform scaling $r_d \mapsto \alpha r_d$ ($\alpha > 0$), removing the fixed-scale assumption.

#### Explicit Clutter Label $\epsilon$ (Slide 9)
Introduce an additional object point $\epsilon \notin V$ meaning *"not an occurrence of any object point"* (clutter), and set $V_\epsilon := V \cup \{\epsilon\}$. Then every image point matches **precisely one** element of $V_\epsilon$:
$$X_{DV}^{\text{SOR},\epsilon} := \left\{ x \in \{0, 1\}^{D \times V_\epsilon} \;\middle\vert{}\; \forall v \in V : \sum_{d \in D} x_{dv} \le 1 \;\wedge\; \forall d \in D : \sum_{v \in V_\epsilon} x_{dv} = 1 \right\}$$
- $X_{DV}^{\text{SOR}}$ and $X_{DV}^{\text{SOR},\epsilon}$ are in **one-to-one correspondence** via $x_{d\epsilon} = 1 - \sum_{v \in V} x_{dv}$.
- With $c_{d\epsilon} = 0$ and all assignment costs involving $\epsilon$ equal to $0$, the optimization problem is identical to the original one.
### 3. Symbol & Mechanism Breakdown
- **Why "partial quadratic"?** *Partial* because not every image point or object point needs to be assigned; *quadratic* because the objective contains products $x_{dv}\, x_{d'v'}$ of two binary variables.
- **Why fix a total order $<$ and use $D^2_<$?** So every unordered pair of distinct image points is counted **once** (no double-counting $(d, d')$ and $(d', d)$, and no self-pair $(d, d)$).
- **Why $v' \in V \setminus \{v\}$ (and pairwise distinct $v, v', v''$ in cubic)?** In $X_{DV}^{\text{SOR}}$, each object point occurs at most once. For $d \neq d'$, we can never have $x_{dv} = x_{d'v} = 1$, so repeated-label terms are always $0$.
- **Why require $\xi(0) < 0$?** Because $c_{dv}, c'_{dd'vv'}$ are minimized, negative costs represent **rewards** and positive costs represent **penalties**. If $\xi(0) \ge 0$ (and $c_{dv} \ge 0$), the empty solution $x = \mathbf{0}$ (cost $0$) would always beat matching a real object.
- **Symmetry of distance-based $c'$:** Because $\lVert r_d - r_{d'} \rVert$ is undirected and model distance $\delta_{\{v, v'\}}$ is indexed by the unordered set $\{v, v'\}$, we always have $c'_{dd'vv'} = c'_{dd'v'v}$.
- _Watch out:_ **Vector $x$ vs. points $d, v$:** $x \in \{0, 1\}^{D \times V}$ is the entire binary decision vector, not a single point. Never write "$x$ is matched to two objects" — state that image point $d$ is matched to two object points $v, v'$, violating $\sum_{v \in V} x_{dv} \le 1$. Also, $x = \mathbf{0} \in X_{DV}^{\text{SOR}}$ is feasible and means **both** that every $d \in D$ is clutter **and** that every $v \in V$ is occluded/absent.
- _Watch out:_ **Ordered pairs use parentheses:** Elements of $D^2_<$ are ordered pairs `(1, 2)`, **not** unordered sets `{1, 2}`. The order specifies which image point pairs with $v$ and which with $v'$ ($c'_{12hf}$ means $1 \mapsto h, 2 \mapsto f$).
- _Watch out:_ **Euclidean norm uses `+`, not `-`:** $\lVert r_d - r_{d'} \rVert_2 = \sqrt{(r_{d,1} - r_{d',1})^2 + (r_{d,2} - r_{d',2})^2}$.
- _Watch out:_ **$\forall v \in V$ vs. $\forall v \in V_\epsilon$ in $X_{DV}^{\text{SOR},\epsilon}$:** Expanding a universal quantifier *adds* constraints rather than relaxing them. Writing $\forall v \in V_\epsilon : \sum_{d \in D} x_{dv} \le 1$ would enforce $\sum_{d \in D} x_{d\epsilon} \le 1$, wrongly restricting the entire image to **at most one clutter point** (and making the feasible set empty whenever $\lvert D \rvert > \lvert V \rvert + 1$).
### 4. Concrete Worked Example (Feasibility, Quadratic Costs, Clutter Bijection & Scale Invariance)
#### Part A — Quadratic SOR with Clutter, Occlusion & $\epsilon$-Bijection
- **Model:** $V = \{h, f\}$ (head, foot), model distance $\delta_{\{h, f\}} = 4$.
- **Image:** $D = \{1, 2, 3\}$ with total order $1 < 2 < 3$, so $D^2_< = \{(1, 2), (1, 3), (2, 3)\}$.
- **Positions:** $r_1 = (0, 4)$, $r_2 = (3, 0)$, $r_3 = (0, 0)$ (forming a 3–4–5 right triangle).
- **Unary labeling costs:**

| $d$ | $c_{dh}$ | $c_{df}$ |
| --- | --- | --- |
| $1$ | $-3$ | $-1$ |
| $2$ | $0$ | $-2$ |
| $3$ | $+1$ | $-3$ |

- **Pairwise costs:** $c'_{dd'vv'} = \xi(\lVert r_d - r_{d'} \rVert_2 - \delta_{\{v, v'\}})$ with $\xi(s) = \lvert s \rvert - 2$.
  - $\lVert r_1 - r_3 \rVert_2 = \sqrt{0^2 + 4^2} = 4 \implies c'_{13hf} = c'_{13fh} = \lvert 4 - 4 \rvert - 2 = -2$.
  - $\lVert r_1 - r_2 \rVert_2 = \sqrt{(-3)^2 + 4^2} = \sqrt{25} = 5 \implies c'_{12hf} = c'_{12fh} = \lvert 5 - 4 \rvert - 2 = -1$.
  - $\lVert r_2 - r_3 \rVert_2 = \sqrt{3^2 + 0^2} = 3 \implies c'_{23hf} = c'_{23fh} = \lvert 3 - 4 \rvert - 2 = -1$.

Evaluating six representative assignments:
1. **Infeasible example** ($x_{1h} = 1, x_{1f} = 1$, others $0$): For $d = 1$, $\sum_{v \in V} x_{1v} = 1 + 1 = 2 > 1$. Violates the per-image-point constraint, so $x \notin X_{DV}^{\text{SOR}}$.
2. **Empty matching** ($x = \mathbf{0}$): Feasible; total cost $0$. Under the bijection $x_{d\epsilon} = 1 - \sum_{v \in V} x_{dv}$, we get $x_{1\epsilon} = x_{2\epsilon} = x_{3\epsilon} = 1$ (all image points are clutter, both object points occluded).
3. **Occlusion** ($x_{1h} = 1$, others $0$): Feasible; `foot` $f$ is occluded, points $2$ and $3$ are clutter. Cost $= c_{1h} = -3$. Under the bijection: $x_{1\epsilon} = 0$, $x_{2\epsilon} = 1$, $x_{3\epsilon} = 1$ (note $\sum_{d \in D} x_{d\epsilon} = 2 > 1$, which is allowed because $\epsilon \notin V$).
4. **Swapped labels** ($x_{1f} = 1, x_{3h} = 1$): Cost $= c_{1f} + c_{3h} + c'_{13fh} = (-1) + (+1) + (-2) = -2$. Same geometric reward ($-2$) due to symmetry, but penalized by poor unary appearance costs.
5. **Runner-up** ($x_{1h} = 1, x_{2f} = 1$, point $3$ clutter): Cost $= c_{1h} + c_{2f} + c'_{12hf} = (-3) + (-2) + (-1) = -6$.
6. **Optimal solution** ($x_{1h} = 1, x_{3f} = 1$, point $2$ clutter):
   $$c_{1h} + c_{3f} + c'_{13hf} = (-3) + (-3) + (-2) = -8$$
   Checking all remaining pairs ($1f,2h$: $-2$; $2h,3f$: $-4$; $2f,3h$: $-2$) and singletons (best: $-3$) confirms $x_{1h} = x_{3f} = 1$ is uniquely optimal.

#### Part B — Scale Invariance: Quadratic Failure vs. Cubic Success
- **Model:** $V = \{h, s, p\}$ with $\delta_{\{h, s\}} = 2$ and $\delta_{\{s, p\}} = 4$, so $\rho = \delta_{\{h, s\}} / \delta_{\{s, p\}} = 2/4 = 0.5$. Take $\xi(s) = \lvert s \rvert - 2$.
- **Image (scaled by $\alpha = 3$):** $r_1 = (0, 18)$, $r_2 = (0, 12)$, $r_3 = (0, 0)$, giving $\lVert r_1 - r_2 \rVert_2 = 6$ and $\lVert r_2 - r_{3} \rVert_2 = 12$.
- **Quadratic distance cost** on $(1, 2)$ for $(h, s)$:
  $$c'_{12hs} = \xi(6 - 2) = \lvert 4 \rvert - 2 = +2 \quad \text{(wrongly penalizes a true match)}$$
- **Cubic ratio cost** on $(1, 2, 3)$ for $(h, s, p)$:
  $$c''_{123hsp} = \xi\left(\frac{6}{12} - 0.5\right) = \lvert 0 \rvert - 2 = -2 \quad \text{(scale factor } 3 \text{ cancels; maximal reward)}$$

## 2. Multiple Object Recognition (MOR)
### 1. Intuition & Motivation
**Multiple object recognition** finds **any unknown number** ($0, 1, 2, \dots$) of occurrences of an object in an image (e.g., crowds of people or several plates on a table). Moving from SOR to MOR causes two structural changes:
1. **Repeated object points:** If there are three people, the object point `head` $h$ appears three times. We must **drop** the constraint $\forall v \in V : \sum_{d \in D} x_{dv} \le 1$.
2. **Grouping into instances:** Node labels alone cannot tell which `head` belongs to which `foot` (e.g., $\{1, 2\}, \{3, 4\}$ vs. crosswise $\{1, 4\}, \{2, 3\}$). We reuse the **multicut** representation $y \in Y_D$ from Lecture 05 to decompose $D$ into occurrences.
### 2. Formal Formulation (Slides 14–17)
Let $V_\epsilon := V \cup \{\epsilon\}$ with clutter label $\epsilon \notin V$, and fix a total order $<$ on $D$ with $D^2_< = \{(d, d') \in D^2 \mid d < d'\}$.

- **Node labeling feasible set (Slide 14):**
  $$X_{DV}^{\text{MOR}} = \left\{ x : D \times V_\epsilon \to \{0, 1\} \;\middle\vert{}\; \forall d \in D : \sum_{v \in V_\epsilon} x_{dv} = 1 \right\}$$
- **Multicut feasible set on the complete graph $(D, \binom{D}{2})$ (Slide 15):** For each unordered pair $\{d, d'\} \in \binom{D}{2}$, let $y_{\{d, d'\}} = 1$ iff $d, d'$ are **cut** (distinct occurrences) and $y_{\{d, d'\}} = 0$ iff $d, d'$ are **joined** (same occurrence). On a **complete graph**, 3-cycle (triangle) inequalities suffice to guarantee $y^{-1}(1)$ is a multicut:
  $$\forall d \in D\;\; \forall d' \in D \setminus \{d\}\;\; \forall d'' \in D \setminus \{d, d'\} : \quad y_{\{d, d''\}} \le y_{\{d, d'\}} + y_{\{d', d''\}} \tag{1}$$
  $$Y_D = \left\{ y : \binom{D}{2} \to \{0, 1\} \;\middle\vert{}\; (1) \right\}$$
- **Cost functions (Slide 16):** Unary labeling costs $c : D \times V_\epsilon \to \mathbb{R}$, pairwise **cut** costs $c' : D^2_< \times V_\epsilon^2 \to \mathbb{R}$, and pairwise **join** costs $c'' : D^2_< \times V_\epsilon^2 \to \mathbb{R}$.
- **Optimization problem (Slide 17):**
  $$\min_{(y, x) \in Y_D \times X_{DV}^{\text{MOR}}} \left\{ \sum_{d \in D} \sum_{v \in V_\epsilon} c_{dv}\, x_{dv} \;+\; \sum_{(d, d') \in D^2_<} \sum_{(v, w) \in V_\epsilon^2} c'_{dd'vw}\, x_{dv}\, x_{d'w}\, y_{\{d, d'\}} \;+\; \sum_{(d, d') \in D^2_<} \sum_{(v, w) \in V_\epsilon^2} c''_{dd'vw}\, x_{dv}\, x_{d'w}\, (1 - y_{\{d, d'\}}) \right\}$$
### 3. Symbol, Mechanism & Algorithm Breakdown
- **Binary switch $y_{\{d, d'\}}$:** For each pair $(d, d') \in D^2_<$ with labels $v, w \in V_\epsilon$:
  - If **cut** ($y_{\{d, d'\}} = 1$, distinct occurrences): pays $c'_{dd'vw}$; the $(1 - y_{\{d, d'\}})$ term turns off.
  - If **joined** ($y_{\{d, d'\}} = 0$, same occurrence): pays $c''_{dd'vw}$; the $y_{\{d, d'\}}$ term turns off.
- **Triangle inequality intuition:** If $d$ is joined to $d'$ ($0$) and $d'$ is joined to $d''$ ($0$), then $d$ cannot be cut from $d''$ ($1 \le 0 + 0$ fails). Thus "same occurrence" is transitive and uniquely defines a partition of $D$.
- **Connection to Lecture 05:** MOR is a **joint graph decomposition and node labeling problem** — the exact same mathematical class as **semantic image segmentation**. Hence we solve it with **greedy joining** and **greedy moving**, each combined with **greedy relabeling**.
- **`Greedy joining with relabeling` procedure:**
  1. **Init:** Start with singleton components $\{d\}$, each labeled with $l_d \in \arg\min_{v \in V_\epsilon} c_{dv}$ (all pairs cut, $y = \mathbf{1}$).
  2. **Evaluate every pair $\{B, C\}$ of components:**
     - Tentatively join $B$ and $C$: cost change $\Delta_{\text{join}} = \sum_{d \in B} \sum_{d' \in C} \big(c''_{dd'l_d l_{d'}} - c'_{dd'l_d l_{d'}}\big)$.
     - Inside $K := B \cup C$, greedily relabel single points $d \in K$ from current label $v = l_d$ to $u \in V_\epsilon$ as long as doing so strictly lowers the cost:
       $$\Delta_{\text{relabel}}(d : v \to u) = (c_{du} - c_{dv}) + \sum_{d' \in K \setminus \{d\}} \big(c''_{dd'ul_{d'}} - c''_{dd'vl_{d'}}\big)$$
       *(assuming $c' = 0$; otherwise subtract $c'$ terms on cut pairs accordingly).*
     - Record total change $\Delta = \Delta_{\text{join}} + \Delta_{\text{relabelings}}$.
  3. **Update:** Apply the pair $\{B, C\}$ (with its relabelings) achieving minimal $\Delta$, as long as $\Delta < 0$. Repeat until no pair has $\Delta < 0$.
  - **Why relabel immediately after joining?** A noisy detector might label a true foot as `head`, making $\Delta_{\text{join}} > 0$ because of the same-label penalty (e.g., $+10$). Relabeling inside $B \cup C$ uncovers the true net drop $\Delta < 0$ and corrects the mistake.
- _Watch out:_ **Notation shift between SOR and MOR:** In SOR, $c'$ is the pairwise (quadratic) cost and $c''$ is the triple (cubic) cost. In MOR, **both** $c'$ and $c''$ are pairwise costs: $c'$ is the **cut** cost ($y_{\{d, d'\}} = 1$) and $c''$ is the **join** cost ($y_{\{d, d'\}} = 0$).
- _Watch out:_ **No hard coupling in $Y_D \times X_{DV}^{\text{MOR}}$:** The feasible set does *not* forbid two joined points from having the same label $v \in V$ or joining with $\epsilon$. Control that through $c''_{dd'vw}$ in the objective:
  - e.g., $c''_{dd'vv} = +10$ penalizes two heads in one person;
  - $c''_{dd'vv} = 0$ permits multiple pixels with the same orientation label on one plate rim;
  - $c''_{dd'vw} = +\infty$ when $v = \epsilon \vee w = \epsilon$ (with $c' = 0$) guarantees clutter points are never joined into any object occurrence.
- _Watch out:_ **Include both unary and pairwise changes when relabeling:** Inside a joined component $K$, relabeling $d$ from $v$ to $u$ changes $(c_{du} - c_{dv})$ **and** $\sum_{d' \in K \setminus \{d\}} (c''_{dd'ul_{d'}} - c''_{dd'vl_{d'}})$. Always add $\Delta_{\text{join}}$ to check whether total $\Delta < 0$.
### 4. Concrete Worked Example (`Greedy Joining with Relabeling` on Two Persons)
- **Model:** $V = \{h, f\}$ (no clutter, so we omit $\epsilon$), $\delta_{\{h, f\}} = 3$.
- **Image:** $D = \{1, 2, 3, 4\}$ forming a $4 \times 3$ rectangle (two upright persons standing $4$ units apart, each of height $3$):
  ```text
     1 (top-left)  ---- 4 ----  3 (top-right)
          |  \                 /  |
          3       5       5       3
          |  /                 \  |
     2 (bot-left)  ---- 4 ----  4 (bot-right)
  ```
- **Costs:** $c'_{dd'vw} = 0$ for all pairs, and with $\xi(s) = \lvert s \rvert - 2$:
  $$c''_{dd'vw} = \begin{cases} \xi(\lVert r_d - r_{d'} \rVert_2 - 3) & \text{if } v \neq w, \\ +10 & \text{if } v = w. \end{cases}$$
  For $v \neq w$: vertical pairs $(1, 2), (3, 4)$ give $\lvert 3 - 3 \rvert - 2 = -2$; horizontal pairs $(1, 3), (2, 4)$ give $\lvert 4 - 3 \rvert - 2 = -1$; diagonal pairs $(1, 4), (2, 3)$ give $\lvert 5 - 3 \rvert - 2 = 0$.
- **Unary labeling costs** (noisy detector at `4` slightly prefers `h`):

| $d$ | $c_{dh}$ | $c_{df}$ | Initial label |
| --- | --- | --- | --- |
| $1$ | $-3$ | $+1$ | $h$ ($-3$) |
| $2$ | $+1$ | $-3$ | $f$ ($-3$) |
| $3$ | $-3$ | $+1$ | $h$ ($-3$) |
| $4$ | $-2$ | $-1$ | $h$ ($-2$) |

- **Initialization:** $\Pi_0 = \{\{1\}, \{2\}, \{3\}, \{4\}\}$ with labels $1h, 2f, 3h, 4h$ and $\varphi_0 = (-3) + (-3) + (-3) + (-2) = -11$.

#### Iteration 1 (6 pairs of components)

| Pair $\{B, C\}$ | $\Delta_{\text{join}}$ | Best greedy relabeling in $B \cup C$ | $\Delta_{\text{relabel}}$ | Total $\Delta$ |
| --- | --- | --- | --- | --- |
| $\{1\}, \{2\}$ | $c''_{12hf} = -2$ | none (both relabels give $+16$) | $0$ | **$-2$** *(win)* |
| $\{1\}, \{3\}$ | $c''_{13hh} = +10$ | `1: h -> f` (or `3: h -> f`): $(1 - (-3)) + (-1 - 10)$ | $-7$ | $+3$ |
| $\{1\}, \{4\}$ | $c''_{14hh} = +10$ | `4: h -> f`: $(-1 - (-2)) + (0 - 10)$ | $-9$ | $+1$ |
| $\{2\}, \{3\}$ | $c''_{23fh} = 0$ | none (both relabels give $+14$) | $0$ | $0$ |
| $\{2\}, \{4\}$ | $c''_{24fh} = -1$ | none (`2 -> h`: $+15$; `4 -> f`: $+12$) | $0$ | $-1$ |
| $\{3\}, \{4\}$ | $c''_{34hh} = +10$ | `4: h -> f`: $(-1 - (-2)) + (-2 - 10)$ *(beats `3 -> f`: $-8$)* | $-11$ | $-1$ |

*(After `4 -> f` in $\{3, 4\}$, relabeling `3 -> f` would give $+4 + (10 - (-2)) = +16 > 0$, so relabeling stops.)*

Apply $\{1, 2\}$ (no relabeling): $\Pi_1 = \{\{1, 2\}, \{3\}, \{4\}\}$, labels $1h, 2f, 3h, 4h$, cost $\varphi_1 = -11 + (-2) = -13$.

#### Iteration 2 (3 pairs of components)

| Pair $\{B, C\}$ | $\Delta_{\text{join}}$ | Best greedy relabeling in $B \cup C$ | $\Delta_{\text{relabel}}$ | Total $\Delta$ |
| --- | --- | --- | --- | --- |
| $\{3\}, \{4\}$ | $c''_{34hh} = +10$ | `4: h -> f`: $1 + (-2 - 10)$ | $-11$ | **$-1$** *(win)* |
| $\{1, 2\}, \{3\}$ | $c''_{13hh} + c''_{23fh} = 10 + 0 = +10$ | none (`1->f`: $+5$; `2->h`: $+26$; `3->f`: $+3$) | $0$ | $+10$ |
| $\{1, 2\}, \{4\}$ | $c''_{14hh} + c''_{24fh} = 10 + (-1) = +9$ | none (`1->f`: $+6$; `2->h`: $+27$; `4->f`: $+2$) | $0$ | $+9$ |

Apply $\{3, 4\}$ **and** relabel `4: h -> f`: $\Pi_2 = \{\{1, 2\}, \{3, 4\}\}$, labels $1h, 2f, 3h, 4f$, cost $\varphi_2 = -13 + (-1) = -14$. The noisy detector at point `4` is now corrected.

#### Iteration 3 (1 pair)
- Only pair: $\{1, 2\}, \{3, 4\}$.
- $\Delta_{\text{join}} = c''_{13hh} + c''_{14hf} + c''_{23fh} + c''_{24ff} = 10 + 0 + 0 + 10 = +20$.
- Every single-node relabeling inside $\{1, 2, 3, 4\}$ strictly increases cost:
  - `1: h -> f`: $4 + 12 - 11 + 10 = +15$, `2: f -> h`: $4 + 12 + 10 - 11 = +15$,
  - `3: h -> f`: $4 - 11 + 10 + 12 = +15$, `4: f -> h`: $-1 + 10 - 11 + 12 = +10$.
- Total $\Delta = +20 > 0 \implies$ **terminate** with $\Pi_2 = \{\{1, 2\}, \{3, 4\}\}$ and labels $1h, 2f, 3h, 4f$ ($\varphi_2 = -14$).

#### Sanity Checks
- **Direct cost check:** unary $(-3) + (-3) + (-3) + (-1) = -10$, joined pairs $c''_{12hf} + c''_{34hf} = (-2) + (-2) = -4$, total $-14$.
- **Crosswise grouping comparison:** $\{1, 4\}$ ($1h, 4f$) and $\{2, 3\}$ ($2f, 3h$) has cost $(-3 - 1 - 3 - 3) + (c''_{14hf} + c''_{23fh}) = -10 + 0 = -10 > -14$.
- **Multicut feasibility:** $y_{\{1, 2\}} = y_{\{3, 4\}} = 0$ and all other $y = 1$. Every triangle has either $2$ cut edges (e.g., $1, 2, 3$: $0, 1, 1$) or $3$ cut edges, so Eq. (1) holds everywhere ($y \in Y_D$).

## 3. Local Search for Single Object Recognition
### 1. Why SOR Needs Its Own Algorithm & Set Representation
Like the quadratic assignment problem, **single object recognition is NP-hard in general**. We cannot reuse `greedy joining` or `greedy moving` from MOR because feasible solutions in $X_{DV}^{\text{SOR}}$ are **partial one-to-one assignments**, not graph decompositions (there are no components to join or move between).

To describe local-search operations cleanly for both quadratic and cubic SOR (Slide 4):
- Identify each $x \in X_{DV}^{\text{SOR}}$ with its set of active assignments:
  $$S = \{(d, v) \in D \times V \mid x_{dv} = 1\}$$
  In $S$, every image point $d \in D$ and every object point $v \in V$ occurs at most once. An image point or object point that does not occur in $S$ is called **free**. There are always $\lvert D \rvert - \lvert S \rvert$ free image points and $\lvert V \rvert - \lvert S \rvert$ free object points.
- Define a unified subset cost $c_T$ for every set $T$ of assignments: for $(d, d') \in D^2_<$ and $(d, d', d'') \in D^3_<$,
  $$c_{\{(d, v)\}} := c_{dv}, \qquad c_{\{(d, v), (d', v')\}} := c'_{dd'vv'}, \qquad c_{\{(d, v), (d', v'), (d'', v'')\}} := c''_{dd'd''vv'v''}$$
  and $c_T := 0$ for all other $T$ (for partial quadratic assignment, $c_T = 0$ also for $\lvert T \rvert = 3$).
- Then the objective value of $S$ is simply:
  $$\varphi(S) = \sum_{T \subseteq S} c_T$$
### 2. The 6 Feasibility-Preserving Operations & Exact Counts (Slides 5–7)
Every operation removes a subset $R \subseteq S$ of existing assignments and inserts a set $I$ of new assignments:
$$S' = (S \setminus R) \cup I$$
Every operation keeps $S'$ feasible because every image point and object point appearing in $I$ is **free** in $S \setminus R$ (and points within $I$ are distinct).

| Operation | Condition | $R$ (removed) | $I$ (inserted) | Number |
| --- | --- | --- | --- | --- |
| `insert` $(d, v)$ | $d$ and $v$ free | $\emptyset$ | $\{(d, v)\}$ | $(\lvert D \rvert - \lvert S \rvert)(\lvert V \rvert - \lvert S \rvert)$ |
| `remove` $(d, v)$ | $(d, v) \in S$ | $\{(d, v)\}$ | $\emptyset$ | $\lvert S \rvert$ |
| `relabel` $d$ from $v$ to $v'$ | $(d, v) \in S,\; v'$ free | $\{(d, v)\}$ | $\{(d, v')\}$ | $\lvert S \rvert(\lvert V \rvert - \lvert S \rvert)$ |
| `move` $v$ from $d$ to $d'$ | $(d, v) \in S,\; d'$ free | $\{(d, v)\}$ | $\{(d', v)\}$ | $\lvert S \rvert(\lvert D \rvert - \lvert S \rvert)$ |
| `swap` | $(d, v), (d', v') \in S$ distinct | $\{(d, v), (d', v')\}$ | $\{(d, v'), (d', v)\}$ | $\binom{\lvert S \rvert}{2}$ |
| `eject` | $(d, v), (d', v') \in S$ distinct | $\{(d, v), (d', v')\}$ | $\{(d, v')\}$ | $\lvert S \rvert(\lvert S \rvert - 1)$ |

- **Two-assignment intuition:** `swap` exchanges the object points of $d$ and $d'$ in one step (essential when all points are occupied and single-edge moves cannot swap them). `eject` lets $d$ take the object point $v'$ of $d'$, freeing both $d'$ and $v$.
- _Watch out:_ **`swap` vs. `eject` counts:** `swap` is **symmetric** — swapping $(d, v)$ with $(d', v')$ produces the exact same $I = \{(d, v'), (d', v)\}$ as swapping $(d', v')$ with $(d, v)$, so only unordered pairs count: $\binom{\lvert S \rvert}{2} = \frac{\lvert S \rvert(\lvert S \rvert - 1)}{2}$. By contrast, `eject` is **asymmetric (directed)** — "$d$ takes $v'$" ($I = \{(d, v')\}$) differs from "$d'$ takes $v$" ($I = \{(d', v)\}$), so ordered pairs count: $\lvert S \rvert(\lvert S \rvert - 1)$ (twice as many).
- _Watch out:_ **Assignment notation:** Always write an assignment as an **ordered pair** `(d, v)` and a set of assignments as `{(d, v)}` — never `{d, v}`.
### 3. Incremental Cost Difference $\Delta$ & Complexity (Slide 8)
For an operation $(R, I)$ mapping $S$ to $S' = (S \setminus R) \cup I$, every subset $T \subseteq S \setminus R$ occurs in both $\varphi(S')$ and $\varphi(S)$ and cancels. Only subsets touching $I$ or $R$ remain:
$$\Delta = \varphi(S') - \varphi(S) = \sum_{\substack{T \subseteq S' \\ T \cap I \neq \emptyset}} c_T \;-\; \sum_{\substack{T \subseteq S \\ T \cap R \neq \emptyset}} c_T$$
Because $\lvert R \rvert \le 2$ and $\lvert I \rvert \le 2$ for all six operations:
- **Quadratic costs ($\lvert T \rvert \le 2$):** $O(\lvert S \rvert)$ effort per operation (instead of $O(\lvert S \rvert^2)$ from scratch).
- **Cubic costs ($\lvert T \rvert \le 3$):** $O(\lvert S \rvert^2)$ effort per operation (instead of $O(\lvert S \rvert^3)$ from scratch).

#### General Expansion of $\Delta$ for `swap` (Quadratic Costs)
Let $(d, v), (d', v') \in S$ be distinct with $d < d'$, so $R = \{(d, v), (d', v')\}$, $I = \{(d, v'), (d', v)\}$, and define the untouched assignments $U := S \setminus R$ ($\lvert U \rvert = \lvert S \rvert - 2$). Grouping by subset type:
$$\begin{aligned}
\Delta &= \underbrace{\big(c_{dv'} + c_{d'v} - c_{dv} - c_{d'v'}\big)}_{\text{(i) } 4 \text{ singleton terms}} \;+\; \underbrace{\big(c'_{dd'v'v} - c'_{dd'vv'}\big)}_{\text{(ii) } 2 \text{ direct-pair terms}} \\
       &\quad + \underbrace{\sum_{(d'', v'') \in U} \Big( c_{\{(d, v'), (d'', v'')\}} + c_{\{(d', v), (d'', v'')\}} - c_{\{(d, v), (d'', v'')\}} - c_{\{(d', v'), (d'', v'')\}} \Big)}_{\text{(iii) } 4(\lvert S \rvert - 2) \text{ cross-pair terms with } U}
\end{aligned}$$
*(Set notation $c_{\{(d, v'), (d'', v'')\}}$ is used in group (iii) because the order between $d$ and $d''$ is arbitrary.)*
- **Total number of terms:** $4 + 2 + 4(\lvert S \rvert - 2) = 4\lvert S \rvert - 2$ (confirming $O(\lvert S \rvert)$ effort).
- _Watch out:_ **Which terms cancel for symmetric distance costs $c'_{dd'vv'} = \xi(\lVert r_d - r_{d'} \rVert - \delta_{\{v, v'\}})$?** Specifically the **direct-pair terms (ii)** $c'_{dd'v'v} - c'_{dd'vv'} = 0$ cancel, because $\{v', v\} = \{v, v'\}$ implies $\delta_{\{v', v\}} = \delta_{\{v, v'\}}$. Subsets *entirely inside* $U$ already vanished before writing $\Delta$, while the **cross-pair terms (iii)** pairing $I/R$ with $(d'', v'') \in U$ do **not** cancel in general (since $\lVert r_d - r_{d''} \rVert \neq \lVert r_{d'} - r_{d''} \rVert$ and $\delta_{\{v', v''\}} \neq \delta_{\{v, v''\}}$).
### 4. Greedy `local-search(S)` Algorithm & Properties (Slide 9)
Let $M_S$ be the set of all valid operations $(R, I)$ at $S$ across the six types:

```text
S' = local-search(S)
    choose (R, I) ∈ argmin_{(R', I') ∈ M_S} { φ((S \ R') ∪ I') - φ(S) }
    if φ((S \ R) ∪ I) - φ(S) < 0
        S' := local-search((S \ R) ∪ I)
    else
        S' := S
```

- **Initialization:** Typically start from $S = \emptyset$ (no image point assigned); the first iteration can only perform `insert` operations.
- **Termination:** The cost **strictly decreases** in every step ($\Delta < 0$), so no state repeats. Since $D$ and $V$ are finite, there are finitely many feasible solutions, guaranteeing termination.
- **Optimality:** Terminates in a **local optimum with respect to all six operations** — **not** a global optimum in general.
- **Escaping local optima:** As with `greedy moving` in Lecture 05, the **Kernighan–Lin technique** can be applied to escape local optima (by chaining moves that temporarily allow $\Delta \ge 0$ and committing to the best strictly improving prefix).
### 5. Concrete Worked Example (Full 5-Iteration `local-search` Trace + Local-Optimum Trap)
#### Part A — Complete Trace (Exercises `insert`, `swap`, `move` & All 6 Operation Checks)
- **Model & costs:** $V = \{h, f\}$, $\delta_{\{h, f\}} = 4$, $\xi(s) = \lvert s \rvert - 2$.
- **Image:** $D = \{1, 2, 3\}$ ($1 < 2 < 3$) with $r_1 = (0, 4)$, $r_2 = (0, 0)$, $r_3 = (3, 0)$ (3–4–5 right triangle).
  - $\lVert r_1 - r_2 \rVert_2 = 4 \implies c'_{12hf} = c'_{12fh} = -2$.
  - $\lVert r_2 - r_3 \rVert_2 = 3 \implies c'_{23hf} = c'_{23fh} = -1$.
  - $\lVert r_1 - r_3 \rVert_2 = 5 \implies c'_{13hf} = c'_{13fh} = -1$.
- **Unary labeling costs:**

| $d$ | $c_{dh}$ | $c_{df}$ |
| --- | --- | --- |
| $1$ | $-4$ | $-5$ |
| $2$ | $+1$ | $-4$ |
| $3$ | $-1$ | $-3$ |

- **Iteration 1:** $S_0 = \emptyset$ ($\varphi(S_0) = 0$; free: $D = \{1, 2, 3\}, V = \{h, f\}$). Only `insert` is valid ($3 \cdot 2 = 6$ operations):
  - `insert (1, h)`: $\Delta = -4$; **`insert (1, f)`: $\Delta = -5$** *(min)*; `insert (2, h)`: $\Delta = +1$; `insert (2, f)`: $\Delta = -4$; `insert (3, h)`: $\Delta = -1$; `insert (3, f)`: $\Delta = -3$.
  - Accept `insert (1, f)` $\implies S_1 = \{(1, f)\}$, $\varphi(S_1) = -5$.

- **Iteration 2:** $S_1 = \{(1, f)\}$ ($\varphi(S_1) = -5$; free in $D$: $\{2, 3\}$; free in $V$: $\{h\}$). Since $\lvert S_1 \rvert = 1 < 2$, `swap` and `eject` are invalid. All $6$ valid operations:
  - `insert (2, h)`: $c_{2h} + c'_{12fh} = 1 + (-2) = -1$.
  - **`insert (3, h)`**: $c_{3h} + c'_{13fh} = -1 + (-1) = -2$ *(min)*.
  - `remove (1, f)`: $-c_{1f} = +5$.
  - `relabel 1: f -> h`: $c_{1h} - c_{1f} = -4 - (-5) = +1$.
  - `move f: 1 -> 2`: $c_{2f} - c_{1f} = -4 - (-5) = +1$.
  - `move f: 1 -> 3`: $c_{3f} - c_{1f} = -3 - (-5) = +2$.
  - Accept `insert (3, h)` $\implies S_2 = \{(1, f), (3, h)\}$, $\varphi(S_2) = -7$.

- **Iteration 3:** $S_2 = \{(1, f), (3, h)\}$ ($\varphi(S_2) = -7$; free in $D$: $\{2\}$; free in $V$: $\emptyset$). `insert` and `relabel` are invalid. All $7$ valid operations:
  - `remove (1, f)`: $-(-5 - 1) = +6$.
  - `remove (3, h)`: $-(-1 - 1) = +2$.
  - `move f: 1 -> 2`: $(c_{2f} + c'_{23fh}) - (c_{1f} + c'_{13fh}) = (-4 - 1) - (-5 - 1) = +1$.
  - `move h: 3 -> 2`: $(c_{2h} + c'_{12fh}) - (c_{3h} + c'_{13fh}) = (1 - 2) - (-1 - 1) = +1$.
  - **`swap`** ($R = \{(1, f), (3, h)\}, I = \{(1, h), (3, f)\}$): $(c_{1h} + c_{3f} - c_{1f} - c_{3h}) + (c'_{13hf} - c'_{13fh}) = (-4 - 3 + 5 + 1) + 0 = -1$ *(min; direct pair cancels!)*.
  - `eject` ($1$ takes $h \implies S' = \{(1, h)\}$): $-4 - (-7) = +3$.
  - `eject` ($3$ takes $f \implies S' = \{(3, f)\}$): $-3 - (-7) = +4$.
  - Accept `swap` $\implies S_3 = \{(1, h), (3, f)\}$, $\varphi(S_3) = -8$.

- **Iteration 4:** $S_3 = \{(1, h), (3, f)\}$ ($\varphi(S_3) = -8$; free in $D$: $\{2\}$; free in $V$: $\emptyset$). All $7$ valid operations:
  - `remove (1, h)`: $-(-4 - 1) = +5$.
  - `remove (3, f)`: $-(-3 - 1) = +4$.
  - `move h: 1 -> 2`: $(c_{2h} + c'_{23hf}) - (c_{1h} + c'_{13hf}) = (1 - 1) - (-4 - 1) = +5$.
  - **`move f: 3 -> 2`**: $(c_{2f} + c'_{12hf}) - (c_{3f} + c'_{13hf}) = (-4 - 2) - (-3 - 1) = -2$ *(min)*.
  - `swap`: $+1$ (reverse of Iteration 3).
  - `eject` ($1$ takes $f \implies S' = \{(1, f)\}$): $-5 - (-8) = +3$.
  - `eject` ($3$ takes $h \implies S' = \{(3, h)\}$): $-1 - (-8) = +7$.
  - Accept `move f: 3 -> 2` $\implies S_4 = \{(1, h), (2, f)\}$, $\varphi(S_4) = -10$.

- **Iteration 5:** $S_4 = \{(1, h), (2, f)\}$ ($\varphi(S_4) = -10$; free in $D$: $\{3\}$; free in $V$: $\emptyset$). All $7$ valid operations:
  - `remove (1, h)`: $+6$; `remove (2, f)`: $+6$.
  - `move h: 1 -> 3`: $(-1 - 1) - (-4 - 2) = +4$; `move f: 2 -> 3`: $(-3 - 1) - (-4 - 2) = +2$.
  - `swap` ($\to \{(1, f), (2, h)\}$): $(-5 + 1 - 2) - (-10) = +4$.
  - `eject` ($1$ takes $f \implies \{(1, f)\}$): $+5$; `eject` ($2$ takes $h \implies \{(2, h)\}$): $+11$.
  - All operations have $\Delta > 0 \implies$ **terminate** at $S_4 = \{(1, h), (2, f)\}$ ($\varphi = -10$), which here also happens to be the unique global optimum.

#### Part B — Local-Optimum Trap Counterexample
- Let $D = \{1, 2\}$, $V = \{h, f\}$, all unary costs $c_{dv} = +1$, and $c'_{12hf} = -5$.
- Starting from $S = \emptyset$ ($\varphi(\emptyset) = 0$), only `insert` operations are valid, and every insertion has $\Delta = c_{dv} = +1 > 0$.
- `local-search` terminates immediately and returns $S = \emptyset$ (cost $0$), which is **not** globally optimal because the feasible solution $S^* = \{(1, h), (2, f)\}$ achieves $\varphi(S^*) = c_{1h} + c_{2f} + c'_{12hf} = 1 + 1 - 5 = -3 < 0$.

## 4. Summary & Comparison: SOR vs. MOR
| Aspect | Single Object Recognition (SOR) | Multiple Object Recognition (MOR) |
| --- | --- | --- |
| **Goal** | Match at most **one** object occurrence | Find **any number** of object occurrences |
| **Feasible set** | $X_{DV}^{\text{SOR}}$ (or $X_{DV}^{\text{SOR},\epsilon}$): partial 1-to-1 matching | $Y_D \times X_{DV}^{\text{MOR}}$: multicut $\times$ node labeling |
| **Problem class** | Partial quadratic / cubic assignment (`NP-hard`) | Joint graph decomposition & node labeling (`NP-hard`) |
| **Pairwise costs** | $c'$ (quadratic) or $c''$ (cubic, scale-invariant) | $c'$ (**cut**, $y = 1$) and $c''$ (**join**, $1 - y = 1$) |
| **Local search** | 6 ops (`insert`, `remove`, `relabel`, `move`, `swap`, `eject`) + Kernighan–Lin | `greedy joining` / `greedy moving` + `greedy relabeling` |
| **Prior lecture link** | Extends binary assignment / ILP (Lecture 01) | Same class as semantic segmentation (Lecture 05) |

### Recognition Cues & Key Takeaways
- **Fixed scale vs. varying scale:** Absolute pairwise distances $\lVert r_d - r_{d'} \rVert - \delta_{\{v, v'\}}$ require fixed scale; triples with length ratios or angles give scale invariance (cubic assignment).
- **One object vs. unknown count:** If each object part $v$ can appear at most once $\to$ SOR ($X_{DV}^{\text{SOR}}$); if parts can repeat and must be partitioned into instances $\to$ MOR ($Y_D \times X_{DV}^{\text{MOR}}$).
- **Fast $\Delta$ evaluation:** For any local-search move $S' = (S \setminus R) \cup I$ with constant $\lvert R \rvert, \lvert I \rvert \le 2$, compute $\Delta$ only over subsets touching $R$ or $I$ — saving a factor of $\lvert S \rvert$ per candidate move.

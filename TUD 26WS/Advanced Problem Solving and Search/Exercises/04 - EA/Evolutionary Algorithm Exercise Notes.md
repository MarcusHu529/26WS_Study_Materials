## Problem 1
### (a) Representation
Represent a candidate colouring of a graph $G = (V, E)$ with $n$ nodes and $k$ fixed colours as an integer vector:
$$x = (c_1, c_2, \dots, c_n) \in \{1, 2, \dots, k\}^n$$
where each gene $c_i \in \{1, \dots, k\}$ (`allele` at `locus` $i$) denotes the colour assigned to node $i$. Each of the $n$ nodes can independently take $k$ values, so the search space size is $k^n$ (for the given $n = 5$ graph, $k^5$; e.g., $3^5 = 243$ if $k = 3$).

_Watch out:_ Keep dimensions consistent between the vector and its domain ($n$ vs. $5$ in general vs. specific form), and distinguish $k$ (the **number** of available colours) from $c_i$ (the colour assigned to node $i$).

### (b) Evaluation Function
Let $p(x) = |\{\{u, v\} \in E \mid c_u = c_v\}|$ be the number of conflicting edges in colouring $x = (c_1, \dots, c_n)$ (edges whose endpoints have the same colour). Define the fitness function (to be maximized) as
$$f(x) = \frac{1}{1 + p(x)}$$
(or equivalently, $f(x) = |E| - p(x)$, the number of conflict-free edges). A perfect (valid) solution has **no two adjacent nodes sharing the same colour**, i.e., $p(x) = 0$. This is reflected in the fitness value achieving its **strict global maximum** $f(x) = 1$ (or $f(x) = |E| = 6$ for the given graph), whereas every additional conflict strictly reduces $f(x)$.

_Watch out:_ Always define custom symbols like $p(x)$ explicitly, and state the exact fitness value achieved by a perfect solution ($p(x) = 0 \implies f(x) = 1$) — not just that conflicts lower fitness.

### (c) Initialisation
- **How to generate:** Initialise each individual randomly by assigning every node $i \in \{1, \dots, n\}$ a colour chosen uniformly at random from $\{1, \dots, k\}$ to ensure an even spread of `alleles` and high initial `diversity`.
- **Sensible population size & trade-offs:** A modest size such as `10–30` for this small $n = 5$ graph (or `20–100` for larger graphs). **Too small** causes low `diversity` and rapid `premature convergence` to a `local optimum`; **too large** increases computational cost per generation and slows convergence (weaker `exploitation` per time/evaluation budget).
- **Should initial individuals be valid (conflict-free)?** **No.** Finding even a single valid (conflict-free) $k$-colouring *is* the goal of the problem itself (which is NP-complete in general). If we could easily generate valid colourings at initialisation, no EA would be needed. Allowing invalid colourings keeps initialisation cheap and diverse, while the penalty-based fitness function guides the population smoothly toward `0` conflicts.

_Watch out:_ Check arithmetic carefully ($5^5 = 3125$, not `25`), and remember that `population size` should be far smaller than the search space $k^n$. Also, a **too-large** population does **not** miss good solutions — its drawback is higher computational cost per generation and slower convergence.

### (d) Parent Selection
**`Tournament selection`** (with a small tournament size such as $k = 2$ or $k = 3$) is the better choice here:
1. **No `fitness scaling` issues:** Because it only compares relative fitness (`>`), it avoids `premature convergence` when one individual has much higher fitness (e.g., $p = 1$ vs. $p = 9$) and avoids losing `selection pressure` when all individuals have very similar fitness values (e.g., $p = 50$ vs. $p = 55$).
2. **No sign restrictions:** It works seamlessly even if fitness is defined negatively (e.g., $f(x) = -p(x)$), whereas `roulette wheel` requires non-negative fitness.
3. **Easily tunable `selection pressure` and simple implementation:** Adjusting $k$ directly controls the exploration/exploitation balance without needing to sum fitness across the entire population.

### (e) Crossover
- **Proposed operator & direct applicability:** **Yes**, standard **`one-point crossover`** or **`uniform crossover`** can be applied **directly**. Because the genotype $x \in \{1, \dots, k\}^n$ is a fixed-length vector over a finite alphabet (colours are allowed to repeat, *not* a permutation), both operators always produce syntactically valid genotypes in $\{1, \dots, k\}^n$ without needing a repair step. Permutation operators like `OX`, `PMX`, or `CX` do **not** apply here because colours repeat across nodes.
- **Problem when combining two valid colourings:** Even if both parents are completely conflict-free, crossover can **introduce edge conflicts** in the offspring. Two adjacent nodes connected by an edge may inherit the same colour from different parents — especially because of **colour symmetry (relabelling)**, where two parents encode the exact same valid partition using different colour labels:
  - Given the graph edges $\{1\text{-}2, 2\text{-}3, 3\text{-}1, 3\text{-}4, 4\text{-}5, 5\text{-}1\}$ and $k = 3$:
    - `P1 = (1, 2, 3, 1, 2)` (valid, `0` conflicts)
    - `P2 = (2, 3, 1, 2, 3)` (valid, `0` conflicts — relabelled version of `P1`)
    - One-point crossover after node 2 yields `O1 = (1, 2 | 1, 2, 3)`, where adjacent nodes `1` and `3` both get colour `1` (**conflict!**).

_Watch out:_ Before choosing variation operators, always check **whether alleles can repeat**:
- Repeatable alphabet $\{1, \dots, k\}^n$ $\to$ `one-point` / `uniform crossover` + `random resetting`.
- Non-repeatable permutation $\to$ `OX` / `PMX` / `CX` + `swap` mutation.

### (f) Mutation
- **Mutation operator (`random resetting` / single-node recolouring):** For each node $i \in \{1, \dots, n\}$, with per-gene probability $p_m$, change its colour $c_i$ to a randomly chosen different colour in $\{1, \dots, k\} \setminus \{c_i\}$ (alternatively, pick one node at random and recolour it). Unlike swap mutation — which preserves colour counts and fails **`connectedness`** (e.g., `(1, 1, 1, 1, 1)` could never gain colour `2` or `3`) — random resetting guarantees `connectedness` of $\{1, \dots, k\}^n$.
- **Sensible mutation rate & trade-offs:** A per-gene rate around $p_m \approx \frac{1}{n}$ (here $\frac{1}{5} = 0.2$, mutating on average **1 node** per individual per generation).
  - **Too low:** insufficient `diversity` and new alleles $\Rightarrow$ risks `premature convergence` in a `local optimum`.
  - **Too high:** introduces too many conflicts and destroys good partial colourings $\Rightarrow$ degrades the EA into random search.

_Watch out:_ Always state explicitly whether a mutation rate is **per-gene** (e.g., $p_m = 1/n$) or **per-individual** (e.g., probability of mutating one randomly chosen gene in the individual).

### (g) Survivor Selection
- **Comparison:** `Generational replacement` (`age-based`) replaces the entire population with offspring each generation, which encourages `exploration` and `diversity`, but risks **losing the best solution found so far** whenever crossover or mutation produces worse offspring. `Elitism` replaces most of the population by age while deterministically preserving the best individual(s) from the previous generation, guaranteeing that the best-so-far `fitness` never decreases.
- **Which is more appropriate here & why:** **`Elitism`** (with a small elite size, e.g., top 1–2 individuals) is more appropriate for Graph Colouring. Because crossover frequently disrupts good colourings and introduces edge conflicts (due to colour symmetry, as shown in `(e)`), pure generational replacement can easily lose a near-optimal or valid colouring. Keeping a small elite safeguards progress while the rest of the population keeps exploring.

_Watch out:_ On comparison questions, don't only name the winner and its definition — explicitly contrast **both** strategies and tie the justification back to the problem (here, disruptive crossover).

### (h) Premature Convergence
- **Scenario:** Under strong `selection pressure` (e.g., large tournament size $k$, `roulette wheel` scaling dominance, or heavy `elitism`), a small `population size`, or a very low `mutation rate`, an early suboptimal colouring with e.g. $p = 1$ conflicting edge ($f = 0.5$) quickly takes over the population. Almost all individuals become identical copies of this `local optimum`; `recombination` then only produces identical offspring and cannot escape it.
- **Detection:** Monitor two signals:
  1. **Loss of `diversity`:** the number of distinct `genotypes` (or `fitness` values) drops sharply and average fitness approaches best fitness.
  2. **Fitness stagnation:** best `fitness` stops improving for many consecutive generations while still suboptimal ($p(x) > 0$, i.e., $f(x) < 1$).
- **Countermeasures:** Reduce `selection pressure` (smaller $k$ or less `elitism`), increase the `mutation rate`, increase `population size`, or restart / inject fresh random individuals to restore `diversity`.

## Problem 2
Given two length-8 permutations representing schedules of jobs `1, ..., 8` (0-indexed positions `0..7`):
- `P1 = (1, 2, 3, 4, 5, 6, 7, 8)`
- `P2 = (3, 7, 2, 8, 1, 5, 4, 6)`

### (a) Order Crossover (OX)
Cut point **after position 2** (0-indexed, keeping positions `0–2`):
- **`O1` (keep `P1[0:3] = (1, 2, 3)`):** scan `P2` starting after position 2 (wrapping around): `8, 1, 5, 4, 6, 3, 7, 2`. Skip `{1, 2, 3}` $\to$ `8, 5, 4, 6, 7`.
  $$\mathbf{O_1 = (1, 2, 3, 8, 5, 4, 6, 7)}$$
- **`O2` (keep `P2[0:3] = (3, 7, 2)`):** scan `P1` starting after position 2 (wrapping around): `4, 5, 6, 7, 8, 1, 2, 3`. Skip `{3, 7, 2}` $\to$ `4, 5, 6, 8, 1`.
  $$\mathbf{O_2 = (3, 7, 2, 4, 5, 6, 8, 1)}$$
- **Preserved property:** `O1` preserves `P1`'s initial segment `(1, 2, 3)` (both its exact positions `0–2` and relative order), while preserving the **relative order** of the remaining values `(8, 5, 4, 6, 7)` from `P2`.

### (b) Partially Mapped Crossover (PMX)
Segment **positions `3–5`** (0-indexed):
- `P1 = (1, 2, 3, | 4, 5, 6, | 7, 8)`
- `P2 = (3, 7, 2, | 8, 1, 5, | 4, 6)`

**Offspring `O1` (copy `P1[3:6] = (4, 5, 6)`):**
- **Step 1:** `[?, ?, ?, 4, 5, 6, ?, ?]`
- **Step 2 (map `P2[3..5] = (8, 1, 5)`):**
  - `P2[3] = 8` *(one-hop)*: pos 3 taken by `4` $\to$ find `4` in `P2` at **pos 6** (outside segment) $\Rightarrow$ place `8` at **pos 6**.
  - `P2[4] = 1` *(two-hop)*: pos 4 taken by `5` $\to$ find `5` in `P2` at pos 5 (in segment); pos 5 taken by `6` $\to$ find `6` in `P2` at **pos 7** (outside segment) $\Rightarrow$ place `1` at **pos 7**.
  - `P2[5] = 5`: **skip** (`5` is already in `O1` at pos 4).
  - After Step 2: `[?, ?, ?, 4, 5, 6, 8, 1]`.
- **Step 3:** Copy remaining empty positions `0, 1, 2` directly from `P2` (`P2[0] = 3`, `P2[1] = 7`, `P2[2] = 2`):
  $$\mathbf{O_1 = (3, 7, 2, 4, 5, 6, 8, 1)}$$

**Offspring `O2` (copy `P2[3:6] = (8, 1, 5)`):**
- **Step 1:** `[?, ?, ?, 8, 1, 5, ?, ?]`
- **Step 2 (map `P1[3..5] = (4, 5, 6)`):**
  - `P1[3] = 4` *(one-hop)*: pos 3 taken by `8` $\to$ find `8` in `P1` at **pos 7** (outside segment) $\Rightarrow$ place `4` at **pos 7**.
  - `P1[4] = 5`: **skip** (`5` is already in `O2` at pos 5).
  - `P1[5] = 6` *(two-hop)*: pos 5 taken by `5` $\to$ find `5` in `P1` at pos 4 (in segment); pos 4 taken by `1` $\to$ find `1` in `P1` at **pos 0** (outside segment — stop!) $\Rightarrow$ place `6` at **pos 0**.
  - After Step 2: `[6, ?, ?, 8, 1, 5, ?, 4]`.
- **Step 3:** Copy remaining empty positions `1, 2, 6` directly from `P1` (`P1[1] = 2`, `P1[2] = 3`, `P1[6] = 7`):
  $$\mathbf{O_2 = (6, 2, 3, 8, 1, 5, 7, 4)}$$

_Watch out:_ Three anti-error rules for `PMX` hand-tracing:
1. **Check skip first:** before mapping a value from the other parent's segment, verify it is not already in the child's copied segment (otherwise skip it).
2. **Stop immediately once outside:** as soon as a hop lands on an index outside the segment (e.g., pos `0` for `P1[5] = 6`), place the value there and stop.
3. **Copy Step 3 directly by index:** fill remaining empty slots via `O[i] = P_other[i]` — never sort or rearrange them.

### (c) Comparison
- **`OX`'s `O1 = (1, 2, 3, 8, 5, 4, 6, 7)`:** preserves `P1`'s prefix `(1, 2, 3)` and keeps the exact **relative order** `(8, 5, 4, 6, 7)` from `P2` (wrapping around after pos 2), even though most absolute indices shift (e.g., `7` moves from pos 1 to pos 7).
- **`PMX`'s `O1 = (3, 7, 2, 4, 5, 6, 8, 1)`:** keeps **6 of the 8 jobs in their exact absolute slots** (`3, 7, 2` at pos `0–2` from `P2`; `4, 5, 6` at pos `3–5` from `P1`); only the displaced values `8` and `1` move via mapping.
- **Problem suitability:**
  - **`OX`** preserves **relative order** $\to$ best for order/adjacency-based problems such as the **Traveling Salesman Problem (`TSP`)** (or scheduling with sequence-dependent setup times).
  - **`PMX`** preserves **absolute position** $\to$ best for **scheduling / assignment problems** where specific time slots or deadlines matter.

## Problem 3
**Setup (0/1 Knapsack, capacity $W = 12$, 1-indexed binary string $x$ of length 6):**

| Item $i$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Value $v_i$ | 2 | 3 | 1 | 2 | 1 | 3 |
| Weight $w_i$ | 2 | 4 | 1 | 3 | 1 | 4 |

Penalty-based fitness function (to be maximized):
$$f(x) = \sum_{i=1}^{6} v_i x_i - 2 \cdot \max\!\left(0,\; \sum_{i=1}^{6} w_i x_i - 12\right)$$

### (a) Initial Evaluation
All four individuals are feasible ($\sum w_i x_i \le 12$, so penalty $= 0$):

| Individual | String | Total weight | Fitness |
| --- | --- | --- | --- |
| `Ind1` | `101010` | 4 | 4 |
| `Ind2` | `010101` | 11 | 8 |
| `Ind3` | `110010` | 7 | 6 |
| `Ind4` | `001101` | 8 | 6 |

- `Ind1 (101010)`: items `{1, 3, 5}` $\to$ $w = 2 + 1 + 1 = 4$, $f = 2 + 1 + 1 = 4$.
- `Ind2 (010101)`: items `{2, 4, 6}` $\to$ $w = 4 + 3 + 4 = 11$, $f = 3 + 2 + 3 = 8$.
- `Ind3 (110010)`: items `{1, 2, 5}` $\to$ $w = 2 + 4 + 1 = 7$, $f = 2 + 3 + 1 = 6$.
- `Ind4 (001101)`: items `{3, 4, 6}` $\to$ $w = 1 + 3 + 4 = 8$, $f = 1 + 2 + 3 = 6$.

### (b) Tournament Selection ($k = 2$)
Ties go to the lower-indexed individual:
1. `(Ind1 [f=4], Ind2 [f=8])` $\to$ **`P1 = Ind2` (`010101`)**
2. `(Ind3 [f=6], Ind4 [f=6])` $\to$ tie, lower index wins $\to$ **`P2 = Ind3` (`110010`)**
3. `(Ind2 [f=8], Ind3 [f=6])` $\to$ **`P3 = Ind2` (`010101`)**
4. `(Ind1 [f=4], Ind4 [f=6])` $\to$ **`P4 = Ind4` (`001101`)**

### (c) One-Point Crossover (cut after position 3, 1-indexed)
Pairs: `P1 = 010 | 101` $\times$ `P2 = 110 | 010`, and `P3 = 010 | 101` $\times$ `P4 = 001 | 101`.
- **`C1 = 010010`** (items `{2, 5}`): $w = 4 + 1 = 5 \le 12$, $f = 3 + 1 = 4$.
- **`C2 = 110101`** (items `{1, 2, 4, 6}`): $w = 2 + 4 + 3 + 4 = 13 > 12$ (excess $= 1$), value $= 10$, $f = 10 - 2(1) = 8$.
- **`C3 = 010101`** (items `{2, 4, 6}`): $w = 11 \le 12$, $f = 8$.
- **`C4 = 001101`** (items `{3, 4, 6}`): $w = 8 \le 12$, $f = 6$.

### (d) Mutation (bit-flip, 1-indexed)
- **`C1' = 110010`** (flip bit 1 of `C1 = 010010`; items `{1, 2, 5}`): $w = 2 + 4 + 1 = 7 \le 12$, $f = 2 + 3 + 1 = 6$.
- **`C2' = 110101`** (no mutation): $w = 13$, $f = 8$.
- **`C3' = 010101`** (no mutation): $w = 11$, $f = 8$.
- **`C4' = 001100`** (flip bit 6 of `C4 = 001101`; items `{3, 4}`): $w = 1 + 3 = 4 \le 12$, $f = 1 + 2 = 3$.

### (e) New Population & Analysis
New generation under `generational replacement` (`C1'`–`C4'`):

| Individual | String | Total weight | Fitness |
| --- | --- | --- | --- |
| `Ind1` (`C1'`) | `110010` | 7 | 6 |
| `Ind2` (`C2'`) | `110101` | 13 | 8 |
| `Ind3` (`C3'`) | `010101` | 11 | 8 |
| `Ind4` (`C4'`) | `001100` | 4 | 3 |

- **Best fitness:** **No**, the best fitness did not improve — it stayed at `8` (best *feasible* fitness also stayed at `8`, via `C3'`). Average fitness rose slightly from `6.0` to `6.25`.
- **Feasibility of `C2` & penalty handling:** **`C2` (`110101`) is infeasible** ($w = 13 > W = 12$). The penalty subtracts **twice** the excess weight: $10 - 2 \cdot (13 - 12) = 8$. Because the penalty factor (`2`) is mild, this infeasible individual still ties for the highest fitness (`8`) and survives into the next generation.
- **Observation on `P3 × P4`:** Both `P3 = 010|101` and `P4 = 001|101` share the **identical suffix `101`** after the cut point. Therefore, one-point crossover simply copies the parents unchanged (`C3 = P3`, `C4 = P4`) and creates no new diversity.

_Watch out:_ State the penalty multiplier explicitly (`2 × excess`, not just `excess`), and don't confuse parent `P3 = Ind2 (010101)` with `Ind3 (110010)` when checking crossover effects — identical segments across parents make one-point crossover a no-op, showing why `mutation` is still needed.

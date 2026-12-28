## 1. Motivation & Core Idea

### Single-Solution Limitation
Both `Simulated Annealing (SA)` and `Tabu Search` operate on **one single solution** at a time.
- They follow a single trajectory through the search space.
- If the neighbourhood of the current solution offers no good escape route, the search can get trapped (requiring restarts or reliance on memory).

### The Population-Based Idea
`Evolutionary Algorithms (EAs)` maintain a **population of candidate solutions** simultaneously, inspired by natural selection (e.g., rabbits and foxes):
1. Fitter individuals are more likely to be selected as parents.
2. Parents act as seeds to produce new offspring via `recombination` and `mutation`.
3. Offspring are evaluated and compete (possibly with parents) for survival.
4. Over generations, average and best fitness tend to rise.

### EAs on the Fitness Landscape
- The population is spread across multiple regions of the search space at once.
- **Selection** concentrates the population near promising regions.
- **Recombination** can combine two solutions near different `local optima`, potentially producing an offspring closer to the `global optimum`.
- **Mutation** provides local exploration and prevents total convergence.

### Core Facts & Opposing Forces
- EAs are **generate-and-test** algorithms.
- EAs are **stochastic** and **population-based** (no guarantee of finding the `global optimum`).
- Two opposing forces drive every EA:
  - **Variation operators** (`recombination` and `mutation`) **create `diversity`**.
  - **Selection** **reduces `diversity`** and pushes solution **`quality`** upward.

_Watch out:_ Use precise terminology — say `neighbourhood of the current solution` (not "index"), and note that `recombination` **combines existing genetic material** from the population (it does not "select" new traits out of nowhere).

## 2. General Schema, Pseudocode & Types of EAs

### General Schema & Pseudocode
```text
Initialisation ──▶ Population ──▶ Parent selection ──▶ Parents
                        ▲                                  │
                        │                            Recombination
                        │                              Mutation
                        │                                  ▼
                  Survivor selection ◀─────────────── Offspring
                        (and Termination check on Population)
```

```text
Algorithm evolutionary algorithm
  INITIALISE population with random candidate solutions
  EVALUATE each candidate
  while not TERMINATION-CONDITION is satisfied do
    SELECT parents
    RECOMBINE pairs of parents
    MUTATE the resulting offspring
    EVALUATE new candidates
    SELECT individuals for the next generation
  end while
```

_Watch out:_ `EVALUATE` only **scores** candidates — it does **not** filter or eliminate bad ones (`selection` does that). It appears twice because of data dependency:
- **Before the loop:** the randomly initialised population needs `fitness` values for the first `TERMINATION-CONDITION` check and the first `parent selection`.
- **Inside the loop (after `MUTATE`, before `SELECT individuals`):** newly generated `offspring` have no `fitness` yet. Moving `EVALUATE new candidates` after `survivor selection` breaks fitness-based replacement.

### Historical Types of EAs

| EA Type | Typical Representation |
| --- | --- |
| `Genetic Algorithms (GAs)` | Binary strings |
| `Evolution Strategies (ES)` | Real-valued vectors |
| `Evolutionary Programming (EP)` | Finite state machines |
| `Genetic Programming (GP)` | Trees |

**Technical rule (representation independence):**
- Choose the **`representation`** to suit the problem.
- Choose **`variation operators`** (`recombination` and `mutation`) to suit the `representation`.
- **`Selection operators`** (`parent` and `survivor selection`) depend **only on `fitness`** — they are **independent of the `representation`** and can be reused unchanged when switching representations.

### Components of an EA

| Category | Components |
| --- | --- |
| **6 Core components** | `Representation` (definition of individuals), `Evaluation (fitness) function`, `Population`, `Parent selection mechanism`, `Variation operators` (`recombination` and `mutation`), `Survivor selection mechanism` (`replacement`) |
| **2 Necessary procedures** | `Initialisation procedure`, `Termination condition` |

_Watch out:_ `Representation` defines an **individual**, not the population (`Population` is a separate core component).

## 3. Representation, Fitness & Population

### Representation: Phenotype vs. Genotype
- Candidate solutions live in **`phenotype space`**.
- They are encoded as **`chromosomes`** in **`genotype space`**.
  - **Encoding** (`phenotype` $\to$ `genotype`): need **not** be one-to-one (multiple genotypes may encode the same phenotype).
  - **Decoding** (`genotype` $\to$ `phenotype`): every `genotype` must map **uniquely** to a single `phenotype` (slide phrasing: "must be one-to-one", preventing `1 genotype → many phenotypes` ambiguity).
- To be able to find the `global optimum`, **every feasible solution must be representable in `genotype space`**.
- **Chromosome structure:** a chromosome consists of **`genes`** at (usually fixed) positions called **`loci`** (sing. **`locus`**), each holding a value called an **`allele`**.

```text
Valid (non-1-to-1 encoding):     [A, B, C] ──┐
                                              ├──▶ Tour A-B-C-A  (unique fitness)
                                 [B, C, A] ──┘

Invalid (ambiguous decoding):                 ┌──▶ phenotype p1 (fitness = 100)
                                 genotype g ──┤
                                              └──▶ phenotype p2 (fitness = 10)
```

**8-Queens example:**
- **Phenotype:** a board configuration of 8 queens.
- **Genotype:** a permutation of `1–8`, e.g., `1 3 5 7 2 4 6 8`.
  - Using 1-indexing, the 4th gene has **`locus = 4`** and **`allele = 7`**.

_Watch out:_ Do **not** flip the direction of `encoding` vs. `decoding`:
- Two distinct `genotypes` mapping to the **same** `phenotype` is **allowed** (redundant encoding).
- One `genotype` mapping to **multiple** `phenotypes` is **forbidden** (ambiguous decoding).
- Always check whether a problem uses **0-indexing** or **1-indexing** before reporting a `locus`.

### Evaluation (Fitness) Function
- Also called **quality function** or **objective function**.
- Assigns a single real-valued **`fitness`** to each `phenotype` as the basis for selection.
- By convention, `fitness` is **maximized**.

**8-Queens example:**
- Penalty of one queen = number of queens she can check.
- Penalty of a configuration = sum of penalties of all queens (to be **minimized**).
- Lecture converts minimization to maximization via **inverse penalty**.

_Watch out:_ In 8-Queens, **`penalty = 0` is possible and is the optimal solution** (zero attacking pairs). A literal $1/\text{penalty}$ causes division by zero at the optimum. In practice, use a safe transformation such as:
$$f(c) = \frac{1}{1 + \text{penalty}(c)}$$
which maps $\text{penalty} = 0$ cleanly to the maximum fitness $f(c) = 1$.

### Population & Diversity
- Holds representations of possible solutions, usually with a **fixed size**.
- Mathematically, it is a **`multiset` of `genotypes`** (some advanced EAs also impose spatial structure, e.g., a grid).
- Selection probabilities are typically relative to the current generation.
- **`Diversity`** refers to the number of different solutions (no single universal measure: count of distinct `fitness` values, `phenotypes`, or `genotypes`).

_Watch out:_
- A **`multiset`** is a collection that **allows duplicate elements** — it is **not** a "set of sets". Two identical `genotypes` may coexist in the same generation, and this does **not** violate `decoding` (both simply decode to the same `phenotype`).
- Having 10 distinct `genotypes` does **not** guarantee 10 distinct `phenotypes` or `fitness` values: `encoding` is not necessarily one-to-one, and distinct `phenotypes` can share the same `fitness`.

## 4. Parent Selection & Exploration vs. Exploitation

### Role of Parent Selection
- Distinguishes individuals by quality so fitter solutions are more likely to reproduce and push quality upward.
- Usually **probabilistic**:
  - Better individuals have higher selection probability, but selection is **not guaranteed**.
  - Even the worst individual typically has a **non-zero probability** of being selected, which helps escape `local optima`.
- **8-Queens example (Slide 17):** pick 5 individuals randomly and take the 2 best as parents.

### Parent Selection Methods

| Aspect          | Fitness-Proportionate (`Roulette Wheel`)                              | `Tournament Selection`                                           |
| --------------- | --------------------------------------------------------------------- | ---------------------------------------------------------------- |
| Mechanism       | Select individual $i$ with probability $p_i = \frac{f_i}{\sum_j f_j}$ | Pick $k$ individuals at random; fittest wins (repeat per parent) |
| Key parameter   | Fitness values directly                                               | Tournament size $k$ (typical: $k = 2$ or $3$)                    |
| Edge behavior   | Dominating fitness fills the wheel                                    | $k = 1$: random selection (no pressure); large $k$: too greedy   |
| Scaling & signs | **Sensitive to `fitness scaling`**; breaks on negative fitness        | **No scaling or sign issues** (rank/comparison-based only)       |

**Worked numerical examples:**
- Balanced case (`Slide 18`): $f = [8, 6, 4, 2]$, $\sum_j f_j = 20 \Rightarrow p = [40\%, 30\%, 20\%, 10\%]$.
- Extreme scaling case: $f = [100, 2, 2, 1]$, $\sum_j f_j = 105 \Rightarrow p_1 = \frac{100}{105} = \frac{20}{21} \approx 95.2\%$ (one individual dominates $\Rightarrow$ `premature convergence`).
- Negative fitness case: $f = [-2, 0, 2, 4] \Rightarrow p_1 = \frac{-2}{4} = -0.5$ (invalid probability for roulette wheel; `tournament selection` compares $4 > 2 > 0 > -2$ cleanly).

_Watch out:_ Use the exact term **`selection pressure`** (not "competition pressure"). When a question asks for a probability $p_i$, always compute the exact fraction/percentage.

### Exploration vs. Exploitation & Premature Convergence

| EA Setting | Pushes `Exploitation` | Pushes `Exploration` |
| --- | --- | --- |
| `Parent selection` | Strong `selection pressure` (e.g., large $k$) | Weak `selection pressure` (e.g., small $k$) |
| `Survivor selection` | `Elitism` | `Age-based` replacement |
| `Population size` | Small | Large |
| `Mutation rate` | Low | High |

- **Exploitation:** focuses on the best solutions found so far (fast improvement, risks missing other good regions).
- **Exploration:** samples new, diverse regions (slower improvement, avoids getting trapped).
- **`Premature convergence`:** if `selection pressure` is too strong, the population collapses onto a `local optimum` before the `global optimum` is found. Individuals become nearly identical, so `diversity` is lost and **`recombination` produces no new genetic material**.
  - **Remedies:** increase `mutation rate`, reduce `selection pressure`, increase `population size`, use `age-based` replacement, or restart with injected `diversity`.
- **Opposite failure (too much exploration):** high diversity persists, fitness fluctuates randomly, and good solutions keep getting lost $\to$ increase `selection pressure`, add `elitism`, lower `mutation rate`, or reduce `population size`.

## 5. Variation Operators: Mutation & Recombination

### Classification by Arity
- **`Arity = 1` (unary):** **`mutation`** — acts on one `genotype` and returns a modified one.
- **`Arity > 1`:** **`recombination`** — merges information from multiple parents into offspring.
- **`Arity = 2`:** typically called **`crossover`**.

### Mutation
- Randomness is essential (differentiates `mutation` from deterministic unary heuristics).
- **8-Queens example:** swap values of two randomly chosen positions:
  $$1\ 3\ 5\ 7\ 2\ 4\ 6\ 8 \;\Rightarrow\; 1\ 3\ 6\ 7\ 2\ 4\ 5\ 8$$
- **Connectedness:** `mutation` can guarantee **`connectedness` of the search space** — from any candidate solution, any other solution can be reached through a finite sequence of mutations (e.g., bit flips on binary strings).

_Watch out:_ `Recombination` alone can **never** guarantee `connectedness`. If every parent in the population has the same `allele` at a locus (e.g., `0` at position 1), no crossover can ever produce a `1` there.

### Recombination for Binary Strings
- **One-point crossover:** choose one random cut point and swap the tails. Preserves contiguous segments (`building blocks`).
  - `P1: 1 0 1 | 0 1 1 0` and `P2: 0 1 0 | 1 0 0 1` $\Rightarrow$ `O1: 1 0 1 1 0 0 1`, `O2: 0 1 0 0 1 1 0`.
- **Uniform crossover:** flip a coin (binary mask) at each position independently to inherit from `P1` (`mask = 1`) or `P2` (`mask = 0`).
  - Higher mixing rate and more `diversity` than one-point crossover.

_Watch out:_ On **binary strings**, `uniform crossover` always produces valid binary strings — its risk is **disrupting well-adapted building blocks**, **not** producing invalid permutations.

### Why Binary Crossovers Fail on Permutations
Applying one-point or uniform crossover directly to permutations can create **duplicate** and **missing** values.
- **Counterexample (length 4):** `P1 = [1, 2 | 3, 4]`, `P2 = [4, 3 | 2, 1]` $\Rightarrow$ `O1 = [1, 2, 2, 1]` (repeats `1, 2`; omits `3, 4` — invalid permutation).

### Permutation Crossovers (Always Valid, No Repair Needed)

#### 1. Order Crossover (`OX`) — Slide 24
1. Choose one random crossover point and copy the first parts into the children.
2. Fill each child's second part by scanning the **other parent** starting **after the crossover point** (wrapping around), skipping values already in the child.
- **Example (cut after pos 2, 0-indexed):**
  - `P1 = [1, 3, 5 | 7, 2, 4, 6, 8]`, `P2 = [8, 7, 6 | 5, 4, 3, 2, 1]`
  - `O1`: keep `1, 3, 5`; scan `P2` from pos 3 wrapping around (`5, 4, 3, 2, 1, 8, 7, 6`), skip `{1, 3, 5}` $\to$ `4, 2, 8, 7, 6` $\Rightarrow$ **`O1 = [1, 3, 5, 4, 2, 8, 7, 6]`**
  - `O2`: keep `8, 7, 6`; scan `P1` from pos 3 wrapping around (`7, 2, 4, 6, 8, 1, 3, 5`), skip `{8, 7, 6}` $\to$ `2, 4, 1, 3, 5` $\Rightarrow$ **`O2 = [8, 7, 6, 2, 4, 1, 3, 5]`**
- **Preserves:** **relative order** of values from the other parent.

#### 2. Partially Mapped Crossover (`PMX`) — Slide 25
Goal: every gene sits at the same absolute position as in `P1` or `P2`.
- **Example (0-indexed segment positions `3–5`, mapping `7↔2`, `2↔8`, `4↔5`):**
  - `P1 = [1, 3, 5 | 7, 2, 4 | 6, 8]`
  - `P2 = [4, 6, 1 | 2, 8, 5 | 3, 7]`
  1. Copy `P1`'s segment into `O1`: `[?, ?, ?, 7, 2, 4, ?, ?]`.
  2. Map elements from `P2`'s segment (`P2[3..5] = [2, 8, 5]`):
     - `P2[3] = 2`: **skip** (`2` is already in `O1` at pos 4).
     - `P2[4] = 8` (two-hop chain): pos 4 taken by `2` $\to$ find `2` in `P2` at pos 3 (in segment) $\to$ pos 3 taken by `7` $\to$ find `7` in `P2` at pos 7 (outside) $\Rightarrow$ place `8` at **pos 7**.
     - `P2[5] = 5` (one-hop): pos 5 taken by `4` $\to$ find `4` in `P2` at pos 0 (outside) $\Rightarrow$ place `5` at **pos 0**.
     - Intermediate: `[5, ?, ?, 7, 2, 4, ?, 8]`.
  3. Fill remaining empty positions (`1, 2, 6`) from `P2` $\Rightarrow$ **`O1 = [5, 6, 1, 7, 2, 4, 3, 8]`**.
  - `O2` (swap roles of `P1` and `P2`, copy `P2`'s segment, apply reverse mapping): **`O2 = [1, 3, 4, 2, 8, 5, 6, 7]`**.
- **Termination guarantee:** the mapping chain always terminates because no cycle can stay entirely inside the segment.
- **Preserves:** **absolute position** of values.

#### 3. Cycle Crossover (`CX`) — Slide 26
Trace cycles: start at an unvisited position `i`, take `P2[i]`, find its position in `P1`, and repeat until returning to the start. Alternate cycles between parents (`O1`: Cycle 1 from `P1`, Cycle 2 from `P2`, Cycle 3 from `P1`, etc.; `O2` reverses the assignment).
- **Example (0-indexed):**
  - `P1 = [1, 3, 5, 7, 2, 4, 6, 8]`
  - `P2 = [3, 5, 1, 8, 6, 2, 4, 7]`
  - **Cycle 1 (pos `0, 1, 2`):** `P2[0]=3` (pos 1 in `P1`) $\to$ `P2[1]=5` (pos 2 in `P1`) $\to$ `P2[2]=1` (pos 0 in `P1`).
  - **Cycle 2 (pos `3, 7`):** `P2[3]=8` (pos 7 in `P1`) $\to$ `P2[7]=7` (pos 3 in `P1`).
  - **Cycle 3 (pos `4, 6, 5`):** `P2[4]=6` (pos 6 in `P1`) $\to$ `P2[6]=4` (pos 5 in `P1`) $\to$ `P2[5]=2` (pos 4 in `P1`).
  - **`O1 = [1, 3, 5, 8, 2, 4, 6, 7]`** (Cycles 1, 3 from `P1`; Cycle 2 from `P2`).
  - **`O2 = [3, 5, 1, 7, 6, 2, 4, 8]`** (Cycles 1, 3 from `P2`; Cycle 2 from `P1`).
- **Preserves:** **exact locus** (stronger position preservation than `PMX`).

### Crossover Design Principles & Overview
1. **Match the representation:** always produce valid offspring without a repair step.
2. **Preserve what matters:** pick the operator whose preserved property matches the problem.
3. **Control mixing:** higher mixing increases `diversity` but may disrupt good building blocks (`OX` preserves less positional info than `PMX` or `CX`).
4. **One or two offspring:** most operators produce 2 complementary offspring (evaluate both).
5. **Pair with mutation:** crossover cannot introduce new alleles on its own.

| Operator | Repr. | Offspring | What It Preserves | Typical Use |
| --- | --- | --- | --- | --- |
| `One-point` | Binary | 2 | Segments of genotype | General binary GA |
| `Uniform` | Binary | 2 | Independence per gene | High-mixing binary GA |
| `Order (OX)` | Permutation | 2 | Relative order | `TSP` (order matters) |
| `PMX` | Permutation | 2 | Absolute position | Scheduling (slot matters) |
| `Cycle (CX)` | Permutation | 2 | Exact locus | Strong position constraints |

_Watch out:_ On exams, match each problem directly to its operator (`TSP` $\to$ `OX`, `scheduling` $\to$ `PMX`, strict exact-locus constraints $\to$ `CX`), and **write out every mapping/cycle step** when asked to trace `PMX` or `CX`.

*(Self-study pointer from Slide 29: Potvin (1996), Sections 4 & 5, for ordinal and path representations in TSP.)*

## 6. Survivor Selection, Initialisation & Termination

### Survivor Selection (Replacement)
Often **deterministic** and keeps population size fixed:
- **`Fitness-based`:** rank parents and offspring together by fitness and keep the best.
  - **8-Queens example (Slide 30):** merge population and offspring, rank by fitness, delete the worst two.
- **`Age-based` (generational):** create as many offspring as parents and delete all parents.
  - **Risk:** if offspring fail to inherit good traits, the best solution found so far can be lost (fitness regresses).
- **`Elitism`:** combination of the two — replace mostly by age (offspring), while explicitly preserving the best individual(s) from the previous generation so best fitness never drops.

_Watch out:_ Under Slide 30's classification, merging all parents and offspring and deleting the worst is strictly **`fitness-based`**. Reserve **`elitism`** for combining `age-based` replacement with keeping the best parent(s).

### Initialisation & Termination Conditions
- **Initialisation:** usually **random**, ensuring an even spread and mixture of possible allele values (can also seed with existing solutions or problem-specific heuristics).
- **Termination conditions** (checked every iteration):
  1. Reaching a known or hoped-for target `fitness`.
  2. Reaching a maximum allowed number of generations (or fitness evaluations).
  3. Reaching a minimum level of `diversity`.
  4. Reaching a specified number of generations without `fitness` improvement.

### 8-Queens Complete Parameter Summary (Slide 32)
- Initial population: randomly generated permutations
- Termination condition: solution found **or** 10,000 fitness evaluations
- Population size: `100`
- Recombination probability: `100%`
- Mutation probability: `80%`

## 7. Working of EAs & Global Performance

### Typical Progress
- **Population distribution (Slide 33):** *begin* (spread widely across landscape) $\to$ *halfway* (clustered around better peaks) $\to$ *end* (concentrated near the global optimum and strong local optima).
- **Best fitness curve (Slide 34):** steep rapid gain early, flattening over time.

### No Need for Heuristic Initialisation (Slide 35)
- Random initialisation starts at best fitness level `a`; heuristic initialisation starts higher at level `b`.
- Because early EA progress is steep, random initialisation typically **catches up to level `b` after just `k` generations**.
- Hence, the extra effort of designing heuristic initialisation is often unnecessary.

### Anytime Behaviour & Termination (Slide 36)
- Splitting a run into two equal halves: first-half fitness gain $X$ is **much larger** than second-half gain $Y$ ($X \gg Y$).
- Due to **`anytime behaviour`** (a valid solution can be returned at any point, with diminishing returns over time), running much longer wastes compute for minimal improvement.

### Performance from a Global Perspective (Slide 37)
- A **problem-tailored method** may outperform an EA on its specific target problem, but has limited utility and performs poorly on other instances/problems.
- **`EAs` are robust:** they deliver **evenly good performance** across a wide range of problems and instances.

## 8. SA vs. Tabu Search vs. Evolutionary Algorithms

| Dimension | `Simulated Annealing` | `Tabu Search` | `Evolutionary Algorithms` |
| --- | --- | --- | --- |
| Solution(s) | Single | Single | Population |
| Memory | None | Explicit (`tabu list`) | Implicit in population |
| Escape mechanism | Random acceptance | Forced moves | Recombination & mutation |
| Determinism | Stochastic | Deterministic | Stochastic |
| Parameters | $T_0$, cooling schedule | Tenure, horizon | Pop. size, mut. rate, crossover prob. |
| Diversity | None | Via frequency memory | Built in via population |
| **Prefer when** | Large neighbourhood; simplicity needed | Combinatorial structure; reproducibility needed | Many local optima; parallelism available |
| **Avoid when** | Structure exploitable by memory | Neighbourhood too large to scan | Very tight time budget; small population converges fast |

- **Implicit memory:** EAs have no explicit history table, but the surviving genotypes/alleles in the current population implicitly encode which promising regions and traits succeeded in past generations.
- **Why avoid conditions matter:**
  - `Tabu Search` scans the entire neighbourhood deterministically each step $\to$ prohibitive when $|N(x)|$ is huge.
  - `EA` evaluates an entire population per generation $\to$ under a tight time budget, shrinking population size triggers `premature convergence`.
- **Metaheuristics & hybrids:** All three are **metaheuristics** — general frameworks given a representation and evaluation function, and **none guarantees finding the `global optimum`**. In practice, **hybrid approaches** (e.g., `SA` with restarts, `Tabu Search` with randomised tenure, or `EA` + `local search` where EA does global exploration and local search refines inside promising basins) often outperform any single method.

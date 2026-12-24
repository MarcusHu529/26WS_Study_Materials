## a) GPT-2 Architecture & Parameter Count
### 1. Lecture 5 vs. PyTorch notation
Lecture 5 treats one sample as a column vector with left-multiplication. PyTorch and Exercise 6 stack all $n$ token vectors as *rows* of $X \in \mathbb{R}^{n \times d}$ and multiply projection matrices from the *right* so all tokens are computed in parallel.

| Concept | Lecture 5 (column convention) | Exercise 6 / PyTorch (row convention) |
| --- | --- | --- |
| Token / embedding dimension | $\lvert J \rvert$ | $d$ |
| Per-head query / key / value dim | $\lvert K \rvert = \lvert K' \rvert$ | $d / h$ (assuming $h \mid d$) |
| Sequence length (num. tokens) | $\lvert S \rvert$ | $n$ |
| Token representation | $x_s \in \mathbb{R}^{\lvert J \rvert}$ | Row of $X \in \mathbb{R}^{n \times d}$ |
| Query projection | $\theta_q x_s$, $\theta_q \in \mathbb{R}^{\lvert K \rvert \times \lvert J \rvert}$ | $X W_i^Q + \mathbf{1}_n b_i^Q$, $W_i^Q \in \mathbb{R}^{d \times (d/h)}$ |

Taking the transpose explains the flipped matrix shape:
$$
(\theta_q x_s)^T = x_s^T \theta_q^T \implies W_i^Q = \theta_q^T \in \mathbb{R}^{d \times (d/h)}
$$
The fixed ones vector $\mathbf{1}_n \in \mathbb{R}^{n \times 1}$ only broadcasts each bias row across all $n$ positions. It has *no* learnable parameters.

### 2. Pre-LayerNorm transformer block (Figure 1)
GPT-2 places `LayerNorm` *inside* each residual branch (Pre-LayerNorm):
```text
x ──► LayerNorm ──► MultiHeadAttention ──► (+) ──► LayerNorm ──► FFN ──► (+) ──► output
 │                                          ▲     │                       ▲
 └──────────────────────────────────────────┘     └───────────────────────┘
```
A `torch.nn.Linear(in, out)` layer with bias has $\text{in} \cdot \text{out}$ weights plus $\text{out}$ biases.

- **FFN (two linear layers with bias, $d \to 4d \to d$):**
  - Up-projection ($d \to 4d$): $d \cdot 4d + 4d = 4d^2 + 4d$
  - Down-projection ($4d \to d$): $4d \cdot d + d = 4d^2 + d$
  - Total: $8d^2 + 5d$
- **LayerNorms (2 modules per block):**
  - Each `LayerNorm` computes $x' = \frac{x - \mathbb{E}[x]}{\sqrt{\operatorname{Var}[x] + \epsilon}} * \gamma + \beta$ with learnable $\gamma, \beta \in \mathbb{R}^d$ ($2d$ parameters). Data statistics $\mathbb{E}[x], \operatorname{Var}[x]$ and constant $\epsilon$ are not learnable.
  - Figure 1 contains *2* `LayerNorm` layers per block (one before `MultiHeadAttention`, one before `FFN`).
  - Total: $2 \times 2d = 4d$
- **MultiHeadAttention ($h$ heads + output projection):**
  - Per head $i \in \{1, \dots, h\}$: $W_i^Q, W_i^K, W_i^V \in \mathbb{R}^{d \times (d/h)}$ and $b_i^Q, b_i^K, b_i^V \in \mathbb{R}^{1 \times (d/h)}$ give $3d\frac{d}{h} + 3\frac{d}{h}$.
  - Across all $h$ heads: $h\left(\frac{3d^2}{h} + \frac{3d}{h}\right) = 3d^2 + 3d$.
  - Output projection $W^O \in \mathbb{R}^{d \times d}$, $b_O \in \mathbb{R}^{1 \times d}$: $d^2 + d$.
  - Total: $(3d^2 + 3d) + (d^2 + d) = 4d^2 + 4d$.
  - *Independent of $h$:* $h$ cancels with $d/h$ because splitting $d$ into $h$ subspaces of size $d/h$ preserves the total dimension $h \cdot (d/h) = d$.
  - Connection to Lecture 5: without biases and with $\lvert K \rvert = \lvert K' \rvert = \lvert J \rvert = \lvert J' \rvert = d$, one attention layer has $4\lvert K \rvert \lvert J \rvert = 4d^2$ parameters.
- **One transformer block:**
$$
(8d^2 + 5d) + 4d + (4d^2 + 4d) = 12d^2 + 13d
$$
- **Embeddings (paid once, NOT multiplied by $L$):**
  - Vocabulary embeddings ($V = 50{,}257$): $Vd$.
  - Learnable position embeddings $P_E \in \mathbb{R}^{P \times d}$ ($P = 1{,}024$): $Pd$.
  - Both run *once* at the input to map discrete tokens and positions into $\mathbb{R}^d$. Every layer in the stack operates directly on those $\mathbb{R}^d$ vectors.

_Practical note:_ GPT-2 uses *weight tying*: it reuses the $V \times d$ vocabulary embedding matrix as the final output projection back to vocabulary logits. Real GPT-2 also includes one extra final `LayerNorm` ($2d$) after the last block, which Table 1 omits.

### 3. Why FFN up-projects, applies GELU, and down-projects
For each token row vector $x \in \mathbb{R}^{1 \times d}$, the `FFN` computes:
$$
\operatorname{FFN}(x) = \operatorname{GELU}(x W_1 + b_1)\, W_2 + b_2, \qquad W_1 \in \mathbb{R}^{d \times 4d},\;\; W_2 \in \mathbb{R}^{4d \times d}
$$

- **Up-projection ($d \to 4d$):** Each column of $W_1$ computes a dot product with $x$, acting as $4d$ parallel feature detectors per token. Expanding to $4d$ gives higher capacity for separating non-linear patterns (`4x` is an empirical sweet spot from the Transformer and GPT-2 architectures, not a strict theorem).
- **`GELU` in the middle ($\operatorname{GELU}(z) = z \cdot \Phi(z)$):** A smooth version of `ReLU` applied *element-wise* across the $4d$ hidden features of each token (shape stays `(B, N, 4d)`). It passes strong positive activations through, suppresses negative ones near $0$, and *breaks linearity*. Without `GELU`, $(x W_1) W_2 = x(W_1 W_2)$ collapses into a single $d \times d$ linear map with zero extra expressive power.
- **1D intuition ($d = 1 \to 4 \to 1$):** To sculpt a non-linear bump around $y \approx 0.5$, $W_1$ creates shifted linear detectors, `GELU` turns each detector into a non-linear switch/hinge, and $W_2$ recombines only the active switches. More hidden neurons ($4d$ instead of $d$) provide more switches to approximate complex functions.
- **Down-projection ($4d \to d$):** Recombines active features back into $\mathbb{R}^d$. This is required by the *residual connection* (`x = x + FFN(LN(x))`) and allows $L$ identical blocks to be stacked.
- **Role split:** `MultiHeadAttention` mixes information *across tokens* (horizontal); `FFN` transforms *each token independently* (vertical).

### 4. Completed Table 1 ($V = 50{,}257$, $P = 1{,}024$)

| Component | Parameters |
| --- | --- |
| `FFN` | $8d^2 + 5d$ |
| `LayerNorms` | $4d$ |
| `MultiHeadAttention` | $4d^2 + 4d$ |
| Vocabulary Embeddings | $Vd$ |
| Position Embedding (learnable) | $Pd$ |
| One transformer block (stack unit) | $12d^2 + 13d$ |
| One transformer block and embeddings | $12d^2 + 13d + Vd + Pd$ |

Using $\text{Transformer stack} = L(12d^2 + 13d)$ and $\text{Total} = L(12d^2 + 13d) + Vd + Pd$:

| Layers ($L$) | $d$ | Transformer stack (all layers) | Vocabulary | Positions | Total |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 12 | 768 | 85,054,464 | 38,597,376 | 786,432 | **124,438,272** |
| 24 | 1024 | 302,309,376 | 51,463,168 | 1,048,576 | **354,821,120** |
| 36 | 1280 | 708,387,840 | 64,328,960 | 1,310,720 | **774,027,520** |
| 48 | 1600 | 1,475,558,400 | 80,411,200 | 1,638,400 | **1,557,608,000** |

### 5. Common mistakes
- _Watch out:_ **Linear biases:** Include `+ out_features`, not just `in_features * out_features`.
- _Watch out:_ **Count modules in the diagram:** Figure 1 has *2* `LayerNorm`s per block, so the total is $4d$ (not $2d$).
- _Watch out:_ **All four projections in MHA:** Count $W_i^Q, W_i^K, W_i^V$ across all $h$ heads, their biases $b_i^Q, b_i^K, b_i^V$, *and* the output projection $(W^O, b_O)$.
- _Watch out:_ **Don't double-count `4d`:** One block's linear terms sum to $5d + 4d + 4d = 13d$. Adding another $+4d$ wrongly gives $12d^2 + 17d$.
- _Watch out:_ **Features, not samples:** `GELU` gates the $4d$ hidden feature channels *inside* each token element-wise — it does not discard or zero out entire tokens/samples.

## b) Scaled Dot-Product Attention ($1/\sqrt{d_k}$)
### 1. Setup and assumptions
For query $q \in \mathbb{R}^{d_k}$ and key $k \in \mathbb{R}^{d_k}$, the unscaled score is:
$$
q^T k = \sum_{i=1}^{d_k} q_i k_i
$$
Assumptions:
- All $2d_k$ scalars $q_1, \dots, q_{d_k}, k_1, \dots, k_{d_k}$ are *mutually independent*.
- For every $1 \le i \le d_k$: $\mathbb{E}[q_i] = \mathbb{E}[k_i] = 0$ and $\operatorname{Var}[q_i] = \operatorname{Var}[k_i] = 1$.

Prerequisite probability rules:
1. Linearity of expectation (no independence needed): $\mathbb{E}[A + B] = \mathbb{E}[A] + \mathbb{E}[B]$.
2. Product rule (requires independence): $\mathbb{E}[AB] = \mathbb{E}[A]\,\mathbb{E}[B]$ (and $\mathbb{E}[A^2 B^2] = \mathbb{E}[A^2]\,\mathbb{E}[B^2]$).
3. Variance identity: $\operatorname{Var}[X] = \mathbb{E}[X^2] - (\mathbb{E}[X])^2 \iff \mathbb{E}[X^2] = \operatorname{Var}[X] + (\mathbb{E}[X])^2$.
4. Variance of independent sums & scaling: $\operatorname{Var}[A + B] = \operatorname{Var}[A] + \operatorname{Var}[B]$ (requires independence) and $\operatorname{Var}[cX] = c^2 \operatorname{Var}[X]$ for constant $c$.

### 2. Proof
1. **Expectation of a single term and the sum:**
   By independence of $q_i$ and $k_i$, $\mathbb{E}[q_i k_i] = \mathbb{E}[q_i]\,\mathbb{E}[k_i] = 0 \cdot 0 = 0$.
   By linearity of expectation (no independence needed for the sum):
$$
\mathbb{E}[q^T k] = \sum_{i=1}^{d_k} \mathbb{E}[q_i k_i] = \sum_{i=1}^{d_k} 0 = 0
$$
2. **Variance of a single term:**
   Rearranging the variance identity gives $\mathbb{E}[q_i^2] = \operatorname{Var}[q_i] + (\mathbb{E}[q_i])^2 = 1 + 0^2 = 1$, and likewise $\mathbb{E}[k_i^2] = 1$.
   Since $q_i$ and $k_i$ are independent, $q_i^2$ and $k_i^2$ are independent:
$$
\operatorname{Var}[q_i k_i] = \mathbb{E}[q_i^2 k_i^2] - (\mathbb{E}[q_i k_i])^2 = \mathbb{E}[q_i^2]\,\mathbb{E}[k_i^2] - 0^2 = 1 \cdot 1 = 1
$$
3. **Variance of the dot product:**
   Mutual independence of $q_1, \dots, q_{d_k}, k_1, \dots, k_{d_k}$ implies the product terms $q_1 k_1, \dots, q_{d_k} k_{d_k}$ are mutually independent (covariances vanish):
$$
\operatorname{Var}[q^T k] = \operatorname{Var}\!\left[\sum_{i=1}^{d_k} q_i k_i\right] = \sum_{i=1}^{d_k} \operatorname{Var}[q_i k_i] = \sum_{i=1}^{d_k} 1 = d_k
$$
4. **Variance after scaling by $1/\sqrt{d_k}$:**
   Since $1/\sqrt{d_k}$ is a constant:
$$
\operatorname{Var}\!\left[\frac{q^T k}{\sqrt{d_k}}\right] = \left(\frac{1}{\sqrt{d_k}}\right)^2 \operatorname{Var}[q^T k] = \frac{1}{d_k} \cdot d_k = 1
$$

### 3. Why scaling matters (`softmax` saturation)
Without scaling, the score standard deviation grows as $\sqrt{d_k}$. Large logits push `softmax` into its saturated region, producing near one-hot weights with near-zero derivatives (*vanishing gradients*). By the chain rule, weight updates to $W^Q$ and $W^K$ shrink to nearly zero and training stalls.

Worked 2-key example (derivative of 2-class softmax with output probability $p$ is $p(1 - p)$):

| Score vector $z$ | $\operatorname{softmax}(z)$ | Local gradient $p(1 - p)$ |
| --- | --- | --- |
| $[1,\; 0]$ (moderate) | $\approx [0.73,\; 0.27]$ | $\approx 0.20$ (healthy) |
| $[10,\; 0]$ (large) | $\approx [0.99995,\; 0.00005]$ | $\approx 0.00005$ (vanishing) |

### 4. Do these assumptions hold in reality?
**No — both are idealized.**
- **Mutual independence fails:** All coordinates of $q = x_s W^Q + b^Q$ are linear combinations of the same token vector $x_s$, so they are correlated. Tokens in a sequence are correlated, self-attention at $s = t$ uses the exact same vector $x_s$ for both $q$ and $k$, and training explicitly learns to align $q$ and $k$ for relevant pairs.
- **Zero mean / unit variance fails:** `LayerNorm` applies learnable $\gamma, \beta$, and trained projections $W^Q, W^K, b^Q, b^K$ freely shift coordinate means and variances.
- **Why $1/\sqrt{d_k}$ still helps:** At initialization (random weights, zero biases, normalized inputs), the assumptions hold *approximately*. Scaling prevents immediate saturation and keeps attention logits on a dimension-independent scale.

### 5. Common mistakes
- _Watch out:_ **Sign on variance rearrangement:** $\mathbb{E}[X^2] = \operatorname{Var}[X] + (\mathbb{E}[X])^2$ (plus, not minus). The zero-mean case hides the error, but non-zero means fail immediately.
- _Watch out:_ **Square root vs. square:** Scale by $1/\sqrt{d_k}$ (standard deviation), not $1/d_k^2$.
- _Watch out:_ **Justify conceptual "No" answers:** Always tie the failure back to $q = x_s W^Q + b^Q$ and $k = x_t W^K + b^K$.

## c) Classifying 2D Line Points vs. Uniform Noise
### 1. Problem structure and design choices
Each instance from [[data.py]] is an unordered set $P = \{p_1, \dots, p_N\} \subset [0, 1]^2$ with $N = n_l p_l + p_n$ and binary labels $y_p \in \{0, 1\}$ (`1` = horizontal line, `0` = uniform noise). Points are randomly shuffled via `torch.randperm`.

- **Why a point-by-point MLP fails:** Line $y$-levels are sampled uniformly at random in $[0, 1]$, just like noise points. One isolated point $(x_p, y_p)$ carries almost no signal; the model must compare its *$y$-coordinate* against the other points in $P$ to spot horizontal clusters.
- **No positional embeddings:** Array index is meaningless after shuffling. Omitting index positional embeddings makes the network *permutation-equivariant* and allows inference on any set size $N$.
- **No causal mask (bidirectional self-attention):** With a causal mask, a line point shuffled to index `0` could attend only to itself and see zero neighbors. Every point must attend to *all* points in $P$ (`attn_mask=None`).
- **Nonlinear input embedding:** Using `Linear(2, d) -> GELU -> Linear(d, d)` allows dot-product attention $q^T k$ to approximate nonlinear similarity metrics such as $-(y_i - y_j)^2$.
- **Loss & output shape:** `nn.BCEWithLogitsLoss()` operates directly on raw logits of shape `(B, N)` (no `sigmoid` inside `forward`). Apply `self.head(x).squeeze(-1)` to map `(B, N, 1)` $\to$ `(B, N)` safely.

### 2. PyTorch implementation (Pre-LN Transformer encoder)
```python
import torch
from torch import nn

class TransformerBlock(nn.Module):
    def __init__(self, d: int, num_heads: int):
        super().__init__()
        self.ln1 = nn.LayerNorm(d)
        self.attn = nn.MultiheadAttention(
            embed_dim=d, num_heads=num_heads, batch_first=True
        )
        self.ln2 = nn.LayerNorm(d)
        self.ffn = nn.Sequential(
            nn.Linear(d, 4 * d),
            nn.GELU(),
            nn.Linear(4 * d, d),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        h = self.ln1(x)
        attn_out, _ = self.attn(h, h, h, need_weights=False)
        x = x + attn_out
        x = x + self.ffn(self.ln2(x))
        return x

class LinePointClassifier(nn.Module):
    def __init__(self, d: int = 64, num_heads: int = 4, num_layers: int = 3):
        super().__init__()
        self.input_embed = nn.Sequential(
            nn.Linear(2, d),
            nn.GELU(),
            nn.Linear(d, d),
        )
        self.blocks = nn.ModuleList([
            TransformerBlock(d, num_heads) for _ in range(num_layers)
        ])
        self.final_ln = nn.LayerNorm(d)
        self.head = nn.Linear(d, 1)

    def forward(self, points: torch.Tensor) -> torch.Tensor:
        x = self.input_embed(points)
        for block in self.blocks:
            x = block(x)
        x = self.final_ln(x)
        return self.head(x).squeeze(-1)
```

Role of each code part (Chunks 1–3):
- **`TransformerBlock` (Chunk 1 — 1 layer):** Runs one Pre-LN attention + `FFN` block with shape `(B, N, d) -> (B, N, d)`. On its own it cannot take raw 2D coordinates `(x, y)` or output binary logits.
- **`LinePointClassifier` (Chunk 2 — complete forward model $f_\theta$):** Connects raw inputs to per-point scores (weights start random until trained):
  - `input_embed` (`2 -> d -> GELU -> d`): maps `(B, N, 2) -> (B, N, d)` into a nonlinear feature space.
  - `blocks` (`3 × TransformerBlock`): runs 3 rounds of cross-point attention + per-point `FFN` (`(B, N, d) -> (B, N, d)`).
  - `final_ln` + `head` (`d -> 1`) + `.squeeze(-1)`: collapses each point's vector into 1 raw logit (`(B, N)`).
- **Training loop & `evaluate()` (Chunk 3 — learning $\theta$ and testing):**
  - Training loop (`model.train()`): repeats the 5-step update on `train_loader` — `optimizer.zero_grad()` (clears previous batch gradients), `logits = model(points)` (forward pass), `BCEWithLogitsLoss`, `loss.backward()` (backpropagation computing $\nabla_\theta \mathcal{L}$), and `optimizer.step()` (`AdamW` update).
  - `evaluate()` (`model.eval()` + `torch.no_grad()`): freezes weights and disables gradient tracking on unseen validation/test sets, thresholds `preds = (logits > 0).float()`, and counts `tp, fp, fn, tn` to report Loss, Accuracy, and F1.

### 3. Experimental results and generalization analysis (Part c.2)
- **Training setup:** `ParallelLinesDataset(lines=2, num_points_per_line=10, noise=20, sigma=0.01, size=5000)`, val `size=1000`, `d=64`, `num_heads=4`, `num_layers=3`, `batch_size=64`, `AdamW(lr=1e-3)`, 30 epochs.
- **Baseline convergence:** Epoch 1 (`Val Loss: 0.6931 | Val Acc: 0.4943 | Val F1: 0.4356`) $\to$ Epoch 30 (`Val Loss: 0.1784 | Val Acc: 0.9373 | Val F1: 0.9397`), close to the Bayes limit because uniform noise points occasionally land inside line bands by pure chance.

Zero-shot evaluation of the *same* frozen model (`size=500` per setting; baseline parameters held constant except the swept axis):

| Sweep | Setting | Acc | F1 | Loss |
| --- | --- | ---: | ---: | ---: |
| Lines ($n_l$) | `nl=1` | 0.9122 | 0.8828 | 0.2417 |
| Lines ($n_l$) | `nl=2` (train) | 0.9403 | 0.9424 | 0.1692 |
| Lines ($n_l$) | `nl=3` | 0.8774 | 0.8988 | 0.3907 |
| Lines ($n_l$) | `nl=4` | 0.7550 | 0.7981 | 1.0471 |
| Lines ($n_l$) | `nl=5` | 0.6837 | 0.7424 | 1.5204 |
| Points/line ($p_l$) | `pl=3` | 0.6956 | 0.5508 | 1.0411 |
| Points/line ($p_l$) | `pl=5` | 0.8462 | 0.8065 | 0.4522 |
| Points/line ($p_l$) | `pl=10` (train) | 0.9452 | 0.9470 | 0.1613 |
| Points/line ($p_l$) | `pl=20` | 0.9204 | 0.9390 | 0.2423 |
| Noise points ($p_n$) | `pn=5` | 0.8788 | 0.9194 | 0.3559 |
| Noise points ($p_n$) | `pn=20` (train) | 0.9417 | 0.9439 | 0.1694 |
| Noise points ($p_n$) | `pn=50` | 0.8667 | 0.8092 | 0.4154 |
| Noise points ($p_n$) | `pn=100` | 0.7365 | 0.5396 | 0.8842 |
| Noise std ($\sigma$) | `sigma=0.0` | 0.9587 | 0.9603 | 0.1235 |
| Noise std ($\sigma$) | `sigma=0.01` (train) | 0.9396 | 0.9419 | 0.1719 |
| Noise std ($\sigma$) | `sigma=0.02` | 0.8766 | 0.8770 | 0.3458 |
| Noise std ($\sigma$) | `sigma=0.05` | 0.7504 | 0.7392 | 0.9458 |
| Noise std ($\sigma$) | `sigma=0.1` | 0.6323 | 0.6165 | 1.6169 |

- **Number of lines ($n_l$) & noise points ($p_n$):** Both increase total set size $N$ while keeping $p_l = 10$ fixed, shrinking each line's share (e.g., $10/40 = 25\%$ at training vs. $10/70 \approx 14\%$ at `nl=5`, $10/120 \approx 8\%$ at `pn=100`). Because `softmax` weights sum to $1$, attention measures *relative fraction* rather than absolute count and gets diluted. The model also overfits the training $N = 40$, 50% positive prior. Geometrically, more lines cause more random noise overlap, and `pn=100` creates accidental horizontal noise clusters (false positives, driving F1 down to `0.540`).
- **Points per line ($p_l$):** Asymmetric behavior. Denser lines (`pl=20`, F1 `0.939`) strengthen the horizontal cluster signal and generalize well. Sparse lines (`pl=3`, F1 `0.551`) fall below the learned density threshold and look like chance noise.
- **Noise std ($\sigma$):** The frozen model keeps a fixed $y$-similarity bandwidth tuned to $\sigma = 0.01$. Cleaner test data (`sigma=0.0`, Acc `0.959`) falls dead-center inside that window and *beats* training performance. Larger $\sigma$ (`0.05, 0.1`) scatters line points outside that window and intrinsically blurs bands into the uniform unit square.
- **How to improve generalization:** Randomize $(n_l, p_l, p_n, \sigma)$ during training (domain randomization — sample parameters per batch, or pad variable-$N$ batches with `key_padding_mask`).

### 4. Common mistakes
- _Watch out:_ **Coordinates, not labels:** At inference time, labels are unknown. Points compare *$y$-coordinates* across the set.
- _Watch out:_ **Bidirectional vs. causal:** Unordered sets need *unmasked* self-attention (`attn_mask=None`), never a causal mask.
- _Watch out:_ **PyTorch API hygiene:** Use `logits.squeeze(-1)` (bare `.squeeze()` breaks when $B = 1$), store blocks in `nn.ModuleList` (plain Python `list` hides parameters from `model.parameters()` and `.to(device)`), and unpack `attn_out, _ = self.attn(...)`.
- _Watch out:_ **Frozen model vs. test data:** At `sigma=0.0`, the *test data* is cleaner — the *model's* learned tolerance window itself did not change.
- _Watch out:_ **Training vs. evaluation loop:** Always call `optimizer.zero_grad()` each training batch (otherwise gradients accumulate across batches), and wrap evaluation in `model.eval()` + `with torch.no_grad():`.

## Key Takeaways
1. **Block scaling rule:** One Pre-LN GPT-2 block costs $12d^2 + 13d$ parameters ($\frac{2}{3}$ `FFN`, $\frac{1}{3}$ `MHA`, independent of head count $h$); embeddings ($Vd + Pd$) are paid once.
2. **Row vs. column convention:** Stacking tokens as rows of $X \in \mathbb{R}^{n \times d}$ transposes every weight matrix relative to Lecture 5's column-vector formulation and multiplies from the right.
3. **Why $1/\sqrt{d_k}$:** Under i.i.d. zero-mean, unit-variance coordinates, $\operatorname{Var}[q^T k] = d_k$. Dividing by $\sqrt{d_k}$ restores $\operatorname{Var} = 1$ and prevents `softmax` saturation and vanishing gradients.
4. **Sets vs. sequences:** Whenever input order is arbitrary (shuffled point clouds, graphs, sets), drop index positional embeddings and use unmasked bidirectional attention.
5. **Softmax dilution cue:** Standard `softmax` normalizes over all $N$ tokens, so models trained at a single set size $N$ degrade when $N$ grows unless trained with parameter randomization or size-invariant aggregation.

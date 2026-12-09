Source: [[ML Attention and transformers.pdf|ML Attention and Transformers slides]]
## 1. Attention as a learnable prediction function

For a set of samples $S$, attention relates the current input $x$ to every sample $x_s$ and aggregates their information:

Formally, the slide setup uses labelled data $(S,X,x,y)$, where $x:S\to X$ assigns a feature vector to every sample and $y:S\to\{0,1\}$ assigns its label.

$$
f_\theta(x)=\sum_{s\in S}\alpha_{\theta''}(x,x_s)g_{\theta'}(x_s).
$$

- $g_{\theta'}(x_s)$ is the value produced from sample $s$.
- $\beta_{\theta''}(x,x_s)$ is a raw relevance score.
- $\alpha_{\theta''}(x,x_s)$ is the normalized attention weight.

### Attention weights

$$
\alpha_{\theta''}(x,x_s)=
\frac{\exp(\beta_{\theta''}(x,x_s))}
{\sum_{s'\in S}\exp(\beta_{\theta''}(x,x_{s'}))}.
$$

Softmax makes every weight positive and makes all weights sum to $1$. Attention therefore forms a weighted average over values; it does not simply select one sample.

## 2. Query, key, and value

For $x\in\mathbb R^J$, dot-product attention uses learned transformations:

$$
q(x)=\theta_qx,\qquad k(x')=\theta_kx',\qquad v(x')=\theta'x'.
$$

The relevance score is

$$
\beta(x,x')=\langle \theta_qx,\theta_kx'\rangle.
$$

In the scalar special case from the slides, the value map is

$$
g_{\theta'}(x)=\langle\theta',x\rangle.
$$

- **Query:** what the current input is looking for.
- **Key:** what another input offers for matching.
- **Value:** the information that the matched sample contributes.

The slides also define **Mahalanobis-distance attention**:

$$
\beta(x,x')=-\lVert\theta''(x-x')\rVert_2^2.
$$

## 3. Attention layer for supervised learning

The ML slides extend the weighted value aggregate with a learned readout and final prediction:

$$
f_\theta(x)=
\left\langle \theta^{\mathrm{fin}},
\theta^\uparrow\sum_{s\in S}\alpha(x,x_s)g_{\theta'}(x_s)
\right\rangle.
$$

For one vector-valued attention layer, the trainable parts are:

| Parameter | Role | Number of parameters |
| --- | --- | --- |
| $\theta'$ | value map | $\lvert K'\rvert\cdot\lvert J\rvert$ |
| $\theta_q$ | query map | $\lvert K\rvert\cdot\lvert J\rvert$ |
| $\theta_k$ | key map | $\lvert K\rvert\cdot\lvert J\rvert$ |
| $\theta^\uparrow$ | readout map | $\lvert K'\rvert\cdot\lvert J'\rvert$ |

$\theta^{\mathrm{fin}}$ is the final prediction vector and is not counted as part of the attention head in the slide's parameter count.

### How the parameter count is derived

For a matrix with $r$ output coordinates and $c$ input coordinates, there are $r\cdot c$ trainable entries. Here:

- $J$ is the input-feature dimension.
- $K$ is the query/key dimension.
- $K'$ is the value dimension.
- $J'$ is the dimension after the readout.

Therefore, the total for one attention layer is

$$
\lvert K'\rvert\lvert J\rvert
+2\lvert K\rvert\lvert J\rvert
+\lvert K'\rvert\lvert J'\rvert.
$$

For the common choice $J'=J$ and $K'=K$, every term becomes $\lvert K\rvert\lvert J\rvert$, so the total is $4\lvert K\rvert\lvert J\rvert$, excluding $\theta^{\mathrm{fin}}$.

## 4. Transformer block

A transformer first applies an attention head to every sample, then applies the same feed-forward network to each resulting representation:

$$
\operatorname{FFN}(z)=\theta^\downarrow[\theta^\uparrow z]_+,
\qquad [r]_+=\max(0,r).
$$

- Attention exchanges information between samples.
- The feed-forward network transforms each sample representation independently.
- Residual connections add an earlier representation back to a later one, helping preserve information and supporting deeper stacks.

### Residual equations and dimensions

Let $a_s$ be the attention output for sample $s$. The first residual connection is

$$
z_s=x_s+a_s.
$$

This requires $x_s$ and $a_s$ to have the same dimension, so the attention output dimension must equal the input dimension. Let the feed-forward output be

$$
r_s=\theta^\downarrow[\theta^\uparrow z_s]_+.
$$

The second residual connection is

$$
y_s=z_s+r_s.
$$

This requires $r_s$ to have the same dimension as $z_s$. When all these representations have dimension $J$, transformer blocks can be chained.

### Bias terms

A linear map with bias is

$$
\tilde\theta x+b.
$$

The slides absorb the bias into matrix multiplication by augmenting the input:

$$
\begin{bmatrix}b&\tilde\theta\end{bmatrix}
\begin{bmatrix}1\\x\end{bmatrix}
=b+\tilde\theta x.
$$

#### Numerical example

Let

$$
\tilde\theta=\begin{bmatrix}2&1\end{bmatrix},
\quad x=\begin{bmatrix}4\\2\end{bmatrix},
\quad b=5.
$$

Then

$$
\tilde\theta x+b=2(4)+1(2)+5=15.
$$

With augmentation,

$$
\begin{bmatrix}5&2&1\end{bmatrix}
\begin{bmatrix}1\\4\\2\end{bmatrix}
=5+8+2=15.
$$

## 5. Language transformers

Given previous tokens at positions

$$
P=\{-1,-2,\ldots,-n\},
$$

the task is to predict the token at position $0$.

Each sample combines a one-hot encoding of its token with a one-hot encoding of its position. An embedding maps this token-and-position representation to $\mathbb R^J$. Transformer layers process these embeddings, and a final projection maps the result to one score per vocabulary token.

Equivalently, the sample set is $S=T\times P$: one sample for each observed token-position pair.

## 6. Vision transformers — ML overview

For an image of size $H\times W\times C$, split the image into patches of size $n\times n\times C$. If $n$ divides $H$ and $W$, the number of patches is

$$
k=\frac{HW}{n^2}.
$$

Each patch is one attention sample. It is paired with positional information and embedded before transformer processing. The detailed Vision Transformer construction, multi-head attention, and causal masking are covered in the Computer Vision notes.

If $p_s$ is a patch and $e_s$ is its one-hot position, the embedding has the form

$$
\begin{bmatrix}\theta^{\mathrm{em}}&\theta^{\mathrm{pos}}\end{bmatrix}
\begin{bmatrix}p_s\\e_s\end{bmatrix}
=\theta^{\mathrm{em}}p_s+\theta^{\mathrm{pos}}e_s.
$$

## 7. Key takeaways

1. Attention computes a weighted average of values from all samples.
2. Queries and keys determine relevance; values determine contributed information.
3. A transformer combines attention, a non-linear feed-forward network, and residual connections.
4. Language tokens and image patches can both be treated as samples after embedding.


Source: [[CV Attention and transformers.pdf|CV Attention and Transformers slides]]
## 1. Attention heads

For a set of samples $S$, attention maps a current sample $x$ to a weighted average of values from all samples:

The formal slide setup is labelled data $(S,X,x,y)$, where $x:S\to X$ assigns features to samples and $y:S\to\{0,1\}$ assigns labels.

$$
h_\theta(x)=\sum_{s\in S}\alpha_{\theta''}(x,x_s)g_{\theta'}(x_s).
$$

The weights are produced by softmax-normalizing relevance scores:

$$
\alpha_{\theta''}(x,x_s)=
\frac{\exp(\beta_{\theta''}(x,x_s))}
{\sum_{s'\in S}\exp(\beta_{\theta''}(x,x_{s'}))}.
$$

Thus $\alpha(x,x_s)>0$ and $\sum_{s\in S}\alpha(x,x_s)=1$.

### Query, key, and value

For feature vectors in $\mathbb R^J$, dot-product attention uses

$$
q(x)=\theta_qx,\qquad k(x')=\theta_kx',\qquad v(x')=\theta'x',
$$

with score

$$
\beta(x,x')=\langle q(x),k(x')\rangle.
$$

- **Query:** what the current sample seeks.
- **Key:** what another sample offers for matching.
- **Value:** what that sample contributes after matching.

The slides also define Mahalanobis-distance attention:

$$
\beta(x,x')=-\lVert\theta''(x-x')\rVert_2^2.
$$

## 2. Multi-head attention

Several heads can learn different relevance and value transformations in parallel. Their outputs are concatenated and mixed by an output projection:

$$
x\longmapsto
\theta^{\mathrm{out}}
\begin{bmatrix}
h_{\theta_1}(x)\\
\vdots\\
h_{\theta_m}(x)
\end{bmatrix}.
$$

Equivalently, the output projection can be partitioned into blocks, so every head is projected and the projected results are summed.

### Dimensions: a worked example

If there are $m$ heads and every head returns a $16$-dimensional vector, concatenation produces a $16m$-dimensional vector. For four heads:

$$
h_1,h_2,h_3,h_4\in\mathbb R^{16}
\quad\Longrightarrow\quad
\begin{bmatrix}h_1\\h_2\\h_3\\h_4\end{bmatrix}\in\mathbb R^{4\cdot16}=\mathbb R^{64}.
$$

If the desired output dimension is also $64$, then

$$
\theta^{\mathrm{out}}\in\mathbb R^{64\times64}.
$$

The number $256$ would arise only if four heads each produced $64$ dimensions: $4\cdot64=256$.

For the lecture's common choice

$$
J'=J,\qquad |K|=|K'|=|J|/m,
$$

multi-head attention has

$$
4|J|^2
$$

parameters: query, key, and value maps for all heads, plus the shared output projection.

### How the multi-head parameter count is derived

For one head, the value, query, and key maps contain

$$
\lvert K'\rvert\lvert J\rvert,
\qquad
\lvert K\rvert\lvert J\rvert,
\qquad
\lvert K\rvert\lvert J\rvert
$$

parameters. With $m$ heads, multiply these three counts by $m$. The output projection has $\lvert J'\rvert\cdot m\lvert K'\rvert$ parameters. Hence the total is

$$
m\bigl(\lvert K'\rvert\lvert J\rvert+2\lvert K\rvert\lvert J\rvert\bigr)
+\lvert J'\rvert m\lvert K'\rvert.
$$

With $J'=J$ and $\lvert K\rvert=\lvert K'\rvert=\lvert J\rvert/m$, the first part is $3\lvert J\rvert^2$ and the output projection contributes $\lvert J\rvert^2$, giving $4\lvert J\rvert^2$.

## 3. Transformer blocks

A transformer block contains:

1. multi-head attention, which exchanges information between samples;
2. a feed-forward network, applied independently to every sample;
3. residual connections.

The feed-forward network is

$$
\operatorname{FFN}(z)=\theta^\downarrow[\theta^\uparrow z]_+,
\qquad [r]_+=\max(0,r).
$$

The first residual adds the original input to the attention output. A second residual adds the feed-forward input to the feed-forward output. These additions require matching representation dimensions. When $J=J'=J''$, transformer blocks can be chained.

### Residual equations and dimensions

Let $a_s$ be the multi-head attention output for sample $s$. The first residual connection is

$$
z_s=x_s+a_s.
$$

This requires $x_s$ and $a_s$ to have the same dimension. The feed-forward output is

$$
r_s=\theta^\downarrow[\theta^\uparrow z_s]_+.
$$

The second residual connection is

$$
y_s=z_s+r_s.
$$

This requires $z_s$ and $r_s$ to have the same dimension. In the lecture's stackable case, $J=J'=J''$.

### Biases

Every linear map can include a bias by augmenting its input:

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

Using the augmented form,

$$
\begin{bmatrix}5&2&1\end{bmatrix}
\begin{bmatrix}1\\4\\2\end{bmatrix}
=5+8+2=15.
$$

This applies to query, key, value, output-projection, and feed-forward matrices.

## 4. Vision Transformers

An image of size $H\times W\times C$ is split into patches of size $n\times n\times C$. With $n$ dividing $H$ and $W$:

$$
k=\frac{HW}{n^2}
$$

patches are produced. Each patch becomes one sample.

For patch $p_s$ at position $s$, use a one-hot positional encoding $e_s$. The sample is

$$
x_s=(p_s,e_s).
$$

The embedding is a sum of a patch embedding and a positional embedding:

$$
\begin{bmatrix}\theta^{\mathrm{em}}&\theta^{\mathrm{pos}}\end{bmatrix}
\begin{bmatrix}p_s\\e_s\end{bmatrix}
=\theta^{\mathrm{em}}p_s+\theta^{\mathrm{pos}}e_s.
$$

This is a concatenated linear map, not a matrix product $\theta^{\mathrm{em}}\theta^{\mathrm{pos}}x$.

The resulting embedding is in $\mathbb R^J$. For all patches together, the embedding matrix has shape

$$
E\in\mathbb R^{k\times J},
$$

where $k$ is the number of patches and $J$ is the embedding dimension.

## 5. Language transformers and causal masking

For previous token positions

$$
P=\{-1,-2,\ldots,-n\},
$$

the model predicts the token at position $0$. Each token sample contains a token one-hot encoding and a positional one-hot encoding. After embedding and transformer processing, a projection produces logits over the vocabulary.

During next-token prediction, a position $p$ may only attend to itself and earlier positions:

$$
p'\leq p.
$$

This **causal mask** prevents a token from using future tokens.

## 6. Vision versus language transformers

| Aspect | Vision Transformer | Language Transformer |
| --- | --- | --- |
| Sample/token | Image patch | Word or token |
| Positional information | Patch position | Token position |
| Input embedding | Patch plus position | Token plus position |
| Transformer processing | Attention and feed-forward blocks | Attention and feed-forward blocks |
| Causal mask | Not part of this ViT construction | Required for next-token prediction |
| Output | Depends on the vision task | Logits for the next token |

## 7. Key takeaways

1. Attention relates every sample to all available samples and aggregates values by learned weights.
2. Multi-head attention combines several independently parameterized heads.
3. A transformer combines multi-head attention, feed-forward layers, and residual connections.
4. Vision Transformers apply this architecture to image patches; language transformers apply it to tokens and use causal masking.


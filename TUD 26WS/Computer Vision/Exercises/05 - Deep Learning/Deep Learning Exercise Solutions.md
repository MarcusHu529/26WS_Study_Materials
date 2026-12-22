## 1. Manual Forward Pass

### Setup

The compute graph has three layers:

- **Input layer:** $V = \{v_0^0, v_1^0, v_2^0, v_3^0, v_4^0\}$
- **Hidden layer:** $V_h = \{v_0^1, v_1^1, v_2^1\}$
- **Output layer:** $V_o = \{v_0^2\}$

The activation $\alpha_{v\theta}(x)$ of each node $v$ is computed recursively from left to right:

$$
\alpha_{v\theta}(x) =
\begin{cases}
x_v & \text{if } v \in V, \\
g_{v\theta}\big(\alpha_{P_v\theta}(x)\big) & \text{otherwise},
\end{cases}
$$

where $P_v$ is the set of parents of $v$. Both layers act as 1D convolutions with kernel size 3:

- Hidden layer ($j \in \{0, 1, 2\}$, shared weights $\theta_0, \theta_1, \theta_2$):

$$
g_{v_j^1\theta}\big(\alpha_{P_{v_j^1}\theta}(x)\big) = \theta_0 \alpha_{v_j^0\theta}(x) + \theta_1 \alpha_{v_{j+1}^0\theta}(x) + \theta_2 \alpha_{v_{j+2}^0\theta}(x)
$$

- Output layer ($j = 0$, weights $\theta_3, \theta_4, \theta_5$):

$$
g_{v_0^2\theta}\big(\alpha_{P_{v_0^2}\theta}(x)\big) = \theta_3 \alpha_{v_0^1\theta}(x) + \theta_4 \alpha_{v_1^1\theta}(x) + \theta_5 \alpha_{v_2^1\theta}(x)
$$

##### For $x$

For $x = (1, 3, 2, 3, 1)$ and $\theta = (1, 2, 1, -1, 0, 1)$:

- Input activations: $\alpha_{v_k^0\theta}(x) = x_{v_k^0}$ for $k \in \{0, 1, 2, 3, 4\}$.
- Hidden-layer activations:

$$
\begin{aligned}
\alpha_{v_0^1\theta}(x) &= \theta_0 x_{v_0^0} + \theta_1 x_{v_1^0} + \theta_2 x_{v_2^0} = 1(1) + 2(3) + 1(2) = 9, \\
\alpha_{v_1^1\theta}(x) &= \theta_0 x_{v_1^0} + \theta_1 x_{v_2^0} + \theta_2 x_{v_3^0} = 1(3) + 2(2) + 1(3) = 10, \\
\alpha_{v_2^1\theta}(x) &= \theta_0 x_{v_2^0} + \theta_1 x_{v_3^0} + \theta_2 x_{v_4^0} = 1(2) + 2(3) + 1(1) = 9.
\end{aligned}
$$

- Network output:

$$
f_\theta(x) = \alpha_{v_0^2\theta}(x) = \theta_3 \alpha_{v_0^1\theta}(x) + \theta_4 \alpha_{v_1^1\theta}(x) + \theta_5 \alpha_{v_2^1\theta}(x) = (-1)(9) + 0(10) + 1(9) = 0.
$$

##### For $x'$

For $x' = (1, 3, 1, 6, 7)$ and $\theta = (1, 2, 1, -1, 0, 1)$:

- Input activations: $\alpha_{v_k^0\theta}(x') = x'_{v_k^0}$ for $k \in \{0, 1, 2, 3, 4\}$.
- Hidden-layer activations:

$$
\begin{aligned}
\alpha_{v_0^1\theta}(x') &= \theta_0 x'_{v_0^0} + \theta_1 x'_{v_1^0} + \theta_2 x'_{v_2^0} = 1(1) + 2(3) + 1(1) = 8, \\
\alpha_{v_1^1\theta}(x') &= \theta_0 x'_{v_1^0} + \theta_1 x'_{v_2^0} + \theta_2 x'_{v_3^0} = 1(3) + 2(1) + 1(6) = 11, \\
\alpha_{v_2^1\theta}(x') &= \theta_0 x'_{v_2^0} + \theta_1 x'_{v_3^0} + \theta_2 x'_{v_4^0} = 1(1) + 2(6) + 1(7) = 20.
\end{aligned}
$$

- Network output:

$$
f_\theta(x') = \alpha_{v_0^2\theta}(x') = \theta_3 \alpha_{v_0^1\theta}(x') + \theta_4 \alpha_{v_1^1\theta}(x') + \theta_5 \alpha_{v_2^1\theta}(x') = (-1)(8) + 0(11) + 1(20) = 12.
$$

### Interpretation

The first layer $(1, 2, 1)$ applies a 1D binomial smoothing filter (a discrete approximation to a Gaussian filter, up to scaling), and the second layer $(-1, 0, 1)$ applies a central-difference derivative operator. Together, the two-layer network computes a **smoothed 1D derivative (edge detector)**, analogous to a 1D Sobel / Derivative-of-Gaussian filter. Consequently, the symmetric input $x$ produces $0$ (no net edge), while the rising input $x'$ produces $+12$ (a strong positive edge).

_Watch out:_ Use 0-based node indices ($v_0^1, v_1^1, v_2^1$) to match the lecture and exercise sheet. Also keep **filtering** (transformations defined by layer weights) distinct from **regularization** (a penalty term added to the training objective to constrain parameter magnitudes).

---

## 2. Backward Propagation

### Goal & Lecture Formulas

We want the symbolic partial derivative $\frac{\partial f_\theta}{\partial \theta_3}$ for the output node $w = v_0^2$, where $f_\theta(x) = \alpha_{v_0^2\theta}(x)$.

From the lecture (Slides 10–12), for any parameter $\theta_j$:

$$
\frac{\partial \alpha_{w\theta}}{\partial \theta_j} = \sum_{u \in (A_w \cup \{w\}) \setminus V} \frac{\partial g_{u\theta}}{\partial \theta_j} \, \Delta_{uw},
$$

where $(A_{v_0^2} \cup \{v_0^2\}) \setminus V = \{v_0^2, v_0^1, v_1^1, v_2^1\}$ is the set of non-input nodes that can reach $w$. The quantity $\Delta_{uw}$ measures how strongly a small change in node $u$'s activation affects node $w$'s activation.

The backward propagation algorithm computes $\Delta_{uw}$ for every node $u$ in a reverse topological order $<_C$ (children before parents, i.e., $v <_C u$ whenever $v \in C_u$):

$$
\Delta_{uw} =
\begin{cases}
1 & \text{if } u = w, \\
0 & \text{if } \mathcal{P}(u, w) = \emptyset, \\
\displaystyle\sum_{v \in C_u} \frac{\partial g_{v\theta}}{\partial \alpha_{u\theta}} \, \Delta_{vw} & \text{otherwise.}
\end{cases}
$$

### Step 1 — Compute $\Delta_{u, v_0^2}$

Since $C_{v_j^1} = \{v_0^2\}$ for all $j \in \{0, 1, 2\}$, a valid reverse topological order is:

$$
v_0^2 <_C v_0^1 <_C v_1^1 <_C v_2^1.
$$

Applying the recursion to each node in this order using $g_{v_0^2\theta} = \theta_3 \alpha_{v_0^1\theta} + \theta_4 \alpha_{v_1^1\theta} + \theta_5 \alpha_{v_2^1\theta}$:

$$
\begin{aligned}
\Delta_{v_0^2, v_0^2} &= 1, \\
\Delta_{v_0^1, v_0^2} &= \frac{\partial g_{v_0^2\theta}}{\partial \alpha_{v_0^1\theta}} \, \Delta_{v_0^2, v_0^2} = \theta_3 \cdot 1 = \theta_3, \\
\Delta_{v_1^1, v_0^2} &= \frac{\partial g_{v_0^2\theta}}{\partial \alpha_{v_1^1\theta}} \, \Delta_{v_0^2, v_0^2} = \theta_4 \cdot 1 = \theta_4, \\
\Delta_{v_2^1, v_0^2} &= \frac{\partial g_{v_0^2\theta}}{\partial \alpha_{v_2^1\theta}} \, \Delta_{v_0^2, v_0^2} = \theta_5 \cdot 1 = \theta_5.
\end{aligned}
$$

### Step 2 — Local Partial Derivatives with Respect to $\theta_3$

Only the output node function $g_{v_0^2\theta}$ depends on $\theta_3$:

$$
\frac{\partial g_{v_0^2\theta}}{\partial \theta_3} = \alpha_{v_0^1\theta}(x), \qquad \frac{\partial g_{v_j^1\theta}}{\partial \theta_3} = 0 \quad (j \in \{0, 1, 2\}).
$$

### Step 3 — Assemble $\frac{\partial f_\theta}{\partial \theta_3}$

Substituting Steps 1 and 2 into Eq. (14):

$$
\begin{aligned}
\frac{\partial f_\theta}{\partial \theta_3}(x)
&= \underbrace{\frac{\partial g_{v_0^2\theta}}{\partial \theta_3}}_{\alpha_{v_0^1\theta}(x)} \cdot \underbrace{\Delta_{v_0^2, v_0^2}}_{1}
 + \underbrace{\frac{\partial g_{v_0^1\theta}}{\partial \theta_3}}_{0} \cdot \underbrace{\Delta_{v_0^1, v_0^2}}_{\theta_3}
 + \underbrace{\frac{\partial g_{v_1^1\theta}}{\partial \theta_3}}_{0} \cdot \underbrace{\Delta_{v_1^1, v_0^2}}_{\theta_4}
 + \underbrace{\frac{\partial g_{v_2^1\theta}}{\partial \theta_3}}_{0} \cdot \underbrace{\Delta_{v_2^1, v_0^2}}_{\theta_5} \\
&= \alpha_{v_0^1\theta}(x) \\
&= \theta_0 x_{v_0^0} + \theta_1 x_{v_1^0} + \theta_2 x_{v_2^0}.
\end{aligned}
$$

*(Sanity check: evaluating this expression with Task 1's parameters gives $9$ for $x$ and $8$ for $x'$.)*

##### Bonus / Transfer: Shared Hidden-Layer Weight $\frac{\partial f_\theta}{\partial \theta_0}$

Once $\Delta_{u, v_0^2}$ has been computed in a single backward pass, it can be reused for any other parameter. Because the convolutional weight $\theta_0$ is shared across all three hidden nodes ($v_0^1, v_1^1, v_2^1$), its partial derivative sums over all three nodes:

$$
\begin{aligned}
\frac{\partial f_\theta}{\partial \theta_0}(x)
&= \underbrace{\frac{\partial g_{v_0^2\theta}}{\partial \theta_0}}_{0} \cdot \underbrace{\Delta_{v_0^2, v_0^2}}_{1}
 + \underbrace{\frac{\partial g_{v_0^1\theta}}{\partial \theta_0}}_{x_{v_0^0}} \cdot \underbrace{\Delta_{v_0^1, v_0^2}}_{\theta_3}
 + \underbrace{\frac{\partial g_{v_1^1\theta}}{\partial \theta_0}}_{x_{v_1^0}} \cdot \underbrace{\Delta_{v_1^1, v_0^2}}_{\theta_4}
 + \underbrace{\frac{\partial g_{v_2^1\theta}}{\partial \theta_0}}_{x_{v_2^0}} \cdot \underbrace{\Delta_{v_2^1, v_0^2}}_{\theta_5} \\
&= \theta_3 x_{v_0^0} + \theta_4 x_{v_1^0} + \theta_5 x_{v_2^0}.
\end{aligned}
$$

_Watch out:_
- $\Delta_{u, w}$ is **one value per node $u$** (measuring how sensitive $w$ is to node $u$), not a single scalar and not the forward output $f_\theta(x')$.
- Check **which node's function $g_{u\theta}$** contains $\theta_j$: $\theta_3$ belongs to $g_{v_0^2\theta}$, even though it multiplies $\alpha_{v_0^1\theta}$.
- Keep the final derivative **symbolic** (in terms of $x$ and $\theta$) unless specific numerical values are asked for.

---

## 4. Equivalence of Binary Cross Entropy Loss and Logistic Loss

### Goal

Show that the binary cross entropy loss $L_{BCE}(x_s, y_s)$ with predicted probability $p_{Y_s|X_s,\Theta}(1, x_s, \theta) = \frac{1}{1 + e^{-\langle \theta, x_s \rangle}}$ is equivalent to the logistic loss from the lecture:

$$
L(\langle \theta, x_s \rangle, y_s) = -y_s \langle \theta, x_s \rangle + \ln\!\left(1 + e^{\langle \theta, x_s \rangle}\right).
$$

This establishes that training with PyTorch's `torch::binary_cross_entropy` minimizes the exact same sample loss implemented manually in Exercise 4.

### Proof

Let $r := \langle \theta, x_s \rangle$ and $p_1 := p_{Y_s|X_s,\Theta}(1, x_s, \theta) = \frac{1}{1 + e^{-r}}$.

1. **Rewrite $p_1$ and $1 - p_1$ in terms of $e^r$:** multiply numerator and denominator of $p_1$ by $e^r$:

$$
p_1 = \frac{e^r}{e^r(1 + e^{-r})} = \frac{e^r}{1 + e^r}, \qquad 1 - p_1 = 1 - \frac{e^r}{1 + e^r} = \frac{1}{1 + e^r}.
$$

2. **Take natural logarithms:**

$$
\ln(p_1) = \ln(e^r) - \ln(1 + e^r) = r - \ln(1 + e^r), \qquad \ln(1 - p_1) = -\ln(1 + e^r).
$$

3. **Substitute into $L_{BCE}(x_s, y_s)$ and simplify:**

$$
\begin{aligned}
L_{BCE}(x_s, y_s)
&= -\Big( y_s \ln(p_1) + (1 - y_s)\ln(1 - p_1) \Big) \\
&= -\Big( y_s \big(r - \ln(1 + e^r)\big) - (1 - y_s)\ln(1 + e^r) \Big) \\
&= -\Big( y_s r - y_s\ln(1 + e^r) - \ln(1 + e^r) + y_s\ln(1 + e^r) \Big) \\
&= -y_s r + \ln(1 + e^r) \\
&= -y_s \langle \theta, x_s \rangle + \ln\!\left(1 + e^{\langle \theta, x_s \rangle}\right) \\
&= L(\langle \theta, x_s \rangle, y_s). \quad \square
\end{aligned}
$$

*(This algebraic identity holds for all $y_s \in \mathbb{R}$, and in particular for binary labels $y_s \in \{0, 1\}$.)*

_Watch out:_ In exam proofs, explicitly write out the substitution line where $-y_s\ln(1 + e^r)$ and $+y_s\ln(1 + e^r)$ cancel, and always substitute the shorthand $r$ back to $\langle \theta, x_s \rangle$ in the final conclusion.


---

## 3 & 5–9. Logistic Regression in LibTorch

### Components & Math-to-Code Mapping

The PyTorch (LibTorch) training pipeline mirrors the manual Exercise 4 implementation with five standard components:

1. **Model — Task 3 (`LinearModuleImpl::forward`):** computes $p_{Y_s|X_s,\Theta}(1, x_s, \theta) = \sigma(\langle \theta, x_s \rangle)$.
   - Input `X` has shape `[N, D]` with a trailing constant `1` column to absorb the bias, so `linear` uses `.bias(false)`.
   - Shape flow: `[N, D]` $\xrightarrow{\text{linear}}$ `[N, 1]` $\xrightarrow{\text{sigmoid}}$ `[N, 1]` $\xrightarrow{\text{.squeeze(1)}}$ `[N]` (matching `Y_torch`).
2. **Loss — Task 5 (`torch::binary_cross_entropy`):** `torch::binary_cross_entropy(Y_pred_torch, Y_torch)` computes the mean binary cross entropy loss across all $N$ pixels (without L2 regularization, matching the modified Exercise 4 baseline).
3. **Gradients — Task 6 (`loss.backward()`):** runs automatic backward propagation over the dynamic compute graph and writes $\nabla_\theta L$ into each parameter tensor's `.grad()` field (returns `void`).
4. **Optimizer — Tasks 7–8 (`torch::optim::SGD`):** construct `optimizer` once **before** the epoch loop using `model->parameters()` and `torch::optim::SGDOptions(learning_rate)`. Each iteration runs `optimizer.step()` ($\theta \leftarrow \theta - \eta \nabla_\theta L$) and `optimizer.zero_grad()` (clears accumulated gradients).
5. **Verification — Task 9:** starting from synchronized initial weights with `lr = 0.1` over 500 epochs, the manual Exercise 4 code and LibTorch agree to 5–6 significant digits (e.g., Epoch 0 loss `0.760889` vs. `0.760889`; Epoch 400 loss `0.245202` vs. `0.245203`), empirically confirming Task 4.

### Reference Implementation

```cpp
// Inside LinearModuleImpl (Task 3)
torch::Tensor forward(const torch::Tensor& X) {
    torch::Tensor scores = linear->forward(X);
    torch::Tensor probabilities = sigmoid->forward(scores);
    return probabilities.squeeze(1);
}

// Before the epoch loop (Task 7)
torch::optim::SGD optimizer(model->parameters(), torch::optim::SGDOptions(learning_rate));

// Inside the epoch loop (Tasks 3, 5, 6, 8, 9)
torch::Tensor Y_pred_torch = model->forward(X_torch);
torch::Tensor loss = torch::binary_cross_entropy(Y_pred_torch, Y_torch);
loss.backward();
optimizer.step();

if ((i % 100) == 0) {
    std::cout << "Torch loss: " << loss.item<float>() << std::endl;
    if (NEIGHBORHOOD_RADIUS == 0) {
        std::cout << "Torch gradient: " << model->parameters()[0].grad() << std::endl;
        std::cout << "Torch weights: " << model->parameters()[0] << std::endl;
    }
}

optimizer.zero_grad();
```

_Watch out:_
- Always pass **`(prediction, target)`** to `torch::binary_cross_entropy` (`Y_pred_torch` first, `Y_torch` second). Swapping them evaluates $\ln(0)$ on binary labels and breaks gradient computation.
- `loss.backward()`, `optimizer.step()`, and `optimizer.zero_grad()` are **member functions** (called with `.`), and `backward()` returns `void` (gradients live in `.grad()`).
- Construct `optimizer` **once outside** the `for` loop (recreating it every epoch discards internal state for momentum or Adam), and call `zero_grad()` **after** printing `.grad()`.
- Remember `.squeeze(1)` in `forward` so `[N, 1]` aligns with the 1D label tensor `Y_torch` (`[N]`).

---

## 10. Two-Layer Feedforward Neural Network (FNN)

### Architecture & Why Non-Linearity Matters

Replacing `LinearModule` with a two-layer FNN decouples model complexity from the training loop. With hidden width $H$ (e.g., $H = 16$), the shape flow is:

$$
[N, D] \xrightarrow{\text{Linear}(D, H)} [N, H] \xrightarrow{\text{ReLU}} [N, H] \xrightarrow{\text{Linear}(H, 1)} [N, 1] \xrightarrow{\text{Sigmoid}} [N, 1] \xrightarrow{\text{.squeeze(1)}} [N].
$$

A non-linear activation (`ReLU`) between the two linear layers is essential. Without it, stacking two affine layers collapses into a single affine transformation:

$$
W_2(W_1 x + b_1) + b_2 = (W_2 W_1)x + (W_2 b_1 + b_2),
$$

which has no more expressive power than a single-layer linear model. Inserting `ReLU` enables non-linear decision boundaries. On `flower.png`, this lets the model separate both white petals and the yellow center from the green background, cutting Epoch 400 loss from `0.2411` (linear, zero initialization; `0.2452` from random initialization in Task 9) to **`0.0767`**.

### Reference Implementation

```cpp
struct FeedForwardModuleImpl : torch::nn::Module {
    FeedForwardModuleImpl(int feature_vector_size, int hidden_size)
        : linear1(torch::nn::Linear(feature_vector_size, hidden_size)),
          relu(torch::nn::ReLU()),
          linear2(torch::nn::Linear(hidden_size, 1)),
          sigmoid(torch::nn::Sigmoid()) {
        register_module("linear1", linear1);
        register_module("relu", relu);
        register_module("linear2", linear2);
        register_module("sigmoid", sigmoid);
    }

    torch::Tensor forward(const torch::Tensor& X) {
        torch::Tensor hidden = linear1->forward(X);
        hidden = relu->forward(hidden);
        torch::Tensor output = linear2->forward(hidden);
        output = sigmoid->forward(output);
        return output.squeeze(1);
    }

    torch::nn::Linear linear1;
    torch::nn::ReLU relu;
    torch::nn::Linear linear2;
    torch::nn::Sigmoid sigmoid;
};
TORCH_MODULE(FeedForwardModule);
```

*(Here `torch::nn::Linear(in, out)` keeps the default `bias = true`.)*

_Watch out:_
- Define multi-layer networks inside a **new `torch::nn::Module` struct** with distinct registered layers — never call the single-layer `model->forward` twice inside `main()`'s loop.
- Never call `.backward()` or `.item<float>()` on a vector of predictions (`sigmoid`); always compute a scalar `loss` via `torch::binary_cross_entropy` first.
- Disable the Exercise 4 weight-copy loop (`params[0][i]`) when switching to multi-layer models, because 1D bias tensors crash double indexing.

---

## 11. Convolutional Neural Network (Ciresan et al.)

### Core Idea & Spatial Dimension Formula

Instead of classifying each pixel from its isolated RGB color, a Ciresan-style CNN extracts a reflection-padded $W \times W$ color patch centered at each pixel (shape `[B, 3, W, W]`) and predicts the label of the center pixel:

$$
[B, 3, W, W]
\xrightarrow{\text{Conv+tanh+Pool }(3\to 32)} [B, 32, W_1, W_1]
\xrightarrow{\text{Conv+tanh+Pool }(32\to 64)} [B, 64, W_2, W_2]
\xrightarrow{\text{flatten(1)}} [B, 64 W_2^2]
\xrightarrow{\text{Linear}+\sigma} [B, 1]
\xrightarrow{\text{.squeeze(1)}} [B].
$$

For both `Conv2d` and `MaxPool2d`, the output spatial size obeys:

$$
H_{\text{out}} = \left\lfloor \frac{H_{\text{in}} + 2p - k}{s} \right\rfloor + 1.
$$

- `Conv2d` with odd kernel $k$, stride $s = 1$, and `padding = k / 2` preserves the spatial size ($H_{\text{out}} = H_{\text{in}}$).
- `MaxPool2d` with $k = 2$, $s = 2$, and `padding = 1` maps each side length $s \mapsto \lfloor s/2 \rfloor + 1$.
- For input patches of size $W = 11$: $11 \xrightarrow{\text{Block 1}} W_1 = 6 \xrightarrow{\text{Block 2}} W_2 = 4$, so `flatten(1)` produces `in_features` $= 64 \times 4 \times 4 = 1024$ for the final `Linear` layer.

### Reference Implementation

```cpp
struct Conv2DMaxPoolModuleImpl : torch::nn::Module {
    Conv2DMaxPoolModuleImpl(int num_input_channels, int num_output_channels, int kernel_size)
        : conv_layer(torch::nn::Conv2d(
              torch::nn::Conv2dOptions(num_input_channels, num_output_channels, kernel_size)
                  .padding(kernel_size / 2))),
          max_pool(torch::nn::MaxPool2d(torch::nn::MaxPool2dOptions(2).padding(1))) {
        register_module("conv_layer", conv_layer);
        register_module("max_pool", max_pool);
    }

    torch::Tensor forward(const torch::Tensor& X) {
        torch::Tensor conv_output = conv_layer->forward(X);
        torch::Tensor activated_output = torch::tanh(conv_output);
        return max_pool->forward(activated_output);
    }

    torch::nn::Conv2d conv_layer;
    torch::nn::MaxPool2d max_pool;
};
TORCH_MODULE(Conv2DMaxPoolModule);

struct CNNSegModuleImpl : torch::nn::Module {
    CNNSegModuleImpl(int window_size, int kernel_size)
        : conv_2d_layer_1(Conv2DMaxPoolModule(3, 32, kernel_size)),
          conv_2d_layer_2(Conv2DMaxPoolModule(32, 64, kernel_size)),
          fully_connected_1(torch::nn::Linear(
              64 * size_after_pooling(window_size) * size_after_pooling(window_size), 1)) {
        register_module("conv_2d_layer_1", conv_2d_layer_1);
        register_module("conv_2d_layer_2", conv_2d_layer_2);
        register_module("fully_connected_1", fully_connected_1);
    }

    static int size_after_pooling(int window_size) {
        int size = window_size;
        for (int layer = 0; layer < 2; layer++) {
            size = size / 2 + 1;
        }
        return size;
    }

    torch::Tensor forward(const torch::Tensor& X) {
        torch::Tensor output = conv_2d_layer_1->forward(X);
        output = conv_2d_layer_2->forward(output);
        output = output.flatten(1);
        output = fully_connected_1->forward(output);
        output = torch::sigmoid(output);
        return output.squeeze(1);
    }

    Conv2DMaxPoolModule conv_2d_layer_1;
    Conv2DMaxPoolModule conv_2d_layer_2;
    torch::nn::Linear fully_connected_1;
};
TORCH_MODULE(CNNSegModule);
```

To build the patch tensor from OpenCV `[H, W, C]` data for PyTorch `[C, H, W]` convolutions:

```cpp
torch::Tensor create_patch_tensors(const cv::Mat& input_image, int window_size) {
    int r = window_size / 2;
    cv::Mat padded;
    cv::copyMakeBorder(input_image, padded, r, r, r, r, cv::BORDER_REFLECT);

    torch::Tensor img_t = torch::from_blob(
        padded.data, {padded.rows, padded.cols, 3}, torch::kF32
    ).permute({2, 0, 1}).clone();

    return img_t.unfold(1, window_size, 1)
                .unfold(2, window_size, 1)
                .permute({1, 2, 0, 3, 4})
                .reshape({input_image.rows * input_image.cols, 3, window_size, window_size})
                .contiguous();
}
```

### Mini-Batch SGD & Result

Feeding all $13{,}688$ patches (`118 x 116`) at once would allocate large 4D intermediate feature maps and perform only 1 parameter update per epoch. Using **mini-batch SGD** (`batch_size = 128`, `lr = 0.1`) slashes memory usage and runs $\lceil 13688 / 128 \rceil = 107$ updates per epoch. After just 5 epochs, average loss drops from `0.1627` (Epoch 0) to **`0.0649`** (Epoch 4).

_Watch out:_
- Configure LibTorch layers using **chained `Options` structs** (`Conv2dOptions(in, out, k).padding(k / 2)`, `MaxPool2dOptions(2).padding(1)`), not loose integer arguments.
- Apply the pooling formula for **every** pooling block ($11 \to 6 \to 4$), and pass $C_{\text{out}} \times W_2 \times W_2$ (not `[B, 1]`) as `in_features` to the final `Linear` layer.
- Convert OpenCV `[H, W, C]` to PyTorch `[C, H, W]` with **`.permute({2, 0, 1})`**, not `{2, 1, 0}` (which transposes height and width).

---

## Model Comparison Summary

| Model | Input Representation | Training Schedule | Final Loss |
| --- | --- | --- | --- |
| **Linear Logistic Regression** (`LinearModule`) | Single pixel (`[N, 4]`) | 400 full-batch epochs (`lr = 0.1`) | `0.2411` *(zero init; `0.2452` random init in Task 9)* |
| **2-Layer FNN** (`FeedForwardModule`, `H = 16`, `ReLU`) | Single pixel (`[N, 4]`) | 400 full-batch epochs (`lr = 0.1`) | `0.0767` |
| **Ciresan-style CNN** (`CNNSegModule`, 2 Conv+Pool blocks) | $11 \times 11$ 2D patch (`[B, 3, 11, 11]`) | 5 mini-batch epochs (`B = 128`, `lr = 0.1`) | **`0.0649`** |

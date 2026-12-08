## a) Computation
### 1. Understanding the compute graph
- Input nodes: $V=\{v_1,v_2,v_3\}$
- Hidden nodes: $D=\{v_4,v_5\}$
- Output node: $D'=\{v_6\}$
- Three parameters: $\theta=(\theta_1,\theta_2,\theta_3)$
The graph defines the following functions
*Node $v_4$:*$$g_{v_4}^{\theta}(z) =\theta_1z_{v_1}+\theta_2z_{v_2}$$*Node $v_5$:*$$g_{v_5}^{\theta}(z) =\theta_3z_{v_2}z_{v_3}$$*Node $v_6$:*$$g_{v_6}^{\theta}(z) =z_{v_3}+z_{v_4}z_{v_5}$$
Notice that each node uses the activations of its predecessor nodes.
##### 1. What is an activation?
The activation of a node $v$, written as: $$\alpha_v^\theta(x)$$
is the value calculated at that node when the network receives input $x$ and parameters $\theta$.
For input nodes, the activations are simply the input values:$$\alpha_{v_1}=x_{v_1},\quad \alpha_{v_2}=x_{v_2},\quad \alpha_{v_3}=x_{v_3}$$
For hidden and output nodes, we apply their respective functions.
This is the *forward pass*: calculate values from input nodes toward the output node.
##### 2. Given values
The exercise provides: $$x=(1,2,-1)$$
$$x_{v_1}=1,\quad x_{v_2}=2,\quad x_{v_3}=-1$$
Therefore:$$x_{v_1}=1,\quad x_{v_2}=2,\quad x_{v_3}=-1$$
And the parameters are:$$\theta_1=3,\quad\theta_2=1,\quad\theta_3=2$$
Calculate the activations of the three remaining nodes.
$$\alpha_{v_4}^\theta(x) = \theta_1x_{v_1}+\theta_2x_{v_2}\\=3\times 1+1\times 2\\=5$$

$$\alpha_{v_5}^\theta(x) = \theta_3x_{v_2}x_{v_3}\\=2\times 2\times-1\\=-4$$

$$\alpha_{v_6}^\theta(x) = x_{v_3}+\alpha_{v_4}^\theta(x)\alpha_{v_5}^\theta(x)\\=-1+5\times-4\\=-21$$
### 2. Backpropagation
In backpropagation, we want to understand:
*How much does the final output change when we change the activation of an earlier node?*
This is a derivative:$$\boxed{ \Delta_{uv_6}(x,\theta) = \frac{\partial \alpha_{v_6}^{\theta}(x)} {\partial \alpha_u^{\theta}(x)} }$$
Read as "The sensitivity of the output activation at $v_6$ with respect to the activation at node $u$."
##### 1. Backward propagration form $v_6$
$$\alpha_{v_6}=x_{v_3}+\alpha_{v_4}\alpha_{v_5}$$
The local derivatives are:$$\Delta_{v_4v_6} =\frac{\partial\alpha_{v_6}}{\partial\alpha_{v_4}} =\alpha_{v_5}=-4$$
$$\Delta_{v_5v_6} =\frac{\partial\alpha_{v_6}}{\partial\alpha_{v_5}} =\alpha_{v_4}=5$$
And the direct connection:$$\Delta_{v_3v_6} =\frac{\partial\alpha_{v_6}}{\partial x_{v_3}} =1$$
##### 2. Propagate further backwards
Now we apply the chain rule.
###### For $v_1$:
There is only one path to the output, through $v_4$.$$\Delta_{v_1v_6} = \frac{\partial\alpha_{v_4}}{\partial x_{v_1}} \cdot \Delta_{v_4v_6}$$$$=\theta_1(-4)=3(-4)=\boxed{-12}$$
###### For $v_2$:
There are two paths: through $v_4$ and through $v_5$.
$$\begin{aligned} \Delta_{v_2v_6} &= \frac{\partial\alpha_{v_4}}{\partial x_{v_2}} \Delta_{v_4v_6} + \frac{\partial\alpha_{v_5}}{\partial x_{v_2}} \Delta_{v_5v_6}\\ &=\theta_2(-4)+(\theta_3x_{v_3})(5)\\ &=1(-4)+(2\cdot-1)(5)\\ &=\boxed{-14} \end{aligned}$$
###### For $v_3$:
There are also two paths:
- Directly to $v_6$.
- Through $v_5$ to $v_6$.
$$\begin{aligned} \Delta_{v_3v_6} &=1+ \frac{\partial\alpha_{v_5}}{\partial x_{v_3}} \Delta_{v_5v_6}\\ &=1+(\theta_3x_{v_2})(5)\\ &=1+(2\cdot2)(5)\\ &=\boxed{21} \end{aligned}$$
Notice the important principle:
*When multiple paths lead to the same output, add the contributions from all paths.*

###### 3. Difference between backpropagation and parameter gradients.
what is the difference between calculating the derivative with respect to an input $x$ and calculating the derivative with respect to a parameter $\theta$?
- *Derivative with respect to a parameter $\theta_j$:* measures how changing the parameter affects the final output. These parameter gradients are used to update the model parameters during training, typically with gradient descent.
- *Derivative with respect to an input or intermediate activation:* measures how a change at that node affects the output. These derivatives are used by backpropagation to propagate gradient information backward through the compute graph, allowing us to eventually calculate the derivatives with respect to the parameters.
### 3. Calculate parameter gradients
##### 1. Connect this to backpropagation
Previously, we calculated derivatives with respect to node activations:$$\Delta_{uv_6} = \frac{\partial f_\theta(x)}{\partial\alpha_u}$$Now we want *derivatives with respect to parameters*.
The key connection is the *chain rule*:$$\boxed{ \frac{\partial f_\theta(x)}{\partial\theta_j} = \frac{\partial f_\theta(x)}{\partial\alpha_u} \cdot \frac{\partial\alpha_u}{\partial\theta_j} }$$In words:
1. How much does changing the node activation affect the final output?
2. How much does changing the parameter affect that node activation?
3. Multiply the two effects.
This is how backpropagation connects parameter gradients to the derivatives we already calculated.
##### 2. Identify which nodes depend on each parameter
Recall the functions:$$\alpha_{v_4}=\theta_1x_{v_1}+\theta_2x_{v_2}$$$$\alpha_{v_5}=\theta_3x_{v_2}x_{v_3}$$
And our backward-pass results:

|Derivative|Value|
|---|---|
|$\Delta_{v_4v_6}$|-4|
|$\Delta_{v_5v_6}$|5|
Notice:
- $\theta_1$ affects $v_4$.
- $\theta_2$ affects $v_4$.
- $\theta_3$ affects $v_5$.
Therefore, we can calculate each parameter gradient separately.
##### 3. 
Start with $\theta_1$.
We know:$$\frac{\partial f_\theta(x)}{\partial\theta_1} = \Delta_{v_4v_6} \cdot \frac{\partial\alpha_{v_4}}{\partial\theta_1}$$
And:$$\alpha_{v_4}=\theta_1x_{v_1}+\theta_2x_{v_2}$$
$$\frac{\partial \alpha_{v_4}}{\partial \theta_1} = x_{v_1}$$
$$\frac{\partial f_\theta(x)}{\partial\theta_1} = \Delta_{v_4v_6} \cdot \frac{\partial\alpha_{v_4}}{\partial\theta_1}\\= \Delta_{v_4v_6} \cdot x_{v_{1}} \\=(-4) \cdot 1 = -4$$
Then $\theta_2$:$$\frac{\partial \alpha_{v_4}}{\partial \theta_2} = x_{v_2}$$
$$\frac{\partial f_\theta(x)}{\partial\theta_2} = \Delta_{v_4v_6} \cdot \frac{\partial\alpha_{v_4}}{\partial\theta_2}\\= \Delta_{v_4v_6} \cdot x_{v_{2}} \\=(-4) \cdot 2 = -8$$
$\theta_3$:$$\frac{\partial \alpha_{v_5}}{\partial \theta_3} = x_{v_2}x_{v_{3}}$$
$$\frac{\partial f_\theta(x)}{\partial\theta_3} = \Delta_{v_5v_6} \cdot \frac{\partial\alpha_{v_5}}{\partial\theta_3}\\= \Delta_{v_5v_6} \cdot x_{v_{2}}x_{v_{3}} \\=5 \cdot 2\cdot (-1) = -10$$
**Important observation:** All three gradients are negative. Increasing any of these parameters slightly would decrease the output locally, with the other parameters fixed.

## b) Complexity
### 1. Understand the compute graph structure
The exercise introduces three groups of nodes:
- $V$: Input nodes
- $V^{(1)}$: First hidden layer
- $V^{(2)}$: Second hidden layer
- One output node
$$V \xrightarrow{\text{Fully connected}} V^{(1)} \xrightarrow{\text{Fully connected}} V^{(2)} \xrightarrow{\text{Fully connected}} D' \text{ (1 Node)}$$
The exercise assumes that all local derivatives are already given. We only count the multiplications needed to combine derivatives through the chain rule.
### 2. Forward recursion vs. backward recursion
- **Forward recursion:** Start from each input node and propagate its derivative toward the output.
- **Backward recursion:** Start from the output and propagate derivatives toward all input nodes.
	- It can reuse intermediate calculations rather than repeating them for every input.
##### 1. Backward recursion
| Stage                 | Multiplications | Reason                          |
| --------------------- | --------------- | ------------------------------- |
| Output → $V^{(2)}$    | $n_2$           | One per second-layer node       |
| $V^{(2)}$ → $V^{(1)}$ | $n_1n_2$        | Every pair of nodes             |
| $V^{(1)}$ → $V$       | $nn_1$          | Every input-to-first-layer pair |
Therefore: $C_{\text{backward}} =n_2+n_1n_2+nn_1$
##### 2. Forward recursion
| Stage                        | Multiplications |
| ---------------------------- | --------------- |
| $V\rightarrow V^{(1)}$       | $n_1$           |
| $V^{(1)}\rightarrow V^{(2)}$ | $n_1n_2$        |
| $V^{(2)}\rightarrow D'$      | $n_2$           |
Since we repeat this for all $n$ input nodes:$$\boxed{ C_{\text{forward}} =n(n_1+n_1n_2+n_2) }$$
###### 3. Compare both methods
We have derived:$$C_{\text{forward}}=n(n_1+n_1n_2+n_2)$$$$C_{\text{backward}}=nn_1+n_1n_2+n_2$$For our example:

|Method|Multiplications|
|---|---|
|Forward recursion|22|
|Backward recursion|14|
Backward recursion requires fewer multiplications because it reuses intermediate derivatives instead of recalculating them separately for every input.
### 3. Speed-up factor
$$S=\frac{C_{\text{forward}}}{C_{\text{backward}}}$$
This means backward recursion requires approximately *1.57 times* fewer computational operations per unit of work, or equivalently, forward recursion requires approximately 1.57 times as many multiplications.
*One distinction*: this is a theoretical speed-up based on multiplication counts, not necessarily the actual runtime speed-up.
###### 1. Forward recursion
We derived:$$C_{\text{forward}}=n(n_1+n_1n_2+n_2)$$Substitute:$$n_1=\frac23n,\qquad n_2=\frac13n$$$$\begin{aligned} C_{\text{forward}} &=n\left(\frac23n+\frac23n\cdot\frac13n+\frac13n\right)\\ &=n\left(n+\frac29n^2\right) \end{aligned}$$Correction: this simplifies to:$$\boxed{C_{\text{forward}}=n^2+\frac29n^3}$$
###### 2. Backward recursion
We derived:$$C_{\text{backward}}=nn_1+n_1n_2+n_2$$Substitute:$$\begin{aligned} C_{\text{backward}} &=\frac23n^2+\frac29n^2+\frac13n\\ &=\boxed{\frac89n^2+\frac13n} \end{aligned}$$
#### Distinction
The forward expression contains a cubic term, while backward recursion contains a quadratic term.
This means that as the network becomes larger, *backward recursion* becomes increasingly computationally efficient relative to forward recursion.
### 4. Interpret the result
$$S=\frac{C_{\text{forward}}}{C_{\text{backward}}}$$
$$S= \frac{n^2+\frac29n^3} {\frac89n^2+\frac13n}$$
$$S=\frac{n(9+2n)}{8n+3}$$
For large $n$, the dominant terms are:$$S\approx\frac{2n^2}{8n}$$Therefore:$$\boxed{S\approx\frac{n}{4}}$$
This tells us that the speed-up grows approximately linearly with the number of input nodes.

**Key conclusion:** Backward recursion becomes increasingly efficient compared with forward recursion as the network size increases.
## c) Implementation
### 1. Understand the classification task
The code uses `target_class = 7`.
This is a *binary classification* problem:
- Label `1`: the image contains digit 7.
- Label `0`: the image contains any other digit.
`BalancedDataset` constructs a training dataset with equal numbers of positive and negative samples. The test dataset, however, contains all 10 MNIST classes.
The model therefore needs to output *one scalar per image*, representing the prediction score for whether the image is a 7.
### 2. Understand the required architecture
| Layer                   | Input shape         | Output shape        |
| ----------------------- | ------------------- | ------------------- |
| Input                   | —                   | $1\times28\times28$ |
| Conv2D + MaxPool + ReLU | $1\times28\times28$ | $8\times14\times14$ |
| Conv2D + MaxPool + ReLU | $8\times14\times14$ | $16\times7\times7$  |
| Flatten                 | $16\times7\times7$  | $784$               |
| Linear                  | $784$               | $1$                 |
The key idea is that convolutional layers extract spatial features, pooling reduces spatial resolution, and the final linear layer maps the extracted features to one prediction score.
##### Knowledge checks
In PyTorch, an image tensor is represented using the order `(C, H, W)`:
- `C`: number of channels.
- `H`: image height.
- `W`: image width.
`(1, 28, 28)` represents a grayscale image with one channel and spatial dimensions of 28 × 28 pixels.
### 3. First convolutional block
The required transformation is:
`1 × 28 × 28 → 8 × 14 × 14`
It consists of three operations:
1. *Conv2D*: Takes one input channel and produces eight feature maps. Each output channel is computed using a learnable convolution kernel.
2. *MaxPool*: Reduces the spatial dimensions from 28 × 28 to 14 × 14, typically using a 2 × 2 pooling window with stride 2.
3. *ReLU*: Applies the element-wise function `max(0, x)`, introducing non-linearity.
###### Understanding the PyTorch layer
The important constructor is:
`Conv2d(in_channels, out_channels, kernel_size, ...)`
For this first layer:
- `in_channels`: 1, because the input is grayscale.
- `out_channels`: 8, because we want eight feature maps.
- `kernel_size`: determines the spatial size of each learnable filter.
Using 8 output channels allows the network to learn *8 distinct filters in parallel*, capturing multiple complementary features simultaneously.
- *Multiple filters:* Each filter learns different patterns, such as horizontal edges, vertical edges, curves, or textures.
- *Multiple feature maps:* Each filter produces its own feature map, preserving information about where its detected patterns occur.
- *Pooling*: Reduces spatial resolution, not the number of feature channels. It trades some spatial detail for computational efficiency.
### 4. Calculate the output dimensions
*Output-size formula*$$H_{\text{out}} = \left\lfloor \frac{H_{\text{in}}+2P-K}{S} \right\rfloor+1$$
Where:
- $H_{\text{in}}$: input height
- $P$: padding
- $K$: kernel size
- $S$: stride
Suppose we use:
- Input height: 28
- Padding: 1
- Kernel size: 3
- Stride: 1
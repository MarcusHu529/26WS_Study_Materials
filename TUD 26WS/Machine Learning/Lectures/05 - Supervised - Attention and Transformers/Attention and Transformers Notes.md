## 1. Attention vs Logitsic Regression
### 1. Logistic Regression
$$f_\theta(x)=\sigma(\theta^T x)$$
- Takes one input sample $x$.
- Uses its features to calculate a prediction.
- The weights $\theta$ determine the importance of individual features.
### 2. Attention
- Takes a query input $x$.
- Compares it with other samples $x_s$.
- Assigns an attention weight $\alpha$ to each sample.
- Combines their information using a weighted sum.
*This is the fundamental difference:*
- Logistic Regression: weighted combination of features within an input.
- Attention: weighted combination of information from different samples.
### 3. Numerical example
Suppose we have three words:
- $x_1$: "The"
- $x_2$: "cat"
- $x_3$: "sleeps"
When processing "sleeps", attention might assign:

|Word|Attention weight|
|---|---|
|The|0.1|
|cat|0.8|
|sleeps|0.1|
|**Total**|**1.0**|
The model gives *more importance* to "cat" when processing "sleeps".
The output is a weighted combination of information from all three words.
Notice that attention does not simply select one word. *It combines information from multiple words*.
### 4. Expression
$$\alpha_{\theta''}(x,x_s) = \frac{e^{\beta_{\theta''}(x,x_s)}} {\sum_{s'\in S}e^{\beta_{\theta''}(x,x_{s'})}}$$
*Why do we use Softmax here instead of simply using the raw similarity scores $\beta$?*
Softmax converts raw scores (logits) into normalized weights that behave like a probability distribution.
There are *three important properties*:
1. Every weight is positive: $\alpha_s > 0$.
2. All weights sum to 1: $\sum_{s\in S}\alpha_s=1$.
3. Larger scores receive larger weights.
**One important distinction**: these are attention weights, which have a probability-like interpretation. They are not necessarily probabilities of mutually exclusive real-world events.
## 2. Understanding Query, Key and Value
| Component | Meaning                                | Function                                |
| --------- | -------------------------------------- | --------------------------------------- |
| Query (Q) | What the current sample is looking for | Represents the information being sought |
| Key (K)   | What each sample offers for matching   | Determines relevance to the Query       |
| Value (V) | The information each sample contains   | Provides information for the output     |
##### 1. How they work together
The process has three steps:
###### Step 1 — Calculate similarity
$$\beta(x,x')=Q(x)^T K(x')$$
A higher similarity score means the sample is more relevant to the Query.
###### Step 2 — Calculate attention weights
$$\alpha(x,x')=\operatorname{Softmax}(\beta(x,x'))$$
Convert similarity scores into normalized attention weights.
###### Step 3 — Aggregate Values
$$h(x)=\sum_{s\in S}\alpha(x,x_s)V(x_s)$$
Combine the Values according to their attention weights.
**Example**
Suppose we have three samples with the following attention weights:$$\alpha=[0.7,0.2,0.1]$$And their Value vectors are:$$V_1=[1,0],\quad V_2=[0,1],\quad V_3=[1,1]$$*Question*: Calculate the final attention output:$$h=0.7V_1+0.2V_2+0.1V_3$$
First dimension:$$0.7(1)+0.2(0)+0.1(1)=0.8$$
Second dimension:$$0.7(0)+0.2(1)+0.1(1)=0.3$$
Therefore: $$\boxed{h=[0.8,0.3]}$$
- The input Values were three separate vectors.
- Attention combined them into one vector.
- The attention weights determined how much each Value contributed.
This is why attention is often described as a *weighted aggregation mechanism.*
## 3. Learnable Transformations
### 1. Why three different matrices?
The three matrices learn different representations of the same input:
$$Q=\theta_q x,\qquad K=\theta_k x,\qquad V=\theta' x$$
These are not arbitrary vectors. They are produced by learnable parameter matrices.
- $\theta_q$: learns how to represent information when searching for relevant samples.
- $\theta_k$: learns how to represent information when being matched against queries.
- $\theta'$: learns what information should be extracted and passed to the output.
If we used the same transformation for all three, we would restrict the model's ability to learn these different roles independently.
- **Query-Key:** Determines how much attention a sample receives.
- **Value:** Determines what information that sample contributes.
### 2. Connection to Logistic Regression
Remember your previous model:$$f_\theta(x)=\sigma(\theta^Tx)$$
You learned that training updates $\theta$ through gradient descent:$$\theta\leftarrow\theta-\eta\nabla_\theta L$$
Attention works with the same fundamental learning principle.
The matrices $\theta_q,\theta_k,\theta'$ are also trainable parameters. During training, gradients from the loss propagate backwards and update them.
*One important correction*: the matrices are not directly updated based on probabilities. They are updated based on the gradients of the loss, which may depend on the attention weights.
## 4. Multi-head Attention
### 1. Concept
***If one attention head learns to capture relationships between words based on grammatical structure, why might we want additional attention heads?***
We use multiple attention heads because different heads can learn *different types of relationships in parallel*. Combining their outputs gives the model a richer representation than relying on a single attention head. *One head may not capture all relevant relationships effectively at the same time.*
###### Importatnt to know:
Two attention heads do not have to learn different relationships. They are independently parameterized, so they may learn:
- Different relationships, providing complementary information.
- Similar relationships, potentially capturing different aspects or patterns of the same relationship.
For example, two heads might both focus on grammatical dependencies but learn different patterns of those dependencies.
### 2. Architecture
**Key operation:** concatenating the outputs of multiple attention heads and applying an output projection.
**Example**
Each head produces a 16-dimensional vector:$$h_1,h_2,h_3,h_4\in\mathbb{R}^{16}$$
Concatenation places all four vectors side by side:$$[h_1;h_2;h_3;h_4]\in\mathbb{R}^{4\times16} =\mathbb{R}^{64}$$
- Number of heads: 4
- Dimension per head: 16
- Concatenated dimension: $4\times16=64$
After concatenating the heads, we multiply the result by a learnable output matrix, denoted by $\theta^{out}$.$$h_{\text{multi}}(x) = \theta^{out} \begin{bmatrix} h_{\theta_1}(x)\\ h_{\theta_2}(x)\\ \vdots\\ h_{\theta_m}(x) \end{bmatrix}$$
Here:
- The concatenated vector contains the outputs of all heads.
- $\theta^{out}$ is a learnable matrix.
- The matrix mixes information from all heads and transforms it into the desired output dimension.
$$h_{\text{multi}}(x) = \sum_{i=1}^{m}\theta_i^{out}h_{\theta_i}(x)$$
In other words, each head's output is transformed separately, and the transformed outputs are summed.
**Example**
Suppose four heads each produce 16 dimensions:$$\underbrace{256}_{4\times16} \xrightarrow{\theta^{out}} \underbrace{64}_{\text{output dimensions}}$$
The output projection reduces the representation from 256 dimensions to 64 dimensions while learning how to combine information from the heads.
**Important distinction:** The output dimension is not necessarily one. It is determined by the shape of $\theta^{out}$.
If the concatenated vector has 256 dimensions and the desired output has 64 dimensions, what is the shape of the output matrix $\theta^{out}$?
The matrix multiplication is:$$\underbrace{\theta^{out}}_{64\times256} \underbrace{h_{\text{concat}}}_{256\times1} = \underbrace{h_{\text{multi}}}_{64\times1}$$
Therefore:$$\boxed{\theta^{out}\in\mathbb{R}^{64\times256}}$$
- Rows = desired output dimension.
- Columns = input dimension.
### 3. Parameter counting
For $m$ attention heads, each head has its own Query, Key, and Value transformations. All heads share the output projection matrix.$$\text{Number of parameters}=\text{rows}\times\text{columns}$$
#### Apply to multi-head attention
Each of the $m$ heads has three transformations:
- Query: $\theta_q$
- Key: $\theta_k$
- Value: $\theta'$
All heads share the output projection $\theta^{out}$.
###### Example
Suppose we have 4 heads, and each head has:
- Query matrix: $32\times64$
- Key matrix: $32\times64$
- Value matrix: $16\times64$

| Transformation      | Parameters |
| ------------------- | ---------- |
| Query: $32\times64$ | 2,048      |
| Key: $32\times64$   | 2,048      |
| Value: $16\times64$ | 1,024      |
| Total per head      | 5,120      |
Since there are 4 heads, and each has 5,120 parameters, how many parameters do all four heads contain, excluding the shared output projection?$$4\times5,120=\boxed{20,480}$$All four heads contain 20,480 parameters, excluding the shared output projection.
*Include the output projection*
Suppose the concatenated output has 64 dimensions and the desired multi-head output has 64 dimensions.
1. Output matrix shape:$$\theta^{out}\in\mathbb{R}^{64\times64}$$
2. Number of parameters:$$64\times64=\boxed{4,096}$$

|Component|Parameters|
|---|---|
|Four attention heads|20,480|
|Shared output projection|4,096|
|**Total**|**24,576**|
$$N_{\text{total}}=20,480+4,096 =\boxed{24,576}$$

## 5. Feed-forward Network
After attention, the Transformer applies a feed-forward network to each sample's representation. It consists of two linear transformations with a ReLU activation: $$z \longmapsto \theta^\downarrow \left[\theta^\uparrow z\right]_+$$
Where:
- $z$: output representation from multi-head attention.
- $\theta^\uparrow$: first learnable matrix, expanding the representation.
- $[\,\cdot\,]_+$: ReLU activation, defined as $\max(0,r)$.
- $\theta^\downarrow$: second learnable matrix, projecting the result back to the desired dimension.
The intuition: 
- *Attention*: gathers and combines information from other samples.
- *Feed-forward network:* transforms the gathered information into a more useful representation.

| Component            | Main purpose                                                                  |
| -------------------- | ----------------------------------------------------------------------------- |
| Multi-head attention | Learns and combines information from different relationships between samples. |
| Feed-forward network | Applies complex, non-linear transformations to the resulting representations. |
- Multi-head attention captures and combines information from different relationships between samples, producing richer representations. 
- The feed-forward network then applies learnable non-linear transformations to these representations, increasing the model's ability to learn complex patterns.
## 6. Residual Connection
Consider a Transformer block:$$x_s \xrightarrow{\text{Multi-head attention}} x'_s$$
Instead of simply passing $x'_s$ to the next layer, the Transformer can add the original input:$$x'_s + x_s$$
It *preserves the original input representation* so that information is not entirely dependent on the transformed output.
The operation is: $$y_s = x'_s + x_s$$
- $x_s$: original input representation.
- $x'_s$: representation produced by the attention layer.
- $y_s$: combined representation passed forward.
Think of it this way:
- Attention transforms the representation by gathering information from other samples.
- The residual connection adds the original representation back, allowing the next layer to retain both the original information and the newly gathered information.
## 7. Bias terms
A bias allows a linear transformation to shift its output rather than being constrained to pass through the origin.$$\boxed{y=\tilde{\theta}x+b}$$Where:
- $x\in\mathbb R^J$: input vector with $J$ features.
- $\tilde{\theta}\in\mathbb R^{K\times J}$: weight matrix.
- $b\in\mathbb R^K$: learnable bias vector.
- $y\in\mathbb R^K$: output vector.
The weight matrix controls how input features are combined. The bias shifts the resulting output independently of the input.
*Example*:$$y=2x+3$$Without bias, $y=2x$, so when $x=0$, the output must be zero.
With bias, $y=2x+3$, so when $x=0$, the output is 3.
##### Incorportate bias
Rather than writing matrix multiplication and addition separately, the lecture appends a constant 1 to the input:$$x\longrightarrow \begin{bmatrix} 1\\x \end{bmatrix}$$
It also appends the bias as an additional column of the weight matrix:$$\theta= \begin{bmatrix} b & \tilde{\theta} \end{bmatrix}$$
Then:$$\theta \begin{bmatrix} 1\\x \end{bmatrix} = b+\tilde{\theta}x$$
This allows the bias to be included in an ordinary matrix multiplication. 
**Example**
Suppose we change the bias from 3 to 5, while keeping the original weights and input unchanged.$$\tilde{\theta}=\begin{bmatrix}2&1\end{bmatrix}, \quad x=\begin{bmatrix}4\\2\end{bmatrix}, \quad b=5$$
What are the new augmented weight matrix and the resulting output?$$\tilde{\theta}x = \begin{bmatrix}2&1\end{bmatrix} \begin{bmatrix}4\\2\end{bmatrix}$$$$y=8+2+5=\boxed{15}$$
$$x= \begin{bmatrix}4\\2\end{bmatrix}$$
Append 1 as the first coordinate:$$x_{\text{augmented}}= \begin{bmatrix}1\\4\\2\end{bmatrix}$$
Put the bias, 5, in front:$$\theta= \begin{bmatrix}5&2&1\end{bmatrix}$$$$y= \underbrace{\begin{bmatrix}5&2&1\end{bmatrix}}_{1\times3} \underbrace{\begin{bmatrix}1\\4\\2\end{bmatrix}}_{3\times1}$$$$=3(1)+2(4)+1(2)=\boxed{13}$$

## 8. Vision Transformers (ViT)
### 1. Core idea
In the attention mechanism we studied, the model receives a set of samples:$$S=\{s_1,s_2,\ldots,s_k\}$$
Each sample has a feature representation $x_s$.

**A Vision Transformer** uses the same idea, but instead of treating each image as one sample, it *divides the image into smaller patches*. Each patch becomes one sample for the attention mechanism.
### 2. How do we divide an image
- $H$: image height.
- $W$: image width.
- $C$: number of channels.
- $n$: patch side length.
The original image has dimensions:$$H\times W\times C$$
Each patch has dimensions:$$n\times n\times C$$
Notice the patch retains all image channels. For an RGB image, $C=3$.
The lecture assumes that $n$ divides both $H$ and $W$.
**Number of patches**
The lecturer gives:$$\boxed{k=\frac{H\cdot W}{n^2}}$$
Why?
- The image contains $H\cdot W$ pixels.
- Each patch contains $n^2$ pixels.
- Divide the total number of pixels by the number per patch.
### 3. Numerical example
Suppose we have an RGB image:$$H=224,\quad W=224,\quad C=3$$
And choose a patch size:$$n=16$$
The number of patches is:$$k=\frac{224\cdot224}{16^2} =\frac{50176}{256} =\boxed{196}$$Each patch has dimensions:$$16\times16\times3$$Therefore, the image becomes 196 samples.
### 4. Connection to attention
| Standard attention                           | Vision Transformer                                    |
| -------------------------------------------- | ----------------------------------------------------- |
| Samples can represent general input elements | Samples represent image patches                       |
| Each sample has a feature vector             | Each patch is converted into a feature representation |
| Attention relates samples to one another     | Attention relates image patches to one another        |
The model can therefore learn relationships between different image regions.
## 9. Positional Encoding
There is a problem with dividing an image into patches: *attention does not inherently know where each patch came from in the original image.*
For example, consider two patches:
- Patch A: upper-left corner.
- Patch B: lower-right corner.
Even if their visual content is identical, their positions are different.
Your lecturer addresses this by attaching a positional encoding to each patch.
The lecture defines each sample as:$$x_s=(p_s,e_s)$$Where:
- $p_s$: image patch.
- $e_s$: one-hot encoding of the patch's position $s$.
For example, suppose an image has four patches. Their positional encodings could be:$$e_0= \begin{bmatrix}1\\0\\0\\0\end{bmatrix}, \quad e_1= \begin{bmatrix}0\\1\\0\\0\end{bmatrix}$$
Each position has a unique encoding.
## 10. Embedding
The purpose is to convert the patch and its positional encoding into a feature vector in $\mathbb R^J$, which can then be processed by the Transformer.
- Attention operates on feature representations. In a Vision Transformer, raw image patches must first be converted into vectors that the attention mechanism can process.
**Connect the steps:**
1. *Patch extraction*: Divide the image into patches.
2. *Positional encoding*: Attach information about each patch's location.
3. *Embedding*: Transform the patch and positional information into a feature vector.
4. *Transformer*: Apply attention and feed-forward networks to these feature vectors.
##### Embedding formula
$$x\mapsto\theta_{\mathrm{em}}\theta_{\mathrm{pos}}x$$
The two matrices have different roles:
- $\theta_{\mathrm{pos}}$: transforms positional information.
- $\theta_{\mathrm{em}}$: transforms the combined patch and positional representation into the embedding space.
The resulting vector belongs to $\mathbb R^J$, where $J$ is the embedding dimension.
**Important distinction:** The embedding dimension $J$ is the size of the feature representation, not the number of patches.
In general:$$E\in\mathbb R^{k\times J}$$where $k$ is the number of patches and $J$ is the embedding dimension.
## 11. Languag Transformers
Vision Transformer pipeline:$$Image → Patches → Positional encoding → Embedding → Transformer.$$
The main difference is the type of samples:
- Vision Transformer: image patches.
- Language Transformer: words (tokens).
*Distinction*
Positional encoding gives the Transformer information about word positions, allowing attention to use both word content and position when learning relationships.
## 12. Causal masking
In language modelling, the task is to predict the next token based on previous tokens.
*Example*:
`The dog chased the ...`
When predicting the next word, the model should only use information available up to that position—not words that come later in the sequence.
The lecture defines the rule:$$\boxed{p'\leq p}$$Here:
- $p$: current position.
- $p'$: position of a token being attended to.
A token at position $p$ can attend only to positions $p'\leq p$.

## 13. Vision Transformers vs. Language Transformers
Both architectures use the same Transformer foundation:
1. Convert input data into feature representations using an embedding.
2. Process the representations using Transformer blocks.
3. Use the resulting representations for the required output.
The main difference is **what counts as a sample (token)** and whether causal masking is needed.
### 1. Vision Transformer (ViT)
The number of patches is:$$k=\frac{HW}{n^2}$$
Each patch becomes one sample, and its positional encoding tells the model where it belongs in the original image.
The embedding maps each patch and its position into a $J$-dimensional representation. These representations are then processed by the Transformer.
### 2. Language Transformer
$$P=\{-1,-2,\ldots,-n\}$$
The task is to predict the token at position $0$.
Each sample contains:
- A token $t_p$, representing the word.
- Its position $p$, representing where it occurs in the sequence.
The embedding maps these into $J$-dimensional representations. After Transformer processing, a projection maps the final representation into:$$\mathbb R^T$$The output $y$ contains the **logits** for the possible next tokens.
The important additional mechanism is causal masking:$$p'\leq p$$A position can attend only to itself and earlier positions, never future positions.
### 3. Comparison
| spect                  | Vision Transformer                              | Language Transformer                    |
| ---------------------- | ----------------------------------------------- | --------------------------------------- |
| Input                  | Image                                           | Sequence of words/tokens                |
| Sample/token           | Image patch                                     | Word/token                              |
| Positional information | Patch position                                  | Word position                           |
| Embedding              | Patch + position                                | Token + position                        |
| Transformer            | Attention and feed-forward blocks               | Attention and feed-forward blocks       |
| Causal masking         | Not specified in the lecture's ViT construction | Used to prevent access to future tokens |
| Output                 | Depends on the vision task                      | Logits for next-token prediction        |
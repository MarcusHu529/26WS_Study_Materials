# Logistic Regression
## 4(a): Derive equation
### 1. Derive the likelihood contribution
$$p(Y_s = 0 \mid X_s, \Theta) = 1-\frac{1}{1+e^{-r_s}} \\ = \frac{1 + e^{-r_s}}{1 + e^{-r_s}} - \frac{1}{1 + e^{-r_s}}= \frac{e^{-r_s}}{1 + e^{-r_s}} \\= \frac{e^{-r_s} \cdot e^{r_s}}{(1 + e^{-r_s}) \cdot e^{r_s}}= \frac{1}{e^{r_s} + 1}$$
### 2. Derive the log probability ratio
We have both probabilities:
$$p(Y_s=1\mid X_s,\Theta) =\frac{1}{1+e^{-r_s}}\\

p(Y_s=0\mid X_s,\Theta) =\frac{1}{1+e^{r_s}}$$
Logit function: $$\ln \frac{p(Y_s=1\mid X_s,\Theta)} {p(Y_s=0\mid X_s,\Theta)}$$
Substitue:$$= \ln \left( \frac{1 + e^{r_s}}{1 + e^{-r_s}} \right)\\= \ln \left( \frac{(1 + e^{r_s}) \cdot e^{r_s}}{(1 + e^{-r_s}) \cdot e^{r_s}} \right) \\= \ln \left( \frac{(1 + e^{r_s}) \cdot e^{r_s}}{e^{r_s} + 1} \right) \\= \ln \left( e^{r_s} \right) \\=r_{s}$$
$\ln(e^x) = x$, so $\ln \left( e^{r_s} \right) = r_{s}$
### 3. Log-likelihood contribution of one training sample
$$\begin{aligned} \ln p(y_s\mid x_s,\theta) ={}&y_s\ln \frac{p(1\mid x_s,\theta)} {p(0\mid x_s,\theta)}\\ &+\ln p(0\mid x_s,\theta) \end{aligned}\\=y_{s}r_{s}+\ln\left( \frac{1}{1+e^{r_{s}}} \right)\\=y_{s}r_{s}-\ln(1+e^{r_{s}})$$
### 4. Connect to the logistic loss function
We have the equation that maximizes the log posterior:
$$\ln p(y_s\mid x_s,\theta) =y_sr_s-\ln(1+e^{r_s})$$
To covert maximization of the log-likelihood into minimization, multiply by -1 $$-\ln p(y_s\mid x_s,\theta) =-y_sr_s+\ln(1+e^{r_s})$$
Substitute $r_s=f_\theta(x_s)$:$$L(f_\theta(x_s),y_s) =-y_sf_\theta(x_s) +\ln(1+e^{f_\theta(x_s)})$$
### 5. Derive the Gaussian regularization term
We have$$\sum_{v\in V}\ln p_{\Theta_v}(\theta_v)$$
Where:$$p_{\Theta_v}(\theta_v) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{\theta_v^2}{2\sigma^2}}$$
Take the logarithm:$$\begin{aligned} \ln p_{\Theta_v}(\theta_v) ={}&\ln\left( \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{\theta_v^2}{2\sigma^2}} \right) \end{aligned}$$
Using the logarithm product rule:$$=\ln\left(\frac{1}{\sigma\sqrt{2\pi}}\right) -\frac{\theta_v^2}{2\sigma^2}$$
Now simplify the first term:$$\ln\left(\frac{1}{\sigma\sqrt{2\pi}}\right) =-\ln(\sigma)-\frac12\ln(2\pi)$$
Therefore:$$\ln p_{\Theta_v}(\theta_v) = -\frac{\theta_v^2}{2\sigma^2} -\ln(\sigma) -\frac12\ln(2\pi)$$
##### Discard the constants
We want to optimize variable $\theta$
So we want to maximize: $$\sum_{v\in V}\ln p_{\Theta_v}(\theta_v)$$
Which is $$\begin{aligned} =&-\sum_{v\in V}\frac{\theta_v^2}{2\sigma^2}\\ &-\sum_{v\in V}\ln(\sigma) -\sum_{v\in V}\frac12\ln(2\pi) \end{aligned}$$
- $\theta_v^2$ depends on the parameters.
- $\sigma$ is fixed.
- $2\pi$ is a mathematical constant.
Therefore, the last two terms do not change when we optimize $\theta$.
We can *discard* them without changing the optimal parameters.
Recall the squared L2 norm:$$\|\theta\|_2^2=\sum_{v\in V}\theta_v^2 $$
Thus:$$\sum_{v\in V}\ln p_{\Theta_v}(\theta_v) \propto -\frac{1}{2\sigma^2}\|\theta\|_2^2$$
Here, proportionality means equality up to an additive constant.
### 6. Combine likelihood and prior
##### Log-likelihood 
$$\sum_{s\in S} \left[ y_sf_\theta(x_s) -\ln(1+e^{f_\theta(x_s)}) \right]$$
##### Log-prior
$$-\frac{1}{2\sigma^2}\|\theta\|_2^2$$
To convert this into minimization, multiply everything by -1:
$$\phi(\theta)= \sum_{s\in S} \left[ -y_sf_\theta(x_s) +\ln(1+e^{f_\theta(x_s)}) \right] +\frac{1}{2\sigma^2}\|\theta\|_2^2$$
## 4(b): Prove convexity
### 1. Understand the math requirement
For a twice-differentiable function, we can prove convexity by showing that its Hessian matrix is positive semidefinite: $$ \boxed{\nabla_\theta^2\phi(\theta)\succeq 0}$$
It is the multidimensional version of $f''(x) \ge 0$: the *Hessian* is the matrix of second-order partial derivatives, and *positive semidefinite* ($z^T H z \ge 0$) means the function curves upward in every direction like a bowl, guaranteeing convexity.
The *Hessian* is the matrix of second-order partial derivatives:
$$\nabla_\theta^2\phi(\theta) = \begin{bmatrix} \frac{\partial^2\phi}{\partial\theta_1^2} & \cdots & \frac{\partial^2\phi}{\partial\theta_1\partial\theta_m} \\ \vdots & \ddots & \vdots\\ \frac{\partial^2\phi}{\partial\theta_m\partial\theta_1} & \cdots & \frac{\partial^2\phi}{\partial\theta_m^2} \end{bmatrix}$$
Positive semidefinite means:$$z^T\nabla_\theta^2\phi(\theta)z\geq 0$$
for every vector z.
### 2. Two differentiates
To simplify the derivation, define:$$ r=f_\theta(x)=\langle\theta,x\rangle$$
The logistic loss for one sample is: $$L(r,y)=-yr+\ln(1+e^r)$$
First calculate the derivative with respect to r to find the curvature:
$$\frac{\partial L}{\partial r}$$
Chain rule: $[\ln(u)]' = \frac{1}{u} \cdot u'$：
$$\frac{d}{dr} \ln(1 + e^r) = \frac{1}{1 + e^r} \cdot \frac{d}{dr}(1 + e^r) = \frac{1}{1+e^r}+0 + e^r = \frac{1}{1+e^r}+ e^2$$

Simplify it to Sigmoid function $\sigma(r)$
$$\frac{e^r}{1 + e^r} = \frac{1}{e^{-r} + 1} = \frac{1}{1 + e^{-r}} = \sigma(r)$$
Thus:
$$\frac{\partial L}{\partial r} = -y + \frac{1}{1 + e^{-r}} = \sigma(r) - y$$
Second derivative:
$$\frac{\partial^2 L}{\partial r^2} =\frac{d}{dr}\sigma(r)\\=\frac{d}{dr} \frac{1}{1+e^{-r}} \\=\frac{d}{dr} (1+e^{-r})^{-1}$$
Outer: $u^{-1}=-1*u^{-2}$
Inner: $(1+e^{-r})'=e^{-r}*(-1)=-e^{-r}$
Combine: $\frac{d}{dr}\sigma(r)=-(1+e^{-r})^{-2}*(-e^{-r})=\frac{e^{-r}}{(1+e^{-r})^2}$
Simplify: $$\sigma'(r) = \frac{1}{1 + e^{-r}} \cdot \frac{e^{-r}}{1 + e^{-r}}$$$$\frac{e^{-r}}{1 + e^{-r}} = \frac{(1 + e^{-r}) - 1}{1 + e^{-r}} = 1 - \frac{1}{1 + e^{-r}} = 1 - \sigma(r)$$
$$\sigma'(r) = \sigma(r)\big(1 - \sigma(r)\big)$$
For all real number r, Sigmoid outputs $0<\sigma(r)<1$:
$$\frac{\partial^2 L}{\partial r^2} = \sigma'(r) = \sigma(r)\big(1 - \sigma(r)\big) > 0$$
### 3. Move from scalar differentiation to vector differentiation
Recall the linear function:$$r_s=f_\theta(x_s)=\langle\theta,x_s\rangle$$
Expanded:                           $r_s=\sum_{v\in V}\theta_v x_{s,v}$
The important relationship is:$$\frac{\partial r_s}{\partial\theta_v}=x_{s,v}$$
Using the chain rule:$$\frac{\partial L}{\partial\theta_v} = \frac{\partial L}{\partial r_s} \frac{\partial r_s}{\partial\theta_v}\\=(\sigma(r_{s})-y_{s})x_{s,v}$$
In vector notation: $$\nabla_\theta L =(\sigma(r_s)-y_s)x_s$$
This is the gradient of one sample's logistic loss.
### 4. Understand the Hessian
For one sample: $\nabla_\theta L =(\sigma(r_s)-y_s)x_s$
The Hessian is: $$\nabla_\theta^2 L = \sigma(r_s)(1-\sigma(r_s)) x_sx_s^T$$If $x_s\in\mathbb R^m$, then:
- $x_s: m\times1$ column vector.
- $x_s^T: 1\times m$ row vector.
- $x_sx_s^T: m\times m$ matrix.
We know: $0<\sigma(r_s)<1$
Therefore: $\sigma(r_s)(1-\sigma(r_s))>0$
And: $x_sx_s^T\succeq0$
Thus:$$\nabla_\theta^2L_s\succeq0 \\ \sum_{s\in S}\nabla_\theta^2L_s\succeq0$$
Now consider the regularization term: $$R(\theta)=\frac{1}{2\sigma^2}\|\theta\|_2^2$$
Its Hessian is: $$\nabla_\theta^2R(\theta) =\frac{1}{\sigma^2}I$$
Since $\sigma^2 \gt 0$: $$\frac{1}{\sigma^2}I\succ0$$
Combining both terms:$$\nabla_\theta^2\phi(\theta) = \sum_{s\in S} \sigma(r_s)(1-\sigma(r_s))x_sx_s^T +\frac{1}{\sigma^2}I$$
For finite positive $\sigma$, the regularized objective is actually *strictly convex*, which is stronger than merely convex.
This means it has at most one global minimizer.
![[Pasted image 20261204205845.png]]
## 4(c): Calculate the gradient
### 1. Differentiate the regularization term
$$\phi(\theta)= \sum_{s\in S} \left[ -y_sf_\theta(x_s)+\ln(1+e^{f_\theta(x_s)}) \right] +\frac{1}{2\sigma^2}\|\theta\|_2^2$$
We already know the gradient of one sample's logistic loss:$$ \nabla_\theta L_s =(\sigma(r_s)-y_s)x_s$$
  $R(\theta)=\frac{1}{2\sigma^2}\|\theta\|_2^2=\frac{1}{2\sigma^2} \sum_{v \in V}\theta^2_{v}$
$$\begin{aligned} \frac{\partial R}{\partial\theta_v} &=\frac{1}{2\sigma^2}\cdot 2\theta_v\\ &=\boxed{\frac{\theta_v}{\sigma^2}} \end{aligned}$$
In vector notation:$$\nabla_\theta R(\theta)=\frac{1}{\sigma^2}\theta$$
### 2. Combine both gradient components
We already derived the logistic loss gradient for one sample:$$ \nabla_\theta L_s =(\sigma(f_\theta(x_s))-y_s)x_s$$
Summing over all samples:$$\nabla_\theta L = \sum_{s\in S} (\sigma(f_\theta(x_s))-y_s)x_s$$
Adding the regularization gradient gives:$$\boxed{ \nabla_\theta\phi(\theta) = \sum_{s\in S} (\sigma(f_\theta(x_s))-y_s)x_s +\frac{1}{\sigma^2}\theta }$$
This is the gradient of the complete objective function.
##### Understand the result
|Component|Effect|
|---|---|
|Logistic gradient|Adjusts weights to improve predictions|
|Regularization gradient|Pulls weights towards zero|
This is why L2 regularization is sometimes called _weight decay_.
## 4(d): Implement gradient descent
##### 1. Understanding the quesiton
 Imagine an image containing flowers and a background. We want the computer to classify every relevant pixel:
 - `1`: foreground (flower)
 - `0`: background
But how can a computer decide whether a pixel belongs to a flower?
- We can examine the pixel's local neighborhood
$$\text{Local image region} \longrightarrow \text{Logistic Regression} \longrightarrow \text{Foreground probability}$$
This is called pixel-level classification.
##### 2. How does logistic regression fit into this?
For one training example $s$, we have:
- $x_s$: the input feature vector.
- $y_s$: the correct label, either 0 or 1.
- $\theta$: the model parameters (weights).
The model first computes a linear score:$$r_s=f_\theta(x_s)=\theta^Tx_s$$
Then it applies the sigmoid function:$$\hat y_s=\sigma(r_s)=\frac{1}{1+e^{-r_s}}$$
The model learns the weights $\theta$ from labeled training data. It does this by minimizing the logistic regression objective.
For this exercise, the regularization term is ignored because $\sigma\to\infty$.
$$\phi(\theta)= \sum_{s\in S} \left[ -y_s\theta^Tx_s+ \ln(1+e^{\theta^Tx_s}) \right]$$
The code needs to calculate this objective's predictions, loss, and gradient, then update $\theta$ using gradient descent.
##### 3. Starter code overview
The code is organized into four stages:
1. Load and preprocess image data.
2. Convert local image regions into feature vectors.
3. Train logistic regression using gradient descent.
4. Predict labels and visualize the results.
###### 1: Load the training image
`X_train, y_train = load_train_data()`
The function load two files:
- `flowers.png`: the original RGB image.
- `flowers_labels.png`: the correct segmentation mask
The image is converted from:
$$(H,W,C)\longrightarrow(C,H,W)$$
This is simply a change in array dimension order.
###### 2: Prepare the input features
`X_windows = preprocess_x(X_train, kernel_size)`
The function does two things:
1. *Normalize the image*
	- `z_normalize()` normalizes each color channel independently.
	- Why? Because the original RGB pixel values are usually in the range 0–255. Normalization puts the values on a more comparable scale, which can make gradient-based optimization easier.
2. Extract local windows
	- `window_X_data()` extracts a 5×5 neighborhood around every valid pixel.
###### 3. Prepare the correct labels
`y_windows = preprocess_y(y_train, kernel_size)`
The label image is also transformed so that its samples correspond exactly to the extracted image windows.
There are two operations:
1. Divide the label values by 255, converting the assumed values 0 and 255 into 0 and 1.
2. Remove the outer two rows and columns, because those pixels do not have complete $5\times5$ neighborhoods.
Then the remaining 2D label image is flattened into a vector:
$$y_{\text{windows}}\in\mathbb R^N$$

|Array|Shape|Meaning|
|---|---|---|
|`X_windows`|`(N, 75)`|Input features|
|`y_windows`|`(N,)`|Correct labels|
*This correspondence is essential*: row s of `X_windows` and element s of `y_windows` describe the same center pixel.
###### 4. Initialize the model
`theta = np.random.randn(kernel_size*kernel_size*channels)`
The code initializes the model weights randomly.
With a 5×5 RGB window:$$\theta\in\mathbb R^{75}$$
There is one weight for each input feature.
At this point, the model has not learned anything useful yet. Its predictions are based on random weights.
###### 5. Train the model
```
theta = train_fixed_lr(
    X_windows, y_windows, theta, lr, steps, log_step
)
```
This is the central part of the exercise.
The function receives:
- `X_windows`: all training inputs.
- `y_windows`: all correct labels.
- `theta`: initial model weights.
- `lr`: learning rate, here `0.00003`.
- `steps`: number of gradient updates, here `200`.
- `log_step`: logging interval, here `20`.
Your task is to implement the training loop.
At each iteration:
1. Calculate predictions using the current $\theta$.
2. Calculate the gradient of the loss
3. Update $\theta$ using the gradient descent rule.
$$\theta^{(t+1)} = \theta^{(t)}-\lambda\nabla_\theta\phi(\theta^{(t)})$$
Notice that the gradient is calculated using the current parameters, before updating them.
After 200 updates, the function returns the learned parameters.
###### 6. Evaluate the trained model
`plot(X_train, theta, labels=y_train, kernel_size=kernel_size)`
Then it loads the test image and calls `plot()` again without labels.
Inside `plot()`, the function calls `predict()`.
`predict()` performs these operations:
1. Extract local windows from the image.
2. Pass the windows and learned weights to `y_theta()`.
3. Obtain one probability for each valid pixel.
4. Reshape the probability vector into a 2D image.
For example, a model produces:$$[0.95,\ 0.12,\ 0.81,\ 0.23]$$After reshaping, these probabilities form part of a probability map.
The plot displays two versions:
- *Fractional predictions*: the actual probabilities.
- *Rounded predictions*: probabilities converted into binary labels using a 0.5 threshold.
This allows you to visually inspect how well the mode
l separates flowers from the background.
##### 4. Before coding
|Exercise|Mathematical task|Python implementation|
|---|---|---|
|(a)|Derive the logistic regression objective|No code|
|(b)|Prove convexity|No code|
|(c)|Derive the gradient|No code|
|(d)|Implement logistic regression and gradient descent|Five incomplete functions|
![[Pasted image 20261205224819.png]]

# Recap
## 1. Supervised learning: The basic setup
A dataset containing inputs and their corresponding labels:$$T=(S,X,x,y)$$
which: $$x:S\rightarrow\mathbb R^V$$

$$y:S\rightarrow\{0,1\}$$
*Interpretation*
- S: Set of training samples
- V: Set of features
- $x_s$: Feature vector of sample s
- $y_s$: Ground-truth binary label (0 or 1)
## 2. Linear functions and model parameters
$$f_\theta(\hat{x})=\langle\theta,\hat{x}\rangle$$
Expaned:$$f_\theta(\hat{x}) =\sum_{v\in V}\theta_v\hat{x}_v$$
*Interpretation*
- $\theta$: Model parameters (weight)
- $\hat{x}$: Input feature vector
- $\theta_v$ Weight associated with feature $v$
- $\hat{x}_{v}$: Value of feature $v$
- $\langle\theta,\hat{x}\rangle$: Inner product
*Intuition:* The model calculates a weighted sum of input features
## 3. Logistic loss and sigmoid function
##### 1. Sigmoid function
Probability of class 1 is defined as: $$p(Y_s=1\mid X_s,\Theta) =\frac{1}{1+e^{-f_\theta(x_s)}}$$
It transforms any real-valued input into a probability between 0 and 1.
![[Pasted image 20261204124027.png]]
The decision boundary is:$$f_{\theta}(x)=0$$
- If $f_{\theta}(x)>0$, predict class 1.
- If $f_{\theta}(x)<0$, predict class 0.
##### 2. Probability of class 0
Because the labels are binary: $$p(Y_s=0\mid X_s,\Theta) =1-p(Y_s=1\mid X_s,\Theta)$$
Two probabilities must sum to 1
##### 3. Logistic loss
$$L(r,b)=-rb+\ln(1+e^r)$$
- r: Linear prediction
- b: ground-truth bianry label
$$L(f_\theta(x_s),y_s)$$
The loss measures how poorly the model predicts the correct label.
###### Case 1: Ground truth is 1
$$L(r,1)=-r+\ln(1+e^r)$$
When r is strongly positive, the loss approaches 0.
###### Case 2: Ground truth is 0
$$L(r,0)=\ln(1+e^r)$$
When r is strongly negative, the loss approaches zero.
*The important principle:* the model should produce positive predictions for class 1 and negative prediction for class 0.
## 4. Probabilistic interpretation: Likelihood and prior
##### 1. Likelihood: Sigmoid distribution
$$p_{Y_s|X_s,\Theta}(1) =\frac{1}{1+e^{-f_\theta(x_s)}}$$
This describes how likely the observed label iss, given the input model parameters.
##### 2. Gaussian Prior: Normal distribution
$$p_{\Theta_v}(\theta_v) = \frac{1}{\sigma\sqrt{2\pi}} e^{-\frac{\theta_v^2}{2\sigma^2}}$$
This is a Gaussian distribution centered at zero.
- $\theta_v$: Individual model parameter.
- $\sigma$: Standard deviation.
- $\sigma^2$: Variance.
The Gaussian prior expresses a preference for smaller parameter values. Because very large weights can make the model overly sensitive to its input features.
##### 3. Maximum a posteriori estimation (MAP)
The objective is to find parameters that maximize the posterior probability: $$\theta^*=\arg\max_\theta P(\theta\mid X,Y)$$
Using Bayes' theorem:$$P(\theta\mid X,Y) \propto P(Y\mid X,\theta)P(\theta)$$
- Likelihood $P(Y\mid X,\theta)$: Fit the training data
- Prior $P(\theta)$: Prefer reasonable parameter values
This is the connection between probabilitic modeling and regularized logistic regression.
## 5. From MAP to the objective function
##### Transformation 1: Product becomes sum
Taking logarithms: $$\ln\prod_s p_s=\sum_s\ln p_s$$
##### Transformation 2: Binary labels
Because $y_s\in\{0,1\}$, the log probability can be written as:
$$\begin{aligned} \ln p(y_s\mid x_s,\theta) ={}&y_s\ln p(1\mid x_s,\theta)\\ &+(1-y_s)\ln p(0\mid x_s,\theta) \end{aligned}$$
The log-likelihood $\ln p(y_s \mid x_s, \theta)$ of observing the binary label $y_s \in \{0, 1\}$ given the input features $x_s$ and model parameters $\theta$ is expressed as a weighted sum of the log-probabilities for the positive class $p(1 \mid x_s, \theta)$ and negative class $p(0 \mid x_s, \theta)$, where $y_s$ and $(1 - y_s)$ act as binary switches selecting the term corresponding to the true label.
##### Transformation 3: Substitute sigmoid and Gaussian
$$\phi(\theta)= \sum_{s\in S} \left[ -y_sf_\theta(x_s) +\ln(1+e^{f_\theta(x_s)}) \right] +\frac{1}{2\sigma^2}\|\theta\|_2^2$$
$$\|\theta\|_2^2=\sum_{v\in V}\theta_v^2$$
$$\underbrace{\sum_{s\in S}L(f_\theta(x_s),y_s)}_{\text{Logistic loss}} + \underbrace{\frac{1}{2\sigma^2}\|\theta\|_2^2}_{\text{L2 regularization}}$$
We minimize this objective to learn the model parameters.
## 6. Convexity and gradient descent
### 1. convexity
A convext function has no local minimum that is worse than its global minimum.
For a twice-differentiable function, convexity can b established by showing: $$\nabla_\theta^2\phi(\theta)\succeq 0$$
This means its Hessian matrix is positive semidefinite.
### 2. Gradient
The gradient describes the direction of steepest increase of the objective:
$$\nabla_\theta\phi(\theta)$$
### Gradient descent
$$\theta\leftarrow\theta-\lambda\nabla_\theta\phi$$
Where:
- $\theta$: Current model parameters
- $\lambda$: Learning rate
- $\nabla_\theta\phi(\theta)$: Gradient of the objective
A larger learning rate means larger parameter updates. A smaller learning rate means smaller updates.


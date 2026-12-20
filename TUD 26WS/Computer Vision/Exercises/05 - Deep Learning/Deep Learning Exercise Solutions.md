## 1. Manual Forward Pass 
##### For $x$
For $x = (1, 3, 2, 3, 1)$ and $\theta = (1, 2, 1, -1, 0, 1)$:
- Input activations: $\alpha_{v_k^0\theta}(x) = x_{v_k^0}$ for $k \in \{0, 1, 2, 3, 4\}$.
- Hidden-layer activations:$$\begin{aligned}\alpha_{v_0^1\theta}(x) &= \theta_0 x_{v_0^0} + \theta_1 x_{v_1^0} + \theta_2 x_{v_2^0} = 1(1) + 2(3) + 1(2) = 9, \\
  \alpha_{v_1^1\theta}(x) &= \theta_0 x_{v_1^0} + \theta_1 x_{v_2^0} + \theta_2 x_{v_3^0} = 1(3) + 2(2) + 1(3) = 10, \\\alpha_{v_2^1\theta}(x) &= \theta_0 x_{v_2^0} + \theta_1 x_{v_3^0} + \theta_2 x_{v_4^0} = 1(2) + 2(3) + 1(1) = 9.\end{aligned}$$
- Network output:$$f_\theta(x) = \alpha_{v_0^2\theta}(x) = \theta_3 \alpha_{v_0^1\theta}(x) + \theta_4 \alpha_{v_1^1\theta}(x) + \theta_5 \alpha_{v_2^1\theta}(x) = (-1)(9) + 0(10) + 1(9) = 0.$$
##### For $x'$
For $x' = (1, 3, 1, 6, 7)$ and $\theta = (1, 2, 1, -1, 0, 1)$:
- Input activations: $\alpha_{v_k^0\theta}(x') = x'_{v_k^0}$ for $k \in \{0, 1, 2, 3, 4\}$.
- Hidden-layer activations:$$\begin{aligned}\alpha_{v_0^1\theta}(x') &= \theta_0 x'_{v_0^0} + \theta_1 x'_{v_1^0} + \theta_2 x'_{v_2^0} = 1(1) + 2(3) + 1(1) = 8, \\
  \alpha_{v_1^1\theta}(x') &= \theta_0 x'_{v_1^0} + \theta_1 x'_{v_2^0} + \theta_2 x'_{v_3^0} = 1(3) + 2(1) + 1(6) = 11, \\\alpha_{v_2^1\theta}(x') &= \theta_0 x'_{v_2^0} + \theta_1 x'_{v_3^0} + \theta_2 x'_{v_4^0} = 1(1) + 2(6) + 1(7) = 20.\end{aligned}$$
- Network output:$$f_\theta(x') = \alpha_{v_0^2\theta}(x') = \theta_3 \alpha_{v_0^1\theta}(x') + \theta_4 \alpha_{v_1^1\theta}(x') + \theta_5 \alpha_{v_2^1\theta}(x') = (-1)(8) + 0(11) + 1(20) = 12.$$
The first layer (1,2,1)(1, 2, 1)(1,2,1) applies a 1D binomial smoothing filter (a discrete approximation to a Gaussian filter, up to scaling), and the second layer (−1,0,1)(-1, 0, 1)(−1,0,1) applies a central-difference derivative operator. Together, the two-layer network computes a **smoothed 1D derivative (edge detector)**, analogous to a 1D Sobel / Derivative-of-Gaussian filter.
## 2. Backward Propagation
$$\begin{aligned}
\frac{\partial f_\theta}{\partial \theta_0}(x)
&= \underbrace{\frac{\partial g_{v_0^2\theta}}{\partial \theta_0}}_{0} \cdot \underbrace{\Delta_{v_0^2, v_0^2}}_{1}
 + \underbrace{\frac{\partial g_{v_0^1\theta}}{\partial \theta_0}}_{x_{v_0^0}} \cdot \underbrace{\Delta_{v_0^1, v_0^2}}_{\theta_3}
 + \underbrace{\frac{\partial g_{v_1^1\theta}}{\partial \theta_0}}_{x_{v_1^0}} \cdot \underbrace{\Delta_{v_1^1, v_0^2}}_{\theta_4}
 + \underbrace{\frac{\partial g_{v_2^1\theta}}{\partial \theta_0}}_{x_{v_2^0}} \cdot \underbrace{\Delta_{v_2^1, v_0^2}}_{\theta_5} \\
&= \theta_3 x_{v_0^0} + \theta_4 x_{v_1^0} + \theta_5 x_{v_2^0}.
\end{aligned}$$
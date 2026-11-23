## a)
**Answer:** BDT $\theta_{2}$ defines the function.

## b)
**Thoughts:** 
- $g(x)$ can be both 1 and 0 when $x_{0}$ is 0 or 1, so both depend on $x_1$ and $x_2$.
- $x_{1}$ does not affect the output
-  $g(x_0,x_1,x_2)=x_0\oplus x_2$

| x0  | x1  | x2  | g(x) |
| --- | --- | --- | ---- |
| 1   | 0   | 1   | 0    |
| 1   | 1   | 1   | 0    |
| 1   | 0   | 0   | 1    |
| 1   | 1   | 0   | 1    |

| x0  | x1  | x2  | g(x) |
| --- | --- | --- | ---- |
| 0   | 0   | 1   | 1    |
| 0   | 1   | 1   | 1    |
| 0   | 0   | 0   | 0    |
| 0   | 1   | 0   | 0    |
![[Pasted image 20261122235604.png]]
## C)
### Understand the question
1. $V$ : finite, non-empty set such as $V={x_0,x_1,x_2}$.
	- Finite: there are only finitely many variables.
	- Non-empty: there is at least one variable.
2. $\{0,1\}^{V}$ : The set of all possible binary assignments to the variables in $V$.
	- $\{0,1\}^{V} = \{(0,0),(0,1),(1,0),(1,1)\}$
	- If $V$ contains $n$ variables:
		- $|\{0,1\}^{V}|=2^n$
3. $A,B\subseteq\{0,1\}^{V}$: Both $A$ and $B$ are subsets of all possible binary assignments.
	- Example:
		- $A=\{(0,0),(0,1)\}$
		- $B=\{(1,0)\}$
4. $A\cap B=\emptyset$: Disjoint set $A$ and $B$ means that they have no common elements.
	- A deterministic decision tree cannot assign two different outputs to the same input.
5. $f_\theta(a)=0 \quad \forall a\in A$ and $f_\theta(b)=1 \quad \forall b\in B$
	- A collection of inputs $A$ that must produce output 0.
	- A collection of inputs $B$ that must produce output 1.
### Main idea: Recursive construction
$$\operatorname{grow}(d,V',A',B')$$

| Parameter | Meaning                             |
| --------- | ----------------------------------- |
| d         | Current node (sub-root)             |
| V'        | Variables not yet tested            |
| A'        | Remaining inputs requiring output 0 |
| B'        | Remaining inputs requiring output 1 |
The algorithm has three cases:
**Case 1: $A' = \emptyset$**
Reason: There are no remaining inputs requiring output 0. All remaining constrained inputs belong to B'.
**Case 2: $B' = \emptyset$**
Reason: There are no remaining inputs requiring output 1. All remaining constrained inputs belong to A'.
**Case 3: Both sets are non-empty**
1. Choose a variable $u\in V'$.
2. Make node d an internal node testing u.
3. Create two child nodes, corresponding to u=0 and u=1.
4. Recursively construct both subtrees.
The new subsets are:
$$A'_j=\{a\in A'\mid a_u=j\}$$$$B'_j=\{b\in B'\mid b_u=j\}$$

where $j\in\{0,1\}$.

The recursive calls are:$$\operatorname{grow} \left( d_j,\, V'\setminus\{u\},\, A'_j,\, B'_j \right)$$
Notation:
- $a_u$: value of variable \(u\) in input a.
- j: branch value, either 0 or 1.
- $V'\setminus\{u\}$: remaining variables after removing the tested variable.

```
Function grow(d, V', A', B'):

    if A' = empty:
        make d a leaf
        output(d) = 1

    else if B' = empty:
        make d a leaf
        output(d) = 0

    else:
        choose u in V'
        make d an internal node testing u

        for j in {0, 1}:
            create a fresh child node d_j

            A'_j = {a in A' | a_u = j}
            B'_j = {b in B' | b_u = j}

            grow(d_j, V' \ {u}, A'_j, B'_j)

            connect d to d_j
            label edge (d, d_j) with j
```
$$u=\arg\min_{u\in V'} \sum_{j=0}^{1} \min\left( |\{a\in A'\mid a_u=j\}|, |\{b\in B'\mid b_u=j\}| \right)$$
## D)
Let$$A=f^{-1}(0):= \{x\in\{0,1\}^{V}\mid f(x)=0\}$$and$$B=f^{-1}(1):= \{x\in\{0,1\}^{V}\mid f(x)=1\}$$be the sets of inputs mapped to 0 and 1, respectively.
Since \(f\) is a Boolean function, \(A\cap B=\emptyset\).
By part (c), there exists a BDT \(\theta\) such that$$f_\theta(x)=0\quad\forall x\in A$$and
$$f_\theta(x)=1\quad\forall x\in B.$$
By the definitions of \(A\) and \(B\), it follows that
$$\boxed{ f(x)=f_\theta(x) \quad\forall x\in\{0,1\}^{V}. }$$
Hence, every Boolean function has a BDT representation.
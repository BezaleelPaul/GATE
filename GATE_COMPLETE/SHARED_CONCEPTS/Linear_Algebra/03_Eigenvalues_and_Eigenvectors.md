# Eigenvalues, Eigenvectors, Diagonalization & Spectral Theorem

- **Syllabus IDs**: `CS-EM-LA-003`, `DA-LA-005`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-004` (MIT 18.06 Linear Algebra, Gilbert Strang), `SRC-015` (Pattern Recognition and Machine Learning, Bishop)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **GATE CS (`CS-EM-LA-003`)**: *"Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition."*
- **GATE DA (`DA-LA-005`)**: *"eigenvalues and eigenvectors,"*

### Prerequisites
- [01_Matrices_Determinants_Rank.md](./01_Matrices_Determinants_Rank.md) (`CS-EM-LA-001`, `DA-LA-002` — determinants, trace, rank, orthogonal/symmetric/idempotent matrices, quadratic forms).
- [02_Systems_of_Linear_Equations.md](./02_Systems_of_Linear_Equations.md) (`CS-EM-LA-002`, `DA-LA-003` — homogeneous systems $Ax=0$, null space).

### Related CS vs. DA Topics & Depth Distinction
| Aspect | GATE CS (`CS-EM-LA-003`) | GATE DA (`DA-LA-005`) |
| :--- | :--- | :--- |
| **Core Focus** | Characteristic polynomial, $\text{tr}(A) = \sum \lambda_i$, $\det(A) = \prod \lambda_i$, eigenvalues of $A^k, A^{-1}, f(A)$, AM vs. GM, Cayley–Hamilton Theorem, diagonalizability. | All CS core topics **plus** **Spectral Theorem** ($A = Q\Lambda Q^T$ for real symmetric matrices), eigenvalues of special matrices (orthogonal, projection, PSD/PD), **Rayleigh quotient**, and **PCA** (eigenvectors of covariance matrix). |
| **Typical Question Style** | Finding $\lambda$ of $A^3 + 2A + I$, using $\sum \lambda_i = \text{tr}(A)$ to find missing eigenvalue, checking if $A$ is diagonalizable, rank-1 matrix eigenvalues. | Orthogonal diagonalization, connecting $\lambda_i > 0$ to positive definiteness, variance maximization via Rayleigh quotient, $A^T A$ eigenvalues for SVD. |
| **Downstream Links** | Markov chains (steady state $\lambda = 1$), PageRank, Graph Spectra, Recurrences ($A^k$). | [04_Matrix_Decompositions_LU_SVD.md](./04_Matrix_Decompositions_LU_SVD.md) (SVD via $A^TA$), PCA, Ridge Regression. |

---

## B. Fundamentals

### 1. What are Eigenvalues and Eigenvectors?
Normally, when a square matrix $A \in \mathbb{R}^{n \times n}$ multiplies a vector $x \in \mathbb{R}^n$, it both **rotates** (changes direction) and **scales** (changes length) $x$.
An **eigenvector** of $A$ is a **non-zero** vector $x \neq 0$ whose direction is **unchanged** by $A$—it only gets stretched, shrunk, or flipped:
$$Ax = \lambda x \quad (x \neq 0)$$
The scalar $\lambda$ (real or complex) is the corresponding **eigenvalue**.

> **Why $x \neq 0$?** Because $A \cdot 0 = \lambda \cdot 0$ holds trivially for *every* $\lambda$, so $0$ carries no directional information. Note: $\lambda = 0$ *is* allowed as an eigenvalue! ($\lambda = 0 \iff Ax = 0$ for some $x \neq 0 \iff A$ is singular).

### 2. Why Do They Exist? (Intuition)
1. **Decoupling $A^k$ (Dynamics & Markov Chains)**: Computing $A^{100} v$ directly is painful. If $v$ is an eigenvector, $A^{100} v = \lambda^{100} v$—matrix multiplication turns into simple scalar exponentiation!
2. **Principal Axes (DA & Physics)**: For a covariance matrix $\Sigma$, eigenvectors point along the **principal axes of variance** (uncorrelated directions), and eigenvalues measure the **amount of variance** along each axis.

```
General vector x:   A rotates AND stretches x   -->  Ax points in a new direction
Eigenvector v:      A ONLY scales v             -->  Av = lambda * v (same line!)
```

---

## C. Complete Conceptual Coverage

### 1. The Characteristic Equation & Spectrum
Rewrite $Ax = \lambda x$ as:
$$(A - \lambda I_n) x = 0$$
For a non-zero vector $x$ to exist in $\text{Null}(A - \lambda I_n)$, the matrix $(A - \lambda I_n)$ must be **singular**:
$$p(\lambda) = \det(A - \lambda I_n) = 0$$
This degree-$n$ polynomial $p(\lambda)$ is the **characteristic polynomial** of $A$, and its $n$ roots (counted with multiplicity in $\mathbb{C}$) are the **eigenvalues** (the **spectrum** of $A$).
- The set of all $x$ satisfying $(A - \lambda I_n)x = 0$ (including $0$) is the **eigenspace** $E_\lambda = \text{Null}(A - \lambda I_n)$.

### 2. Core Eigenvalue Properties (High-Yield for GATE)
Let $\lambda_1, \lambda_2, \dots, \lambda_n$ be the eigenvalues of $A \in \mathbb{R}^{n \times n}$:
1. **Trace**: $\sum_{i=1}^n \lambda_i = \text{tr}(A)$.
2. **Determinant**: $\prod_{i=1}^n \lambda_i = \det(A)$.
3. **Invertibility**: $A$ is invertible $\iff 0$ is **not** an eigenvalue of $A$.
4. **Transpose**: $A^T$ has the **exact same eigenvalues** as $A$ (since $\det(A^T - \lambda I) = \det((A - \lambda I)^T) = \det(A - \lambda I)$). *Caution: eigenvectors of $A^T$ are generally different from those of $A$!*
5. **Powers & Polynomials**: If $Ax = \lambda x$, then:
   - $A^k x = \lambda^k x$ (for any integer $k \ge 1$).
   - $A^{-1} x = \lambda^{-1} x$ (if $A$ is invertible).
   - For any polynomial $f(t) = c_0 + c_1 t + \dots + c_m t^m$, $f(A)x = f(\lambda)x$.
   - Specifically, eigenvalues of $A + cI$ are $\lambda_i + c$; eigenvalues of $cA$ are $c\lambda_i$.
6. **Adjugate**: Eigenvalues of $\text{adj}(A)$ (when $A$ is invertible) are $\frac{\det(A)}{\lambda_i}$.
7. **Triangular & Diagonal Matrices**: Eigenvalues are simply the **diagonal entries** $a_{11}, a_{22}, \dots, a_{nn}$.
8. **Product $AB$ vs. $BA$**: For $A \in \mathbb{R}^{m \times n}$ and $B \in \mathbb{R}^{n \times m}$, $AB$ and $BA$ have the **exact same non-zero eigenvalues** (with the same algebraic multiplicities); the larger matrix just has $|m - n|$ extra zero eigenvalues.

### 3. Algebraic vs. Geometric Multiplicity & Diagonalization
For each eigenvalue $\lambda$:
- **Algebraic Multiplicity ($\text{AM}(\lambda)$)**: Number of times $\lambda$ appears as a root of $\det(A - \lambda I) = 0$.
- **Geometric Multiplicity ($\text{GM}(\lambda)$)**: Dimension of the eigenspace $E_\lambda$:
  $$\text{GM}(\lambda) = \dim(\text{Null}(A - \lambda I_n)) = n - \text{rank}(A - \lambda I_n)$$
- **Fundamental Inequality**: Always **$1 \le \text{GM}(\lambda) \le \text{AM}(\lambda)$**.
- **Linear Independence of Eigenvectors**: Eigenvectors corresponding to **distinct** eigenvalues are always **linearly independent**.

**Diagonalization**:
$A \in \mathbb{R}^{n \times n}$ is **diagonalizable** if there exists an invertible matrix $P$ and diagonal matrix $D$ such that:
$$A = P D P^{-1} \iff A P = P D$$
where columns of $P$ are $n$ linearly independent eigenvectors of $A$ and diagonal entries of $D$ are the corresponding eigenvalues.
- **Necessary & Sufficient Condition**: $A$ is diagonalizable $\iff$ $\text{AM}(\lambda) = \text{GM}(\lambda)$ for **every** eigenvalue $\lambda$ (equivalently, sum of GMs equals $n$).
- **Sufficient (not necessary!) Condition**: If $A$ has $n$ **distinct** eigenvalues, it is *guaranteed* to be diagonalizable. (Converse is false: $I_n$ has repeated eigenvalue $1$ with $\text{AM}=\text{GM}=n$, and is already diagonal!).
- **Defective Matrix**: A matrix with $\text{GM}(\lambda) < \text{AM}(\lambda)$ for some $\lambda$ is *not* diagonalizable (e.g., $\begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$).

### 4. Similar Matrices
Two matrices $A, B$ are **similar** if $B = P^{-1} A P$ for some invertible $P$. Similar matrices represent the *same* linear transformation in different bases, so they share the exact same:
- Characteristic polynomial & eigenvalues (with same AM and GM),
- Determinant, Trace, and Rank.

### 5. Cayley–Hamilton Theorem
Every square matrix $A$ satisfies its own characteristic equation! If $p(\lambda) = \det(A - \lambda I) = (-1)^n (\lambda^n + c_{n-1}\lambda^{n-1} + \dots + c_1 \lambda + c_0)$, then:
$$A^n + c_{n-1} A^{n-1} + \dots + c_1 A + c_0 I_n = 0$$
- **Application 1 (Computing $A^{-1}$)**: If $c_0 \neq 0$, rearrange to $A(A^{n-1} + \dots + c_1 I) = -c_0 I$, giving $A^{-1}$ as a polynomial in $A$.
- **Application 2 (High Powers $A^k$)**: Express $A^k$ as a linear combination of $I, A, \dots, A^{n-1}$ by polynomial division.

### 6. Spectral Theorem & Special Matrices (GATE DA Core — `DA-LA-005`)
**Spectral Theorem for Real Symmetric Matrices ($A = A^T$)**:
1. **All eigenvalues of $A$ are real** ($\lambda_i \in \mathbb{R}$).
2. **Eigenvectors corresponding to distinct eigenvalues are orthogonal** ($v_i^T v_j = 0$ if $\lambda_i \neq \lambda_j$).
3. **$A$ is ALWAYS orthogonally diagonalizable**: There exists an **orthogonal matrix** $Q$ ($Q^T Q = I$) and real diagonal $\Lambda$ such that:
   $$A = Q \Lambda Q^T = \sum_{i=1}^n \lambda_i q_i q_i^T \quad (\text{Spectral Decomposition})$$

**Eigenvalues of Special Matrices**:
| Matrix Type | Defining Condition | Eigenvalues $\lambda$ |
| :--- | :--- | :--- |
| **Real Symmetric** | $A^T = A$ | Real ($\lambda \in \mathbb{R}$) |
| **Skew-Symmetric** | $A^T = -A$ | Purely imaginary or $0$ ($\text{Re}(\lambda) = 0$) |
| **Orthogonal** | $Q^T Q = I$ | $|\lambda| = 1$ (unit circle in $\mathbb{C}$) |
| **Idempotent / Projection** | $P^2 = P$ | $\lambda \in \{0, 1\}$ |
| **Involutory** | $A^2 = I$ | $\lambda \in \{+1, -1\}$ |
| **Nilpotent** | $A^k = 0$ | $\lambda = 0$ (all eigenvalues zero) |
| **Positive Definite (PD)** | $A=A^T, x^TAx > 0$ | $\lambda_i > 0$ (all strictly positive) |
| **Positive Semidefinite (PSD)** | $A=A^T, x^TAx \ge 0$ | $\lambda_i \ge 0$ (all non-negative) |

**Rayleigh Quotient (Optimization & PCA)**:
For a real symmetric matrix $A$ with eigenvalues $\lambda_{\min} = \lambda_n \le \dots \le \lambda_1 = \lambda_{\max}$:
$$\lambda_{\min} \le \frac{x^T A x}{x^T x} \le \lambda_{\max} \quad \forall x \neq 0$$
The maximum is achieved when $x = q_1$ (top eigenvector), and the minimum when $x = q_n$.

---

## D. Mathematical Treatment

### Derivation 1: Why $\text{tr}(A) = \sum \lambda_i$ and $\det(A) = \prod \lambda_i$
Write the characteristic polynomial in factored form:
$$p(\lambda) = \det(A - \lambda I_n) = (\lambda_1 - \lambda)(\lambda_2 - \lambda) \cdots (\lambda_n - \lambda)$$
1. Set $\lambda = 0$: $p(0) = \det(A) = \lambda_1 \lambda_2 \cdots \lambda_n = \prod_{i=1}^n \lambda_i$.
2. Compare the coefficient of $(-\lambda)^{n-1}$:
   - In the factored form, choosing $(-\lambda)$ from $(n-1)$ factors and $\lambda_i$ from the remaining factor gives $(-\lambda)^{n-1} (\lambda_1 + \lambda_2 + \dots + \lambda_n)$.
   - In $\det(A - \lambda I_n)$, only the main diagonal product $(a_{11} - \lambda)\cdots(a_{nn} - \lambda)$ can produce $(-\lambda)^{n-1}$ (any off-diagonal term misses at least two diagonal entries, so its degree in $\lambda$ is at most $n-2$). Its coefficient of $(-\lambda)^{n-1}$ is $(a_{11} + \dots + a_{nn}) = \text{tr}(A)$.
   Equating the two gives $\sum_{i=1}^n \lambda_i = \text{tr}(A)$.

### Derivation 2: Proof of the Spectral Properties of Real Symmetric Matrices ($A = A^T$)
1. **Real eigenvalues**: Let $Ax = \lambda x$ ($x \neq 0$, possibly complex). Take conjugate transpose: $x^* A^* = \bar{\lambda} x^*$. Since $A$ is real symmetric, $A^* = A^T = A$. Multiply on the right by $x$:
   $$x^* A x = \bar{\lambda} (x^* x)$$
   On the other hand, $x^* (Ax) = x^* (\lambda x) = \lambda (x^* x)$. Subtracting:
   $$(\lambda - \bar{\lambda}) \|x\|_2^2 = 0 \implies \lambda = \bar{\lambda} \implies \lambda \in \mathbb{R}$$
2. **Orthogonality for distinct eigenvalues**: Let $Ax_1 = \lambda_1 x_1$ and $Ax_2 = \lambda_2 x_2$ with $\lambda_1 \neq \lambda_2$.
   $$\lambda_1 (x_1^T x_2) = (Ax_1)^T x_2 = x_1^T A^T x_2 = x_1^T A x_2 = \lambda_2 (x_1^T x_2)$$
   Thus $(\lambda_1 - \lambda_2)(x_1^T x_2) = 0$. Since $\lambda_1 \neq \lambda_2$, we must have $x_1^T x_2 = 0$.

### Derivation 3: Eigenvalues of $AB$ and $BA$ (Non-Zero)
Suppose $\lambda \neq 0$ is an eigenvalue of $AB$, so $(AB)x = \lambda x$ for some $x \neq 0$.
Note that $Bx \neq 0$ (otherwise $ABx = 0 \neq \lambda x$). Left-multiply by $B$:
$$B(ABx) = B(\lambda x) \implies (BA)(Bx) = \lambda (Bx)$$
Hence $y = Bx \neq 0$ is an eigenvector of $BA$ with the **same** eigenvalue $\lambda$!

---

## E. Worked Examples

### Example 1 (Beginner): Finding Eigenvalues & Eigenvectors of a $2 \times 2$ Matrix
Find the eigenvalues and eigenvectors of $A = \begin{bmatrix} 4 & 2 \\ 1 & 3 \end{bmatrix}$.

**Solution:**
1. Characteristic equation $\det(A - \lambda I) = 0$:
   $$(4 - \lambda)(3 - \lambda) - 2 = \lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2) = 0$$
   Eigenvalues: $\lambda_1 = 5$, $\lambda_2 = 2$. (Check: $\text{tr}(A) = 7 = 5+2$, $\det(A) = 10 = 5 \times 2$).
2. For $\lambda_1 = 5$: Solve $(A - 5I)x = 0$:
   $$\begin{bmatrix} -1 & 2 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = 0 \implies x_1 = 2x_2 \implies v_1 = \begin{bmatrix} 2 \\ 1 \end{bmatrix}$$
3. For $\lambda_2 = 2$: Solve $(A - 2I)x = 0$:
   $$\begin{bmatrix} 2 & 2 \\ 1 & 1 \end{bmatrix} \begin{bmatrix} x_1 \\ x_2 \end{bmatrix} = 0 \implies x_1 = -x_2 \implies v_2 = \begin{bmatrix} -1 \\ 1 \end{bmatrix}$$

### Example 2 (Intermediate): Defective (Non-Diagonalizable) Matrix
Check if $A = \begin{bmatrix} 5 & 1 \\ 0 & 5 \end{bmatrix}$ is diagonalizable.

**Solution:**
- Characteristic equation: $(5 - \lambda)^2 = 0 \implies \lambda = 5$ with $\text{AM}(5) = 2$.
- Find $\text{GM}(5)$: $A - 5I = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, which has $\text{rank}(A - 5I) = 1$.
- $\text{GM}(5) = n - \text{rank}(A - 5I) = 2 - 1 = 1 < 2 = \text{AM}(5)$.
- Since $\text{GM}(5) \neq \text{AM}(5)$, $A$ is **not diagonalizable**! (Only 1 linearly independent eigenvector $[1, 0]^T$).

### Example 3 (GATE-Level — CS): Cayley–Hamilton Theorem for $A^3$ and $A^{-1}$
Let $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Use Cayley–Hamilton to compute $A^3$ and $A^{-1}$.

**Solution:**
1. Characteristic polynomial: $\det(A - \lambda I) = (2-\lambda)^2 - 1 = \lambda^2 - 4\lambda + 3 = 0$.
2. By Cayley–Hamilton: $A^2 - 4A + 3I = 0 \implies A^2 = 4A - 3I$.
3. For $A^3$: Multiply by $A$:
   $$A^3 = 4A^2 - 3A = 4(4A - 3I) - 3A = 13A - 12I = \begin{bmatrix} 26-12 & 13 \\ 13 & 26-12 \end{bmatrix} = \begin{bmatrix} 14 & 13 \\ 13 & 14 \end{bmatrix}$$
4. For $A^{-1}$: From $A^2 - 4A + 3I = 0 \implies A(4I - A) = 3I \implies A^{-1} = \frac{1}{3}(4I - A) = \frac{1}{3}\begin{bmatrix} 2 & -1 \\ -1 & 2 \end{bmatrix}$.

### Example 4 (GATE-Level — DA): Orthogonal Diagonalization ($A = Q\Lambda Q^T$)
Orthogonally diagonalize $A = \begin{bmatrix} 2 & 1 & 1 \\ 1 & 2 & 1 \\ 1 & 1 & 2 \end{bmatrix}$.

**Solution:**
Notice $A = I_3 + \mathbf{1}\mathbf{1}^T$.
- The rank-1 matrix $\mathbf{1}\mathbf{1}^T$ has eigenvalues $3, 0, 0$ (since $\text{tr}(\mathbf{1}\mathbf{1}^T) = 3$).
- Adding $I_3$ shifts all eigenvalues by $+1$: $\lambda_1 = 4$, $\lambda_2 = \lambda_3 = 1$.
- Eigenvector for $\lambda_1 = 4$: $v_1 = [1, 1, 1]^T \implies q_1 = \frac{1}{\sqrt{3}}[1, 1, 1]^T$.
- Eigenspace for $\lambda = 1$: $(A - I)x = \mathbf{1}\mathbf{1}^T x = 0 \implies x_1 + x_2 + x_3 = 0$.
  Pick two orthogonal vectors in this plane (using Gram–Schmidt):
  $v_2 = [-1, 1, 0]^T \implies q_2 = \frac{1}{\sqrt{2}}[-1, 1, 0]^T$.
  $v_3 = [-1, -1, 2]^T$ (orthogonal to both $v_1$ and $v_2$!) $\implies q_3 = \frac{1}{\sqrt{6}}[-1, -1, 2]^T$.
Thus $A = Q \Lambda Q^T$ with $Q = [q_1\; q_2\; q_3]$ and $\Lambda = \text{diag}(4, 1, 1)$.

---

## F. GATE Problem-Solving Strategies

1. **Row-Sum / Column-Sum Trick**: If every row of $A$ sums to $s$, then $\mathbf{1} = [1, 1, \dots, 1]^T$ is an eigenvector with eigenvalue $s$ (because $A\mathbf{1} = s\mathbf{1}$)! (Same for columns: if every column sums to $s$, $s$ is an eigenvalue of $A^T$, hence of $A$! Crucial for Markov matrices where $s = 1$).
2. **Rank-1 Matrix $u v^T$**: Always has $(n-1)$ eigenvalues equal to $0$, and **one** eigenvalue equal to $\text{tr}(uv^T) = v^T u$. (For $A = cI + uv^T$, eigenvalues are $c + v^T u$ once, and $c$ repeated $n-1$ times!).
3. **Trace + Det Check for $2 \times 2$ / $3 \times 3$**: In MCQs, instead of solving the cubic characteristic equation, test options against $\sum \lambda_i = \text{tr}(A)$ and $\prod \lambda_i = \det(A)$—eliminates 3 out of 4 options in 10 seconds!
4. **Polynomial of $A$**: If $\lambda$ is an eigenvalue of $A$, then $f(\lambda)$ is an eigenvalue of $f(A)$. Don't compute $A^3 + 2A + I$ explicitly if only its eigenvalues/determinant/trace are asked!

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Let $u = [2, -1, 3]^T$ and $v = [1, 2, -1]^T$, and define $A = u v^T$. What are the eigenvalues of $A$?
(A) $0, 0, 0$
(B) $-3, 0, 0$
(C) $3, 0, 0$
(D) $-3, 1, 1$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (B) $-3, 0, 0$**

Since $A = uv^T$ has rank $1$, at least $3 - 1 = 2$ eigenvalues are $0$. The third eigenvalue equals $\text{tr}(A) = v^T u = 1(2) + 2(-1) + (-1)(3) = 2 - 2 - 3 = -3$.
- **Why (A) is wrong**: $v^T u = -3 \neq 0$.
- **Why (C) is wrong**: Sign error in dot product.
- **Why (D) is wrong**: Rank-1 $3 \times 3$ matrix cannot have 3 non-zero eigenvalues.
</details>

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $A \in \mathbb{R}^{3 \times 3}$ have eigenvalues $1, -2, 3$. Which of the following statements are TRUE?
(A) $A$ is diagonalizable over $\mathbb{R}$
(B) $\det(A^2 + 2A) = 0$
(C) $\text{tr}(A^{-1}) = 5/6$
(D) $A^T$ has the same eigenvectors as $A$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answers: (A), (B), (C)**

- **(A) True**: $3$ distinct real eigenvalues $\implies$ guaranteed diagonalizable over $\mathbb{R}$.
- **(B) True**: Eigenvalues of $f(A) = A^2 + 2A$ are $f(1)=3$, $f(-2)=4-4=0$, $f(3)=15$. Since $0$ is an eigenvalue, $\det(A^2+2A) = 0$.
- **(C) True**: Eigenvalues of $A^{-1}$ are $1, -1/2, 1/3$. Sum $= 1 - 1/2 + 1/3 = 5/6$.
- **(D) False**: $A^T$ has the same *eigenvalues*, not necessarily the same *eigenvectors* (unless $A$ is normal/symmetric).
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $A = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 3 & 0 \\ 2 & 0 & 1 \end{bmatrix}$. What is the **maximum** value of $\frac{x^T A x}{x^T x}$ over all non-zero $x \in \mathbb{R}^3$?

<details>
<summary>Solution</summary>

**Correct Answer: $3$**

$A$ is real symmetric, so by the Rayleigh quotient, the maximum equals $\lambda_{\max}(A)$.
Find eigenvalues:
$$\det(A - \lambda I) = (3 - \lambda)\left[(1-\lambda)^2 - 4\right] = (3 - \lambda)(\lambda - 3)(\lambda + 1) = 0$$
Eigenvalues are $3, 3, -1$. Thus $\lambda_{\max} = 3$.
</details>

### Q4. [ORIGINAL PRACTICE — MCQ, 2 Marks]
For a $3 \times 3$ matrix $A$, the eigenvalues are $2, 2, 5$. Which of the following is DEFINITELY FALSE?
(A) $A$ is diagonalizable
(B) $\text{rank}(A - 2I) = 1$
(C) $\text{rank}(A - 2I) = 2$
(D) $\text{rank}(A - 2I) = 0$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (D)**

For $\lambda = 2$, $\text{AM}(2) = 2$, so $1 \le \text{GM}(2) \le 2$. Since $\text{GM}(2) = 3 - \text{rank}(A - 2I)$, we have $1 \le \text{rank}(A - 2I) \le 2$.
- If $\text{rank}(A - 2I) = 0$, then $A - 2I = 0 \implies A = 2I$, whose eigenvalues would be $2, 2, 2$ (not $2, 2, 5$)! Thus (D) is definitely false.
- (B) holds if $A$ is diagonalizable ($\text{GM}=2$); (C) holds if $A$ is defective ($\text{GM}=1$).
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q12` | CS 2024 | MCQ (1M) | Product of Eigenvalues (Determinant) | `B` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q41` | CS 2025 | MCQ (2M) | Eigenvalues of Matrix Power A^13 | `D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q13` | CS 2026 | MCQ (1M) | Maximum Algebraic Multiplicity of an Eigenvalue | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q13` | DA 2025 | MCQ (1M) | Row-Stochastic Matrix Eigenvalues & Nullspace | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q28` | DA 2025 | MSQ (1M) | Rank-1 Update Matrix I + xx^T Eigenvalues & Invertibility | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q37` | DA 2025 | MCQ (2M) | Rank of Matrix Satisfying A^3 = A | `D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q50` | DA 2025 | MSQ (2M) | SVD & Eigenvalues of Sum of Outer Products | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q60` | DA 2025 | NAT (2M) | PCA Variance Explained & Covariance Eigenvalues | `100 to 100` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q11` | DA 2026 | MCQ (1M) | Orthogonality of Principal Components in PCA | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q21` | DA 2026 | MCQ (1M) | 2D Rotation Matrix Powers | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q46` | DA 2026 | MCQ (2M) | Eigenvalues & Trace of 3D Rotation Matrix | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q65` | DA 2026 | NAT (2M) | Rayleigh Quotient Maximization for Projection Matrix | `1 to 1` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Eigenvalue Equation**: $Ax = \lambda x \; (x \neq 0) \iff \det(A - \lambda I) = 0$.
- **Invariants**: $\sum \lambda_i = \text{tr}(A)$, $\prod \lambda_i = \det(A)$.
- **Transformations**: $f(A) \implies f(\lambda_i)$; $A^{-1} \implies 1/\lambda_i$; $A^T \implies \lambda_i$ (same).
- **Diagonalization**: $A = PDP^{-1} \iff \text{AM}(\lambda) = \text{GM}(\lambda) = n - \text{rank}(A-\lambda I)$ for all $\lambda$.
- **Cayley–Hamilton**: $A$ satisfies $p(A) = 0$.
- **Spectral Theorem (DA)**: Symmetric $A = A^T \implies \lambda_i \in \mathbb{R}$, orthogonal eigenvectors, $A = Q \Lambda Q^T$.
- **Rayleigh Quotient**: $\lambda_{\min} \le \frac{x^T A x}{x^T x} \le \lambda_{\max}$.

### Quick Recall Questions
1. *If $A$ has $\text{AM}(3) = 2$ and $\text{rank}(A - 3I) = 2$ for $n=3$, is $A$ diagonalizable?* **No!** $\text{GM}(3) = 3 - 2 = 1 < 2$.
2. *What are the eigenvalues of an orthogonal matrix?* Complex/real numbers with **$|\lambda| = 1$**.
3. *Do $AB$ and $BA$ have the same eigenvalues if $A$ is $2 \times 5$ and $B$ is $5 \times 2$?* Same **non-zero** eigenvalues; $BA$ ($5 \times 5$) has at least $3$ extra zeros.

---

## J. Mastery Test (15 Minutes | Max Marks: 8)
*Marking: +1 for 1-mark Qs, +2 for 2-mark Qs; $-1/3$ (1-mark MCQ) or $-2/3$ (2-mark MCQ) negative marking; 0 for MSQ/NAT. Mastery target: $\ge 6.5 / 8$ without notes.*

1. **[1 Mark, NAT]** A $3 \times 3$ matrix $A$ has eigenvalues $1, 2, -3$. What is $\text{tr}(A^2)$?
2. **[1 Mark, MCQ]** If every row of a $4 \times 4$ matrix $A$ sums to $5$, which of the following MUST be an eigenvalue of $A$?
   (A) $0$  (B) $4$  (C) $5$  (D) $20$
3. **[2 Marks, MCQ]** Let $A$ be a $3 \times 3$ matrix satisfying $A^2 - 5A + 6I = 0$, and suppose $A$ is neither $2I$ nor $3I$. Which of the following CANNOT be the eigenvalues of $A$?
   (A) $2, 2, 3$  (B) $2, 3, 3$  (C) $2, 2, 2$  (D) All of (A), (B), (C) are possible
4. **[2 Marks, MSQ]** Let $A \in \mathbb{R}^{n \times n}$ be real symmetric with all eigenvalues $\lambda_i > 0$. Which statements MUST hold?
   (A) $A$ is invertible  (B) $A$ is positive definite  (C) $A^{-1}$ is also positive definite  (D) $\det(A) > 0$
5. **[2 Marks, NAT]** Let $A = \begin{bmatrix} 3 & 1 \\ 1 & 3 \end{bmatrix}$. Using Cayley–Hamilton or diagonalization, find the $(1,1)$ entry of $A^4$.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **$14$**: Eigenvalues of $A^2$ are $1^2, 2^2, (-3)^2 = 1, 4, 9$. $\text{tr}(A^2) = 1 + 4 + 9 = 14$.
2. **(C) $5$**: $A\mathbf{1} = 5\mathbf{1}$, so $5$ is an eigenvalue with eigenvector $[1,1,1,1]^T$.
3. **(C) $2, 2, 2$**: Since $A^2 - 5A + 6I = (A-2I)(A-3I) = 0$, the minimal polynomial has distinct roots $2, 3$, so $A$ is **diagonalizable**! If all eigenvalues were $2, 2, 2$, then $A = P(2I)P^{-1} = 2I$, contradicting $A \neq 2I$!
4. **(A), (B), (C), (D)**: All four are true! $\lambda_i > 0 \implies \det(A) = \prod \lambda_i > 0$ (invertible & PD); eigenvalues of $A^{-1}$ are $1/\lambda_i > 0$ (also symmetric PD).
5. **$136$**: Eigenvalues of $A$ are $4$ and $2$ with orthogonal eigenvectors $\frac{1}{\sqrt{2}}[1,1]^T$ and $\frac{1}{\sqrt{2}}[1,-1]^T$. So $A^4 = \frac{1}{2} (4^4 \begin{bmatrix}1&1\\1&1\end{bmatrix} + 2^4 \begin{bmatrix}1&-1\\-1&1\end{bmatrix})$. The $(1,1)$ entry is $\frac{1}{2}(256 + 16) = \frac{272}{2} = 136$.
</details>

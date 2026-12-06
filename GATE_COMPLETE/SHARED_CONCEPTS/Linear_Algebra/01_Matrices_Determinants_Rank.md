# Matrices, Determinants, Rank & Special Matrices (with Quadratic Forms)

- **Syllabus IDs**: `CS-EM-LA-001`, `DA-LA-002`
- **Paper(s)**: Shared (`CS` + `DA`)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-004` (MIT 18.06 Linear Algebra, Gilbert Strang), `SRC-015` (Pattern Recognition and Machine Learning, Bishop)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
- **GATE CS (`CS-EM-LA-001`)**: *"Matrices, determinants, system of linear equations, eigenvalues and eigenvectors, LU decomposition."*
- **GATE DA (`DA-LA-002`)**: *"matrices, projection matrix, orthogonal matrix, idempotent matrix, partition matrix and their properties, quadratic forms"* (alongside `DA-LA-004`: *"determinant, rank, nullity, projections"*).

### Prerequisites
- Basic high-school algebra, simultaneous equations, and sigma ($\sum$) notation.
- For **DA** students: [01_Vector_Spaces_and_Subspaces.md](../../GATE_DA/Linear_Algebra/01_Vector_Spaces_and_Subspaces.md) (`DA-LA-001` — linear independence, subspaces, basis, dimension).

### Related CS vs. DA Topics & Depth Distinction
| Aspect | GATE CS (`CS-EM-LA-001`) | GATE DA (`DA-LA-002`) |
| :--- | :--- | :--- |
| **Core Focus** | Matrix algebra, determinant properties, cofactor/adjugate inverse, rank via row echelon form, rank inequalities. | All CS core topics **plus** geometric/statistical matrices: orthogonal, projection, idempotent, and partitioned (block) matrices, plus quadratic forms & definiteness. |
| **Typical Question Style** | Algebraic manipulation of $\det(A)$, $\text{rank}(AB)$, parameter $k$ for singularity/rank drop, inverse properties. | Identifying properties of $P = A(A^TA)^{-1}A^T$, checking positive definiteness of $x^TAx$, Schur complement of block matrices, trace/rank of idempotent matrices. |
| **Downstream Links** | [02_Systems_of_Linear_Equations.md](./02_Systems_of_Linear_Equations.md), [03_Eigenvalues_and_Eigenvectors.md](./03_Eigenvalues_and_Eigenvectors.md), Graph adjacency matrices. | Linear regression (projection matrix $H$), PCA & covariance matrices (PSD quadratic forms), Gaussian distributions ($\Sigma^{-1}$). |

---

## B. Fundamentals

### 1. What is a Matrix and Why Does It Exist?
A **matrix** $A \in \mathbb{R}^{m \times n}$ is a rectangular array of numbers arranged in $m$ rows and $n$ columns:
$$A = [a_{ij}]_{m \times n} = \begin{bmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{bmatrix}$$
where $a_{ij}$ denotes the entry in the $i$-th row and $j$-th column.

**Why does it exist?**
1. **Compact representation of linear systems**: A system of $m$ linear equations in $n$ unknowns becomes a single equation $Ax = b$.
2. **Linear transformations**: Every matrix $A \in \mathbb{R}^{m \times n}$ represents a linear map $T: \mathbb{R}^n \to \mathbb{R}^m$ defined by $T(x) = Ax$. Matrix multiplication $AB$ corresponds to **composition** of linear maps $T_A(T_B(x))$.
3. **Data tables (DA)**: In Data Science, $X \in \mathbb{R}^{n \times d}$ stores $n$ data points (rows) with $d$ features (columns).

### 2. Fundamental Intuition: Matrix Multiplication Two Ways
Suppose $A \in \mathbb{R}^{m \times p}$ and $B \in \mathbb{R}^{p \times n}$. Their product $C = AB \in \mathbb{R}^{m \times n}$ is defined only when the **inner dimensions match** ($p = p$).
- **Entrywise (Dot-Product) View**: $c_{ij} = \sum_{k=1}^p a_{ik} b_{kj} = (\text{row } i \text{ of } A) \cdot (\text{col } j \text{ of } B)$.
- **Column-Space View (Crucial for Linear Algebra)**: Every column of $Ax$ is a **linear combination of the columns of $A$** weighted by the entries of $x$:
  $$Ax = x_1 a_{\cdot,1} + x_2 a_{\cdot,2} + \cdots + x_n a_{\cdot,n}$$

### 3. Intuition Behind Determinant and Rank
- **Determinant ($\det(A)$)**: Defined *only* for square matrices ($n \times n$). Geometrically, $|\det(A)|$ is the **volume scaling factor** of the linear transformation $x \mapsto Ax$. In $\mathbb{R}^2$, it is the area of the parallelogram formed by the columns of $A$; in $\mathbb{R}^3$, the volume of the parallelepiped. If $\det(A) = 0$, the transformation **squashes** space into a lower dimension (zero volume), so information is lost and $A$ cannot be inverted!
- **Rank ($\text{rank}(A)$)**: The true "effective dimension" of the matrix—the maximum number of linearly independent rows (or columns). If a $3 \times 3$ matrix has rank $2$, its transformation squashes 3D space onto a 2D plane.

```
3D Space (R^3)  --[ A (det != 0, rank = 3) ]-->  3D Parallelepiped (Invertible)
3D Space (R^3)  --[ A (det = 0,  rank = 2) ]-->  2D Plane (Squashed! Non-invertible)
3D Space (R^3)  --[ A (det = 0,  rank = 1) ]-->  1D Line
```

---

## C. Complete Conceptual Coverage

### 1. Basic Matrix Types & Operations
- **Transpose ($A^T$)**: $(A^T)_{ij} = a_{ji}$. Key rules: $(A^T)^T = A$, $(A+B)^T = A^T + B^T$, $(AB)^T = B^T A^T$ (order reverses!).
- **Conjugate Transpose ($A^*$ or $A^H$)**: For complex matrices, $A^* = (\bar{A})^T$. $(AB)^* = B^* A^*$.
- **Trace ($\text{tr}(A)$)**: For square $n \times n$ matrix $A$, $\text{tr}(A) = \sum_{i=1}^n a_{ii}$.
  - Linearity: $\text{tr}(\alpha A + \beta B) = \alpha\,\text{tr}(A) + \beta\,\text{tr}(B)$.
  - **Cyclic invariance**: $\text{tr}(AB) = \text{tr}(BA)$ (whenever both $AB$ and $BA$ are square, even if $A$ is $m \times n$ and $B$ is $n \times m$). More generally, $\text{tr}(ABC) = \text{tr}(BCA) = \text{tr}(CAB)$, **but** $\text{tr}(ABC) \neq \text{tr}(ACB)$ in general!
- **Symmetric & Skew-Symmetric**:
  - **Symmetric**: $A^T = A$ ($a_{ij} = a_{ji}$). Complex analogue: **Hermitian** ($A^* = A$).
  - **Skew-Symmetric**: $A^T = -A$ ($a_{ij} = -a_{ji} \implies a_{ii} = 0$ on the main diagonal). Complex analogue: **Skew-Hermitian** ($A^* = -A$).
  - **Unique Decomposition**: Every square matrix $A$ can be uniquely written as $A = \underbrace{\frac{A + A^T}{2}}_{\text{Symmetric}} + \underbrace{\frac{A - A^T}{2}}_{\text{Skew-Symmetric}}$.
- **Triangular & Diagonal**: Upper triangular ($a_{ij}=0$ for $i>j$), Lower triangular ($a_{ij}=0$ for $i<j$), Diagonal ($a_{ij}=0$ for $i\neq j$). Product of two upper (or lower) triangular matrices is upper (or lower) triangular.
- **Nilpotent**: $A^k = 0$ for some integer $k \ge 1$. (All eigenvalues are $0$, $\text{tr}(A) = 0$, $\det(A) = 0$).
- **Involutory**: $A^2 = I$ (hence $A^{-1} = A$, $\det(A) = \pm 1$).

### 2. Determinants: Properties & Rules
For $A, B \in \mathbb{R}^{n \times n}$:
1. $\det(I_n) = 1$, $\det(A^T) = \det(A)$.
2. **Multiplicativity**: $\det(AB) = \det(A)\det(B)$. (Warning: $\det(A+B) \neq \det(A)+\det(B)$ in general!)
3. **Scalar multiple**: $\det(cA) = c^n \det(A)$ (each of the $n$ rows is scaled by $c$).
4. **Inverse**: $A$ is invertible $\iff \det(A) \neq 0$, and $\det(A^{-1}) = \frac{1}{\det(A)}$.
5. **Triangular/Diagonal**: $\det(A) = \prod_{i=1}^n a_{ii}$ (product of diagonal entries).
6. **Row/Column Operations**:
   - Swapping two rows multiplies $\det$ by $-1$.
   - Multiplying one row by $c$ multiplies $\det$ by $c$.
   - Adding $c \times (\text{row } i)$ to $(\text{row } j)$ ($i \neq j$) leaves $\det$ **unchanged**!
7. **Zero determinant triggers**: A row/column of all zeros, two identical rows/columns, or two proportional rows/columns.
8. **Skew-symmetric of odd order**: If $A^T = -A$ and $n$ is odd, $\det(A) = \det(A^T) = \det(-A) = (-1)^n \det(A) = -\det(A) \implies \det(A) = 0$.

### 3. Matrix Inverse ($A^{-1}$)
- $A \in \mathbb{R}^{n \times n}$ is **invertible (non-singular)** iff there exists $A^{-1}$ with $AA^{-1} = A^{-1}A = I_n$.
- **Uniqueness**: If an inverse exists, it is unique.
- **Product rule**: $(AB)^{-1} = B^{-1} A^{-1}$ (socks-and-shoes rule).
- **Transpose rule**: $(A^T)^{-1} = (A^{-1})^T$.
- **Adjugate formula**: $A^{-1} = \frac{1}{\det(A)} \text{adj}(A)$, where $\text{adj}(A) = C^T$ (transpose of the cofactor matrix). Also $A \cdot \text{adj}(A) = \det(A) I_n$.
  - Useful identity: $\det(\text{adj}(A)) = (\det A)^{n-1}$ (for $n \ge 2$).

### 4. Rank of a Matrix
- **Definition**: $\text{rank}(A) = \dim(\text{RowSpace}(A)) = \dim(\text{ColSpace}(A))$.
- **Key Bounds & Equalities**:
  - $0 \le \text{rank}(A) \le \min(m, n)$ for $A \in \mathbb{R}^{m \times n}$.
  - $\text{rank}(A) = 0 \iff A = 0$.
  - $\text{rank}(A^T) = \text{rank}(A)$.
  - $\text{rank}(A^T A) = \text{rank}(AA^T) = \text{rank}(A)$ (crucial for normal equations in DA!).
  - Elementary row/column operations **preserve rank**.
  - Multiplication by an invertible matrix **preserves rank**: if $P, Q$ are invertible, $\text{rank}(PAQ) = \text{rank}(A)$.
- **Rank Inequalities (High-Yield for GATE)**:
  1. **Sum**: $\text{rank}(A + B) \le \text{rank}(A) + \text{rank}(B)$.
  2. **Product**: $\text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B))$.
  3. **Sylvester's Rank Inequality**: For $A \in \mathbb{R}^{m \times p}$ and $B \in \mathbb{R}^{p \times n}$,
     $$\text{rank}(A) + \text{rank}(B) - p \le \text{rank}(AB)$$
  4. **Outer Product**: Any rank-1 matrix can be written as $u v^T$ for nonzero $u \in \mathbb{R}^m, v \in \mathbb{R}^n$.

---

### 5. Special Matrices (GATE DA Core — `DA-LA-002`)

#### (a) Orthogonal Matrix ($Q$)
- **Definition**: A square matrix $Q \in \mathbb{R}^{n \times n}$ whose columns (and rows) are **orthonormal** unit vectors:
  $$Q^T Q = Q Q^T = I_n \iff Q^{-1} = Q^T$$
- **Properties**:
  1. **Norm preservation**: $\|Qx\|_2 = \sqrt{(Qx)^T(Qx)} = \sqrt{x^T Q^T Q x} = \sqrt{x^T x} = \|x\|_2$.
  2. **Inner product & angle preservation**: $(Qx)^T(Qy) = x^T y$.
  3. **Determinant**: $\det(Q^T Q) = (\det Q)^2 = 1 \implies \det(Q) = \pm 1$.
     - $\det(Q) = +1$: Pure rotation (proper orthogonal).
     - $\det(Q) = -1$: Reflection / improper orthogonal.
  4. **Closure**: If $Q_1, Q_2$ are orthogonal, $Q_1 Q_2$ and $Q_1^{-1} = Q_1^T$ are orthogonal.
  5. **Eigenvalues**: Every eigenvalue $\lambda$ of $Q$ satisfies $|\lambda| = 1$ (complex eigenvalues occur in conjugate pairs on the unit circle).

#### (b) Idempotent Matrix ($A$)
- **Definition**: A square matrix $A \in \mathbb{R}^{n \times n}$ such that:
  $$A^2 = A$$
- **Properties**:
  1. $A^k = A$ for all integers $k \ge 1$.
  2. **Eigenvalues**: If $Ax = \lambda x$ ($x \neq 0$), then $A^2 x = \lambda^2 x = \lambda x \implies \lambda(\lambda - 1) = 0 \implies \lambda \in \{0, 1\}$.
  3. **Trace equals Rank**: Since $A$ is always diagonalizable (minimal polynomial divides $\lambda(\lambda-1)$, which has distinct roots), $\text{rank}(A) = \text{number of } 1\text{'s} = \text{tr}(A)$!
  4. **Complement**: If $A$ is idempotent, then $I - A$ is also idempotent, and $A(I - A) = (I - A)A = 0$.
  5. **Determinant**: $\det(A) \in \{0, 1\}$. The *only* invertible idempotent matrix is $I_n$.

#### (c) Projection Matrix ($P$)
- **General (Oblique) Projection**: Any idempotent matrix $P^2 = P$. It projects vectors onto $\text{Col}(P)$ along $\text{Null}(P)$.
- **Orthogonal Projection Matrix** (most common in DA/ML): $P$ is **both symmetric and idempotent**:
  $$P^2 = P \quad \text{and} \quad P^T = P$$
- **Projection onto $\text{Col}(A)$** (where $A \in \mathbb{R}^{m \times n}$ has full column rank $n$):
  $$P = A(A^T A)^{-1} A^T$$
  - Special case (projection onto a single unit vector $u$, $\|u\|_2 = 1$): $P = u u^T$.
  - Special case (projection onto a non-unit vector $a \neq 0$): $P = \frac{a a^T}{a^T a}$.
  - **Residual projector**: $I - P$ is the orthogonal projection onto $\text{Col}(A)^\perp = \text{Null}(A^T)$.
  - **Rank**: $\text{rank}(P) = \text{tr}(P) = n$ (dimension of the subspace being projected onto).

#### (d) Partition (Block) Matrices & Schur Complement
A matrix $M$ can be partitioned into submatrices (blocks):
$$M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$$
where $A$ is $p \times p$, $B$ is $p \times q$, $C$ is $q \times p$, $D$ is $q \times q$.
- **Block Multiplication**: Mirrors standard matrix multiplication if inner block dimensions match:
  $$\begin{bmatrix} A & B \\ C & D \end{bmatrix} \begin{bmatrix} E & F \\ G & H \end{bmatrix} = \begin{bmatrix} AE + BG & AF + BH \\ CE + DG & CF + DH \end{bmatrix}$$
- **Block Transpose**: $M^T = \begin{bmatrix} A^T & C^T \\ B^T & D^T \end{bmatrix}$ (transpose *each block* AND *transpose the block grid*!).
- **Block Triangular Determinant**: If $B = 0$ or $C = 0$ (block triangular), $\det(M) = \det(A)\det(D)$.
- **Schur Complement**: If $A$ is invertible, the **Schur complement of $A$ in $M$** is $S = D - C A^{-1} B$.

### 6. Quadratic Forms & Definiteness (`DA-LA-002`)
A **quadratic form** in $x = [x_1, \dots, x_n]^T \in \mathbb{R}^n$ is a homogeneous degree-2 polynomial:
$$q(x) = x^T A x = \sum_{i=1}^n \sum_{j=1}^n a_{ij} x_i x_j$$
- **Symmetrization**: Since $x^T A x$ is a scalar, $x^T A x = (x^T A x)^T = x^T A^T x$. Therefore:
  $$x^T A x = x^T \left(\frac{A + A^T}{2}\right) x$$
  **Always replace $A$ by its symmetric part $A_{\text{sym}} = \frac{A + A^T}{2}$** before testing definiteness!
- **Classification of Symmetric $A$**:
  1. **Positive Definite (PD)**: $x^T A x > 0$ for all $x \neq 0$. ($\iff$ all eigenvalues $\lambda_i > 0$).
  2. **Positive Semidefinite (PSD)**: $x^T A x \ge 0$ for all $x$. ($\iff$ all $\lambda_i \ge 0$).
  3. **Negative Definite (ND)**: $x^T A x < 0$ for all $x \neq 0$. ($\iff$ all $\lambda_i < 0$).
  4. **Negative Semidefinite (NSD)**: $x^T A x \le 0$ for all $x$. ($\iff$ all $\lambda_i \le 0$).
  5. **Indefinite**: Takes both strictly positive and strictly negative values ($\iff$ has both $\lambda_i > 0$ and $\lambda_j < 0$).

---

## D. Mathematical Treatment (Derivations from First Principles)

### Derivation 1: Block Matrix Determinant via Schur Complement
Let $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ with $A$ invertible ($p \times p$). We perform block Gaussian elimination to eliminate $C$ below $A$. Multiply $M$ on the left by $\begin{bmatrix} I_p & 0 \\ -C A^{-1} & I_q \end{bmatrix}$:
$$\begin{bmatrix} I_p & 0 \\ -C A^{-1} & I_q \end{bmatrix} \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \begin{bmatrix} A & B \\ -CA^{-1}A + C & -CA^{-1}B + D \end{bmatrix} = \begin{bmatrix} A & B \\ 0 & D - CA^{-1}B \end{bmatrix}$$
Take determinants of both sides. The left factor is lower unit-triangular, so its determinant is $1$. The RHS is block upper-triangular, so its determinant is the product of its diagonal block determinants:
$$\det(M) = \det(A) \det(D - C A^{-1} B)$$
- **Condition**: Requires $A$ to be invertible. (Symmetrically, if $D$ is invertible, $\det(M) = \det(D)\det(A - B D^{-1} C)$.)
- **Special Case ($A, B, C, D$ all $n \times n$ and $AC = CA$)**: If $A$ and $C$ commute, $\det(M) = \det(AD - CB)$. (Beware: if $AC \neq CA$, this formula is FALSE!)

### Derivation 2: Orthogonal Projection Matrix $P = A(A^TA)^{-1}A^T$
Suppose we want to project a vector $b \in \mathbb{R}^m$ orthogonally onto the column space $\text{Col}(A)$ of $A \in \mathbb{R}^{m \times n}$ (assuming $A$ has full column rank $n$, so $A^T A$ is invertible).
1. Any vector in $\text{Col}(A)$ has the form $p = A\hat{x}$ for some $\hat{x} \in \mathbb{R}^n$.
2. For $p$ to be the **orthogonal** projection of $b$, the error (residual) vector $e = b - A\hat{x}$ must be orthogonal to **every** column of $A$:
   $$a_j^T (b - A\hat{x}) = 0 \quad \forall j = 1,\dots,n \iff A^T(b - A\hat{x}) = 0$$
3. Rearranging gives the **Normal Equations**:
   $$A^T A \hat{x} = A^T b \implies \hat{x} = (A^T A)^{-1} A^T b$$
4. Therefore, the projected vector is:
   $$p = A\hat{x} = \underbrace{A(A^T A)^{-1} A^T}_{P} b$$
5. **Verification of properties**:
   - $P^T = (A(A^TA)^{-1}A^T)^T = A ((A^TA)^{-1})^T A^T = A(A^TA)^{-1}A^T = P$ (symmetric).
   - $P^2 = A(A^TA)^{-1}(A^TA)(A^TA)^{-1}A^T = A(A^TA)^{-1}A^T = P$ (idempotent).
   - $\text{tr}(P) = \text{tr}(A(A^TA)^{-1}A^T) = \text{tr}((A^TA)^{-1}A^TA) = \text{tr}(I_n) = n$ (by cyclic invariance of trace).

### Derivation 3: Sylvester's Criterion for Positive Definiteness
For a symmetric matrix $A \in \mathbb{R}^{n \times n}$, define the **$k$-th leading principal minor** $\Delta_k = \det(A_{1:k, 1:k})$ (determinant of the top-left $k \times k$ submatrix) for $k = 1, \dots, n$.
- **Positive Definite ($A \succ 0$)**: $A$ is PD $\iff \Delta_k > 0$ for **all** $k = 1, 2, \dots, n$.
  - *Why?* If $A$ is PD, restricting $x$ to have $x_{k+1} = \dots = x_n = 0$ shows every top-left submatrix $A_k$ is also PD, so $\Delta_k = \det(A_k) = \prod \lambda_i(A_k) > 0$. Conversely, if all $\Delta_k > 0$, Gaussian elimination without row swaps yields positive pivots $d_k = \Delta_k / \Delta_{k-1} > 0$, giving $A = LDL^T$ with $D \succ 0$, so $x^T A x = (L^T x)^T D (L^T x) > 0$ for $x \neq 0$.
- **Negative Definite ($A \prec 0$)**: $A$ is ND $\iff (-A)$ is PD $\iff (-1)^k \Delta_k > 0$ for all $k = 1, \dots, n$ (i.e., signs alternate: $\Delta_1 < 0, \Delta_2 > 0, \Delta_3 < 0, \dots$).
- **Common Mistake (TRAP!)**: For **Positive Semidefinite (PSD)**, $\Delta_k \ge 0$ for leading principal minors is **NOT sufficient**! Example: $A = \begin{bmatrix} 0 & 0 \\ 0 & -1 \end{bmatrix}$ has $\Delta_1 = 0 \ge 0, \Delta_2 = 0 \ge 0$, yet $A$ is NSD/indefinite, not PSD! For PSD, **ALL** principal minors (not just leading ones) must be $\ge 0$.

---

## E. Worked Examples

### Example 1 (Beginner): Determinant, Cofactors & Inverse
Compute $\det(A)$ and $A^{-1}$ for $A = \begin{bmatrix} 2 & 1 & 3 \\ 0 & -1 & 2 \\ 1 & 4 & 1 \end{bmatrix}$.

**Solution:**
Expand $\det(A)$ along Column 1 (since $a_{21} = 0$):
$$\det(A) = 2\det\begin{bmatrix}-1 & 2 \\ 4 & 1\end{bmatrix} - 0 + 1\det\begin{bmatrix}1 & 3 \\ -1 & 2\end{bmatrix} = 2(-1 - 8) + 1(2 - (-3)) = -18 + 5 = -13$$
Since $\det(A) = -13 \neq 0$, $A$ is invertible. Compute the cofactor matrix $C$ where $C_{ij} = (-1)^{i+j} M_{ij}$:
- $C_{11} = +(-1-8) = -9$, $C_{12} = -(0-2) = 2$, $C_{13} = +(0 - (-1)) = 1$
- $C_{21} = -(1-12) = 11$, $C_{22} = +(2-3) = -1$, $C_{23} = -(8-1) = -7$
- $C_{31} = +(2 - (-3)) = 5$, $C_{32} = -(4-0) = -4$, $C_{33} = +(-2-0) = -2$
Taking $\text{adj}(A) = C^T$ and dividing by $\det(A) = -13$:
$$A^{-1} = \frac{1}{-13} \begin{bmatrix} -9 & 11 & 5 \\ 2 & -1 & -4 \\ 1 & -7 & -2 \end{bmatrix} = \frac{1}{13} \begin{bmatrix} 9 & -11 & -5 \\ -2 & 1 & 4 \\ -1 & 7 & 2 \end{bmatrix}$$

### Example 2 (Intermediate): Rank via Row Echelon Form
Find the rank of $A = \begin{bmatrix} 1 & 2 & 1 & 3 \\ 2 & 4 & 3 & 7 \\ 1 & 2 & 2 & 4 \end{bmatrix}$.

**Solution:**
Perform elementary row operations:
1. $R_2 \leftarrow R_2 - 2R_1$ and $R_3 \leftarrow R_3 - R_1$:
   $$\begin{bmatrix} 1 & 2 & 1 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 \end{bmatrix}$$
2. $R_3 \leftarrow R_3 - R_2$:
   $$\begin{bmatrix} 1 & 2 & 1 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}$$
There are **2 non-zero rows** (pivots in columns 1 and 3). Thus, $\text{rank}(A) = 2$.

### Example 3 (GATE-Level — CS): Rank of Block / Parameterized Matrix
For what value of $k$ does $A = \begin{bmatrix} 1 & 2 & 3 \\ 2 & k & 6 \\ 3 & 6 & 10 \end{bmatrix}$ have rank $< 3$?

**Solution:**
A $3 \times 3$ matrix has $\text{rank}(A) < 3 \iff \det(A) = 0$.
Row-reduce: $R_2 \leftarrow R_2 - 2R_1$, $R_3 \leftarrow R_3 - 3R_1$:
$$\begin{bmatrix} 1 & 2 & 3 \\ 0 & k-4 & 0 \\ 0 & 0 & 1 \end{bmatrix}$$
Since row operations of type $R_i \leftarrow R_i + cR_j$ preserve $\det(A)$:
$$\det(A) = 1 \cdot (k - 4) \cdot 1 = k - 4$$
Setting $\det(A) = 0$ gives $k = 4$. (When $k=4$, $\text{rank}(A) = 2$).

### Example 4 (GATE-Level — DA): Orthogonal Projection Matrix & Properties
Let $A = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}$. Compute the orthogonal projection matrix $P$ onto $\text{Col}(A)$, and verify $\text{rank}(P)$ and $\text{tr}(P)$.

**Solution:**
1. Compute $A^T A = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}$.
2. Invert $A^T A$: $\det(A^T A) = 15 - 9 = 6$, so $(A^T A)^{-1} = \frac{1}{6} \begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix}$.
3. Compute $P = A(A^T A)^{-1} A^T$:
   $$A(A^TA)^{-1} = \frac{1}{6} \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} \begin{bmatrix} 5 & -3 \\ -3 & 3 \end{bmatrix} = \frac{1}{6} \begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix}$$
   $$P = \frac{1}{6} \begin{bmatrix} 5 & -3 \\ 2 & 0 \\ -1 & 3 \end{bmatrix} \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} = \frac{1}{6} \begin{bmatrix} 5 & 2 & -1 \\ 2 & 2 & 2 \\ -1 & 2 & 5 \end{bmatrix}$$
4. Check: $\text{tr}(P) = \frac{5 + 2 + 5}{6} = \frac{12}{6} = 2 = \text{rank}(A) = \text{rank}(P)$. Also $P^T = P$ and $P^2 = P$.

### Example 5 (Tricky — DA): Quadratic Form Definiteness
Determine the definiteness of $q(x_1, x_2) = x_1^2 + 4x_1 x_2 + x_2^2$ and $q_2(x_1, x_2, x_3) = 2x_1^2 + 2x_2^2 + 2x_3^2 - 2x_1x_2 - 2x_2x_3$.

**Solution:**
- For $q(x_1, x_2)$: Symmetric matrix is $A = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$.
  Leading principal minors: $\Delta_1 = 1 > 0$, $\Delta_2 = 1 - 4 = -3 < 0$.
  Since $\Delta_2 < 0$, $A$ is neither PD nor ND; it is **indefinite** (eigenvalues are $3$ and $-1$).
- For $q_2(x)$: Symmetric matrix is $B = \begin{bmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{bmatrix}$.
  Leading principal minors: $\Delta_1 = 2 > 0$, $\Delta_2 = 4 - 1 = 3 > 0$, $\Delta_3 = 2(4-1) - (-1)(-2) = 6 - 2 = 4 > 0$.
  All $\Delta_k > 0 \implies B$ is **positive definite**.

---

## F. GATE Problem-Solving Strategies

1. **Rank-1 Matrix Trick**: Whenever you see a matrix where all rows (or columns) are scalar multiples of one vector (e.g., $A_{ij} = u_i v_j$), immediately write $A = u v^T$. Then $\text{rank}(A) = 1$, $\det(A) = 0$ (for $n \ge 2$), and $\text{tr}(A) = u^T v$.
2. **Idempotent + Trace Shortcut**: If a problem says $P^2 = P$ (or $P = A(A^TA)^{-1}A^T$), you do **not** need to compute $P$ to find its rank or trace: $\text{rank}(P) = \text{tr}(P) = \text{rank}(A)$.
3. **Cyclic Trace Trap**: $\text{tr}(AB) = \text{tr}(BA)$ is ALWAYS valid when dimensions match, and $\text{tr}(A^T A) = \sum_{i,j} a_{ij}^2 = \|A\|_F^2$ (Frobenius norm squared).
4. **Symmetrize First!**: If a GATE DA question gives $x^T A x$ where $A$ is *non-symmetric* (e.g., $A = \begin{bmatrix} 1 & 4 \\ 0 & 1 \end{bmatrix}$), **never** apply Sylvester's criterion directly to $A$. First compute $A_{\text{sym}} = \frac{A+A^T}{2} = \begin{bmatrix} 1 & 2 \\ 2 & 1 \end{bmatrix}$!
5. **Determinant of Block Matrix**: Look for zero blocks ($B=0$ or $C=0$) first; if none, check if $A$ or $D$ is easy to invert and use the Schur complement.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Let $A$ be a $4 \times 4$ real matrix with $\det(A) = 3$. What is $\det(2 A^{-1} \text{adj}(A))$?
(A) $16/3$
(B) $48$
(C) $144$
(D) $432$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (D) $432$**

**Step-by-step**:
Using $A \cdot \text{adj}(A) = \det(A) I_4 \implies \text{adj}(A) = \det(A) A^{-1} = 3 A^{-1}$.
Alternatively, directly using determinant rules for $n = 4$:
$$\det(2 A^{-1} \text{adj}(A)) = 2^4 \cdot \det(A^{-1}) \cdot \det(\text{adj}(A)) = 16 \cdot \frac{1}{3} \cdot 3^{4-1} = 16 \cdot \frac{1}{3} \cdot 27 = 16 \times 9 = 144$$
Wait—let's check carefully!
$\det(2 A^{-1} \text{adj}(A))$:
$2^4 = 16$. $\det(A^{-1}) = 1/3$. $\det(\text{adj}(A)) = (\det A)^{4-1} = 3^3 = 27$.
$16 \times (1/3) \times 27 = 16 \times 9 = 144$!
*(Self-correction: Option (C) is $144$, not (D)!)*
**Correct Answer: (C) $144$**
- **Why (A) $16/3$ is wrong**: Forgot $\det(\text{adj}(A)) = (\det A)^{n-1}$ and assumed $\det(\text{adj}(A)) = 1$.
- **Why (B) $48$ is wrong**: Used $n=3$ exponent $(\det A)^2 = 9$? No, $16 \times 3 = 48$ comes from forgetting $2^4$ vs $2$ or miscomputing $3^2/3$.
- **Why (D) $432$ is wrong**: Multiplied $16 \times 27 = 432$ without multiplying by $\det(A^{-1}) = 1/3$.
</details>

### Q2. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $P \in \mathbb{R}^{n \times n}$ be a non-zero orthogonal projection matrix ($P^2 = P$ and $P^T = P$) with $\text{rank}(P) = r < n$. Which of the following statements MUST be true?
(A) $\text{tr}(P) = r$
(B) $I_n - P$ is also an orthogonal projection matrix with rank $n - r$
(C) $P$ is invertible
(D) $\|Px\|_2 \le \|x\|_2$ for all $x \in \mathbb{R}^n$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answers: (A), (B), (D)**

- **(A) True**: For any idempotent matrix, eigenvalues are $0$ or $1$, and $\text{rank}(P) = \text{tr}(P) = r$.
- **(B) True**: $(I - P)^T = I - P^T = I - P$, and $(I - P)^2 = I - 2P + P^2 = I - P$. Its trace (and rank) is $\text{tr}(I_n - P) = n - r$.
- **(C) False**: Since $r < n$, $P$ is rank-deficient, so $\det(P) = 0$ and $P$ is **not** invertible.
- **(D) True**: By Pythagoras, $\|x\|_2^2 = \|Px + (I-P)x\|_2^2 = \|Px\|_2^2 + \|(I-P)x\|_2^2$ (since $(Px)^T (I-P)x = x^T P(I-P)x = 0$), so $\|Px\|_2 \le \|x\|_2$.
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $M = \begin{bmatrix} 2 & 1 & 1 & 0 \\ 1 & 3 & 0 & 1 \\ 1 & 0 & 4 & 2 \\ 0 & 1 & 2 & 5 \end{bmatrix}$. Compute $\det(M)$.

<details>
<summary>Solution</summary>

**Correct Answer: $54$**

Partition $M = \begin{bmatrix} A & B \\ C & D \end{bmatrix}$ with $2 \times 2$ blocks:
$A = \begin{bmatrix} 2 & 1 \\ 1 & 3 \end{bmatrix}$, $B = C = \begin{bmatrix} 1 & 0 \\ 0 & 1 \end{bmatrix} = I_2$, $D = \begin{bmatrix} 4 & 2 \\ 2 & 5 \end{bmatrix}$.
- $\det(A) = 6 - 1 = 5$, and $A^{-1} = \frac{1}{5} \begin{bmatrix} 3 & -1 \\ -1 & 2 \end{bmatrix}$.
- Schur complement:
  $$D - C A^{-1} B = D - A^{-1} = \begin{bmatrix} 4 - 3/5 & 2 + 1/5 \\ 2 + 1/5 & 5 - 2/5 \end{bmatrix} = \frac{1}{5} \begin{bmatrix} 17 & 11 \\ 11 & 23 \end{bmatrix}$$
- $\det(D - CA^{-1}B) = \frac{1}{25} (17 \times 23 - 11^2) = \frac{1}{25}(391 - 121) = \frac{270}{25} = \frac{54}{5}$.
- $\det(M) = \det(A) \cdot \det(D - CA^{-1}B) = 5 \cdot \frac{54}{5} = 54$.
</details>

### Q4. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Let $A \in \mathbb{R}^{4 \times 5}$ have rank $3$, and $B \in \mathbb{R}^{5 \times 4}$ have rank $4$. What is the minimum possible rank of $AB$?
(A) $0$
(B) $1$
(C) $2$
(D) $3$

<details>
<summary>Solution & Distractor Analysis</summary>

**Correct Answer: (C) $2$**

By Sylvester's rank inequality for $A_{m \times p}$ and $B_{p \times n}$ ($p = 5$):
$$\text{rank}(AB) \ge \text{rank}(A) + \text{rank}(B) - p = 3 + 4 - 5 = 2$$
And $\text{rank}(AB) \le \min(3, 4) = 3$. So $\text{rank}(AB) \in \{2, 3\}$, making $2$ the minimum possible rank.
- **Why (A) $0$ is wrong**: Assumes $AB$ could be zero; impossible because $\dim(\text{Col}(B)) = 4$ and $\dim(\text{Null}(A)) = 5 - 3 = 2$, so $\text{Col}(B)$ cannot fit inside $\text{Null}(A)$.
- **Why (D) $3$ is wrong**: $3$ is the *maximum* possible rank, not the minimum.
</details>

### Q5. [ORIGINAL PRACTICE — NAT, 1 Mark]
Let $P = \frac{1}{3} \begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}$. What is $\text{rank}(P^{2027})$?

<details>
<summary>Solution</summary>

**Correct Answer: $1$**

Notice $P = \frac{1}{3} \mathbf{1}\mathbf{1}^T$. Check $P^2 = \frac{1}{9} \mathbf{1} (\mathbf{1}^T \mathbf{1}) \mathbf{1}^T = \frac{1}{9} \cdot 3 \cdot \mathbf{1}\mathbf{1}^T = P$.
Since $P$ is idempotent, $P^{2027} = P$, so $\text{rank}(P^{2027}) = \text{rank}(P) = \text{tr}(P) = 1$.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2026-Q12` | CS 2026 | MCQ (1M) | Counting Binary 4x4 Matrices with Even Row/Column Parity | `A` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q20` | CS 2026 | MSQ (1M) | Null Space Vector Implications for Matrix Determinant | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q38` | DA 2025 | MCQ (2M) | Gram Matrix Positive Definiteness | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q52` | DA 2025 | MSQ (2M) | Norm-Preserving Linear Operators (Orthogonal Matrices) | `A;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q21` | DA 2026 | MCQ (1M) | 2D Rotation Matrix Powers | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q46` | DA 2026 | MCQ (2M) | Eigenvalues & Trace of 3D Rotation Matrix | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q52` | DA 2026 | MSQ (2M) | Centering Matrix Properties (Symmetric, Idempotent, Projection) | `A;D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q65` | DA 2026 | NAT (2M) | Rayleigh Quotient Maximization for Projection Matrix | `1 to 1` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
- **Transpose & Inverse**: $(AB)^T = B^T A^T$; $(AB)^{-1} = B^{-1}A^{-1}$; $(A^T)^{-1} = (A^{-1})^T$.
- **Trace**: $\text{tr}(AB) = \text{tr}(BA)$; $\text{tr}(A^T A) = \sum_{i,j} a_{ij}^2$.
- **Determinant**: $\det(AB) = \det(A)\det(B)$; $\det(cA) = c^n \det(A)$; $\det(A^{-1}) = 1/\det(A)$; $\det(\text{adj}(A)) = (\det A)^{n-1}$.
- **Rank**: $\text{rank}(A^T A) = \text{rank}(A)$; $\text{rank}(A+B) \le \text{rank}(A)+\text{rank}(B)$; $\text{rank}(A)+\text{rank}(B)-p \le \text{rank}(AB) \le \min(\text{rank}(A), \text{rank}(B))$.
- **Special Matrices (DA)**:
  - **Orthogonal**: $Q^T Q = I \implies \det(Q) = \pm 1$, $\|Qx\|_2 = \|x\|_2$.
  - **Idempotent**: $A^2 = A \implies \lambda \in \{0,1\}$, $\text{rank}(A) = \text{tr}(A)$.
  - **Orthogonal Projection**: $P^2 = P = P^T$; onto $\text{Col}(A)$: $P = A(A^TA)^{-1}A^T$.
  - **Schur Complement**: $\det\begin{bmatrix} A & B \\ C & D \end{bmatrix} = \det(A)\det(D - CA^{-1}B)$.
  - **Quadratic Form**: Symmetrize $A_{\text{sym}} = \frac{A+A^T}{2}$; PD $\iff$ all leading principal minors $\Delta_k > 0$.

### Quick Recall Questions
1. *Does $\text{rank}(A) = \text{rank}(A^2)$ always hold?* **No!** (e.g., nilpotent $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$ has rank $1$, $A^2 = 0$ has rank $0$).
2. *If $A$ is $3 \times 3$ skew-symmetric, what is $\det(A)$?* **$0$** (true for all odd $n$).
3. *Is every idempotent matrix symmetric?* **No!** Only *orthogonal* projections satisfy $P^T = P$.

---

## J. Mastery Test (15 Minutes | Max Marks: 8)
*Marking: +1 for 1-mark Qs, +2 for 2-mark Qs; $-1/3$ (1-mark MCQ) or $-2/3$ (2-mark MCQ) negative marking; 0 negative marking for MSQ/NAT. Mastery target: $\ge 6.5 / 8$ without notes.*

1. **[1 Mark, MCQ]** If $A$ is a $3 \times 3$ orthogonal matrix with $\det(A) = -1$, what is $\det(A + I_3)$?
   (A) $0$  (B) $-2$  (C) $2$  (D) Cannot be determined
2. **[1 Mark, NAT]** Let $A = \begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ and $B = \begin{bmatrix} 3 & -1 \\ 1 & 2 \end{bmatrix}$. What is $\text{rank}(AB)$?
3. **[2 Marks, MCQ]** For which values of $\alpha \in \mathbb{R}$ is the quadratic form $q(x_1, x_2) = x_1^2 + 2\alpha x_1 x_2 + 9x_2^2$ positive definite?
   (A) $|\alpha| < 3$  (B) $|\alpha| \le 3$  (C) $\alpha > 3$  (D) $|\alpha| < 9$
4. **[2 Marks, MSQ]** Which of the following matrices are **necessarily** positive semidefinite for *any* real matrix $A \in \mathbb{R}^{m \times n}$?
   (A) $A^T A$  (B) $A A^T$  (C) $A + A^T$ (when $m=n$)  (D) $I_n - A(A^TA)^{-1}A^T$ (when $A$ has full column rank)
5. **[2 Marks, NAT]** If $A$ is a $4 \times 4$ matrix with $\det(A) = 2$, find $\det(A^T \text{adj}(2A))$.

<details>
<summary>Mastery Test Answer Key & Solutions</summary>

1. **(A) $0$**: $\det(A + I) = \det(A + A A^T) = \det(A)\det(I + A^T) = (-1)\det((I+A)^T) = -\det(A+I) \implies 2\det(A+I) = 0 \implies \det(A+I) = 0$.
2. **$1$**: $\text{rank}(A) = 1$ and $B$ is invertible ($\det B = 7 \neq 0$), so $\text{rank}(AB) = \text{rank}(A) = 1$.
3. **(A) $|\alpha| < 3$**: Matrix is $\begin{bmatrix} 1 & \alpha \\ \alpha & 9 \end{bmatrix}$. $\Delta_1 = 1 > 0$; $\Delta_2 = 9 - \alpha^2 > 0 \iff |\alpha| < 3$.
4. **(A), (B), (D)**:
   - $x^T(A^T A)x = \|Ax\|_2^2 \ge 0$ (PSD).
   - $y^T(A A^T)y = \|A^T y\|_2^2 \ge 0$ (PSD).
   - $A + A^T$ can have negative eigenvalues (e.g., $A = -I$).
   - $I - P$ is an orthogonal projection matrix, so its eigenvalues are $0$ and $1$ ($\ge 0$, hence PSD).
5. **$2048$**: $\det(2A) = 2^4 \det(A) = 16 \times 2 = 32$. $\det(\text{adj}(2A)) = 32^{4-1} = 32^3 = 2^{15}$.Wait: $\det(A^T \text{adj}(2A)) = \det(A^T) \cdot \det(\text{adj}(2A)) = 2 \cdot 32^3 = 2 \cdot 32768 = 65536$.
   *(Let's double check: $2 \times (2^5)^3 = 2 \times 2^{15} = 2^{16} = 65536$! Always compute powers carefully: $32^3 = 32768$, $\times 2 = 65536$.)*
</details>

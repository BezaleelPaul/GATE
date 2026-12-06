# Sets, Relations, Equivalence Relations & Functions

- **Syllabus IDs**: `CS-EM-DM-003`
- **Paper(s)**: CS (Core — Engineering Mathematics: Discrete Mathematics)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-005` (MIT 6.042J Mathematics for Computer Science), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Sets, relations, functions, partial orders and lattices." — *GATE 2027 CS Official Syllabus (`SRC-001`)*

### Unique Syllabus ID
- **`CS-EM-DM-003`**: Sets, Relations, Equivalence Relations & Functions

### Prerequisites
- Basic algebra, summation/product notation ($\sum, \prod$), and basic counting (Product Rule, Binomial Coefficients $\binom{n}{k}$)
- Familiarity with Propositional & First-Order Logic (`01_Propositional_and_First_Order_Logic.md`, `CS-EM-DM-001`, `CS-EM-DM-002`)

### Related CS/DA Topics
- **Partial Orders & Lattices (`CS-EM-DM-004`)**: Special relations (reflexive, antisymmetric, transitive) that form posets and lattices (`03_Partial_Orders_and_Lattices.md`).
- **Databases (`CS-DBMS`)**: Relational Algebra and SQL tables are mathematical relations (subsets of Cartesian products); functional dependencies are functions/relations; equivalence classes model `GROUP BY`.
- **Theory of Computation (`CS-TOC`)**: Languages are sets of strings ($L \subseteq \Sigma^*$); DFA transition functions ($\delta: Q \times \Sigma \to Q$) and NFA transition relations; Myhill–Nerode equivalence relations on strings.
- **Algorithms (`CS-ALGO`)**: Disjoint-Set Union (Union-Find) maintains equivalence classes dynamically; Warshall's algorithm computes transitive closure of a relation in $O(n^3)$ time.

---

## B. Fundamentals

### 1. Sets: The Foundation of Modern Mathematics
A **set** is an unordered collection of distinct objects, called **elements** or **members**.
- **Notation**: $x \in A$ ($x$ is in $A$), $x \notin A$ ($x$ is not in $A$).
- **Two ways to specify a set**:
  1. **Roster (tabular) form**: $A = \{1, 2, 3\}$. Order and duplicates do not matter: $\{1, 2, 3\} = \{3, 1, 2\} = \{1, 1, 2, 3\}$.
  2. **Set-builder form**: $A = \{x \in \mathbb{Z} \mid 1 \le x \le 3\}$.
- **Empty set**: $\emptyset = \{\}$ has $0$ elements ($|\emptyset| = 0$). Note: $\{\emptyset\}$ is **not** empty; it is a set containing one element (the empty set), so $|\{\emptyset\}| = 1$.
- **Subsets**: $A \subseteq B$ means $\forall x\, (x \in A \to x \in B)$. **Proper subset**: $A \subsetneq B$ means $A \subseteq B$ and $A \neq B$.
  - $\emptyset \subseteq A$ is **vacuously true** for every set $A$.
- **Power Set $\mathcal{P}(A)$**: The set of *all* subsets of $A$.
  - Example: If $A = \{1, 2\}$, then $\mathcal{P}(A) = \{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$, and $|\mathcal{P}(A)| = 4 = 2^2$.
- **Cartesian Product $A \times B$**: The set of all **ordered pairs** $(a, b)$ where $a \in A$ and $b \in B$:
  $$A \times B = \{(a, b) \mid a \in A \land b \in B\}.$$
  Note: In general, $A \times B \neq B \times A$ (unless $A = B$ or one of them is $\emptyset$).

### 2. Relations: Modeling Connections
Why do we need relations? Sets just hold objects; **relations** express how objects are connected (e.g., "$x < y$", "$x$ divides $y$", "user $u$ follows user $v$").
- Formally, a **binary relation** $R$ from set $A$ to set $B$ is simply **any subset** of the Cartesian product:
  $$R \subseteq A \times B.$$
- If $(a, b) \in R$, we write $a\, R\, b$. If $A = B$, we say $R$ is a **relation on $A$** ($R \subseteq A \times A$).

```
Set A = {1, 2}       R = {(1, a), (2, a), (2, b)}       Set B = {a, b}
   1 -------------------------------------------------> a
   2 -------------------------------------------------> b
     (2 also connects to a)
```

### 3. Functions: Deterministic Relations
A **function** $f: A \to B$ is a special kind of relation $f \subseteq A \times B$ where **every** element $a \in A$ is related to **exactly one** element $b \in B$:
$$\forall a \in A,\; \exists! b \in B \text{ such that } (a, b) \in f.$$
- $A$ is the **domain**, $B$ is the **codomain**, and $f(A) = \{f(a) \mid a \in A\} \subseteq B$ is the **range (image)**.
- *Intuition*: A relation is like a general directed graph (an input can have $0$, $1$, or many outgoing arrows); a function is a **deterministic** lookup table (every input in $A$ has **exactly $1$** outgoing arrow).

---

## C. Complete Conceptual Coverage

### 1. Set Operations & Laws
For subsets $A, B, C$ of a universal set $U$:
- **Union**: $A \cup B = \{x \mid x \in A \lor x \in B\}$
- **Intersection**: $A \cap B = \{x \mid x \in A \land x \in B\}$
- **Difference**: $A - B = A \setminus B = \{x \mid x \in A \land x \notin B\} = A \cap \overline{B}$
- **Symmetric Difference**: $A \oplus B = (A - B) \cup (B - A) = (A \cup B) - (A \cap B)$
- **Complement**: $\overline{A} = U - A$
- **De Morgan's Laws**: $\overline{A \cup B} = \overline{A} \cap \overline{B}$ and $\overline{A \cap B} = \overline{A} \cup \overline{B}$.

### 2. Matrix Representation & Operations on Relations
If $A = \{a_1, \dots, a_m\}$ and $B = \{b_1, \dots, b_n\}$, a relation $R \subseteq A \times B$ can be represented by an $m \times n$ **zero-one (Boolean) matrix** $M_R$:
$$(M_R)_{ij} = \begin{cases} 1 & \text{if } (a_i, b_j) \in R, \\ 0 & \text{if } (a_i, b_j) \notin R. \end{cases}$$
- **Inverse Relation**: $R^{-1} = \{(b, a) \mid (a, b) \in R\} \subseteq B \times A$. Matrix: $M_{R^{-1}} = (M_R)^T$.
- **Composition**: If $R \subseteq A \times B$ and $S \subseteq B \times C$, then
  $$S \circ R = \{(a, c) \in A \times C \mid \exists b \in B,\, (a, b) \in R \land (b, c) \in S\}.$$
  Matrix: $M_{S \circ R} = M_R \odot M_S$ (Boolean matrix multiplication, replacing $+$ with $\lor$ and $\times$ with $\land$). *(Careful with the order! In $S \circ R$, $R$ is applied first, then $S$, just like $(g \circ f)(x) = g(f(x))$.)*

### 3. Six Key Properties of Relations on a Set $A$
Let $R \subseteq A \times A$:

| Property | Formal Definition | Matrix $M_R$ Condition | Directed Graph Condition |
| :--- | :--- | :--- | :--- |
| **Reflexive** | $\forall a \in A,\; (a, a) \in R$ | All diagonal entries $= 1$ | Self-loop at **every** vertex |
| **Irreflexive** | $\forall a \in A,\; (a, a) \notin R$ | All diagonal entries $= 0$ | **No** self-loops anywhere |
| **Symmetric** | $\forall a, b,\; (a, b) \in R \to (b, a) \in R$ | $M_R = M_R^T$ | Every edge $a \to b$ has reverse $b \to a$ |
| **Antisymmetric** | $\forall a, b,\; ((a, b) \in R \land (b, a) \in R) \to a = b$ | For $i \neq j$, $(M_R)_{ij} \cdot (M_R)_{ji} = 0$ | No 2-cycles between distinct vertices |
| **Asymmetric** | $\forall a, b,\; (a, b) \in R \to (b, a) \notin R$ | Antisymmetric **AND** diagonal $= 0$ | Irreflexive + no 2-cycles |
| **Transitive** | $\forall a, b, c,\; ((a, b) \in R \land (b, c) \in R) \to (a, c) \in R$ | $M_R \odot M_R \le M_R$ (entrywise) | Shortcut edge $a \to c$ whenever $a \to b \to c$ |

#### Crucial Edge Cases (Classic GATE Traps!)
1. **Not Reflexive $\neq$ Irreflexive**: A relation with *some* self-loops (but not all) is neither reflexive nor irreflexive. On $A = \emptyset$, the empty relation $\emptyset$ is **vacuously** reflexive, irreflexive, symmetric, antisymmetric, asymmetric, and transitive!
2. **Symmetric vs. Antisymmetric are NOT opposites**:
   - **Both symmetric and antisymmetric**: Any subset of the diagonal $\Delta_A = \{(a, a) \mid a \in A\}$ (including $\emptyset$ and $\Delta_A$ itself!).
   - **Neither symmetric nor antisymmetric**: e.g., $R = \{(1, 2), (2, 1), (1, 3)\}$ on $\{1, 2, 3\}$.
3. **Asymmetric $\iff$ Irreflexive AND Antisymmetric**: You cannot have $(a, a) \in R$ in an asymmetric relation because $(a, a) \in R \to (a, a) \notin R$ is a contradiction.

### 4. Closures of Relations
The **$\mathcal{P}$-closure** of $R$ is the *smallest* relation containing $R$ that has property $\mathcal{P}$:
- **Reflexive closure**: $r(R) = R \cup \Delta_A$, where $\Delta_A = \{(a, a) \mid a \in A\}$.
- **Symmetric closure**: $s(R) = R \cup R^{-1}$.
- **Transitive closure**: $t(R) = R^+ = \bigcup_{k=1}^{\infty} R^k$. On a finite set of size $n$, any simple path has length at most $n$, so:
  $$R^+ = R^1 \cup R^2 \cup \dots \cup R^n.$$
  Computed in $O(n^3)$ time by **Warshall's Algorithm** (`M[i][j] = M[i][j] or (M[i][k] and M[k][j])`).
- **Reflexive-Transitive closure**: $R^* = R^+ \cup \Delta_A$.

### 5. Equivalence Relations and Partitions
A relation $R$ on $A$ is an **equivalence relation** if it is **reflexive, symmetric, and transitive**.
- **Equivalence Class** of $a \in A$: $[a]_R = \{x \in A \mid (a, x) \in R\}$.
- **Partition** of $A$: A collection of non-empty, pairwise disjoint subsets $\{A_1, A_2, \dots, A_k\}$ whose union is $A$.
- **Fundamental Theorem of Equivalence Relations**:
  1. The distinct equivalence classes of an equivalence relation $R$ on $A$ form a **partition** of $A$.
  2. Conversely, every partition of $A$ induces a unique equivalence relation on $A$ (where $a\, R\, b$ iff $a$ and $b$ belong to the same block of the partition).
  *(Thus, counting equivalence relations on $n$ elements is identical to counting partitions of an $n$-element set!)*

### 6. Functions: Injective, Surjective, Bijective & Invertible
Let $f: A \to B$:
- **Injective (One-to-One)**: $\forall a_1, a_2 \in A,\; f(a_1) = f(a_2) \implies a_1 = a_2$. (Every $b \in B$ has **at most $1$** preimage.) Requires $|A| \le |B|$ for finite sets.
- **Surjective (Onto)**: $\forall b \in B,\; \exists a \in A$ such that $f(a) = b$, i.e., $f(A) = B$. (Every $b \in B$ has **at least $1$** preimage.) Requires $|A| \ge |B|$ for finite sets.
- **Bijective (One-to-One Correspondence)**: Both injective and surjective. (Every $b \in B$ has **exact $1$** preimage.) Requires $|A| = |B|$ for finite sets.
- **Invertibility**: $f: A \to B$ has an inverse function $f^{-1}: B \to A$ **if and only if** $f$ is **bijective**.
- **Composition Properties**: For $f: A \to B$ and $g: B \to C$:
  - If $f$ and $g$ are injective $\implies g \circ f$ is injective.
  - If $f$ and $g$ are surjective $\implies g \circ f$ is surjective.
  - If $g \circ f$ is injective $\implies f$ MUST be injective (but $g$ need not be!).
  - If $g \circ f$ is surjective $\implies g$ MUST be surjective (but $f$ need not be!).

### 7. Cardinality & Countability
Two sets $A$ and $B$ have the same cardinality ($|A| = |B|$) iff there exists a bijection $f: A \to B$.
- **Countably Infinite**: Bijection with $\mathbb{N}$ (e.g., $\mathbb{Z}, \mathbb{Q}, \mathbb{N} \times \mathbb{N}, \Sigma^*$ for finite $\Sigma$).
- **Uncountable**: Infinite, not countably infinite (e.g., $\mathbb{R}$, $(0, 1)$, $\mathcal{P}(\mathbb{N})$, set of all languages $2^{\Sigma^*}$). **Cantor's Theorem**: For *every* set $A$, $|A| < |\mathcal{P}(A)|$ (proved by diagonalization).

---

## D. Mathematical Treatment

### 1. Derivation: $|\mathcal{P}(A)| = 2^n$
Let $|A| = n$, say $A = \{a_1, a_2, \dots, a_n\}$. To form a subset $S \subseteq A$, for each element $a_i$ ($i = 1, \dots, n$) we make an independent binary choice: either $a_i \in S$ ($1$) or $a_i \notin S$ ($0$). By the Product Rule, there are $\underbrace{2 \times 2 \times \dots \times 2}_{n \text{ times}} = 2^n$ subsets.

### 2. Derivation: Counting Relations on an $n$-Element Set
Consider an $n \times n$ Boolean matrix $M_R$ representing $R \subseteq A \times A$. There are $n^2$ entries total:
- **$n$ diagonal entries** $(i, i)$,
- **$n^2 - n = n(n-1)$ off-diagonal entries**, which split into **$\frac{n(n-1)}{2}$ unordered pairs** $\{(i, j), (j, i)\}$ for $i < j$.

Let's count each type by choosing entries independently:
1. **Total relations**: Each of the $n^2$ entries can be $0$ or $1 \implies \mathbf{2^{n^2}}$.
2. **Reflexive**: All $n$ diagonal entries are forced to be $1$; the $n^2 - n$ off-diagonal entries are free $\implies \mathbf{2^{n^2 - n}}$.
3. **Irreflexive**: All $n$ diagonal entries are forced to be $0$; the $n^2 - n$ off-diagonal entries are free $\implies \mathbf{2^{n^2 - n}}$.
4. **Symmetric**: Diagonal entries are free ($2^n$ choices). Each of the $\frac{n(n-1)}{2}$ pairs $\{(i, j), (j, i)\}$ must match: either both $0$ or both $1$ ($2$ choices per pair). Total:
   $$2^n \cdot 2^{n(n-1)/2} = \mathbf{2^{n(n+1)/2}}.$$
5. **Reflexive AND Symmetric**: Diagonal entries are forced to $1$ ($1$ choice); each of the $\frac{n(n-1)}{2}$ off-diagonal pairs has $2$ choices $\implies \mathbf{2^{n(n-1)/2}}$.
6. **Antisymmetric**: Diagonal entries are free ($2^n$ choices). For each of the $\frac{n(n-1)}{2}$ off-diagonal pairs $\{(i, j), (j, i)\}$, we **cannot** have both equal to $1$, leaving $3$ valid states: $(0, 0), (1, 0), (0, 1)$. Total:
   $$\mathbf{2^n \cdot 3^{n(n-1)/2}}.$$
7. **Asymmetric**: Same as antisymmetric, except diagonal entries are forced to $0$ ($1$ choice) $\implies \mathbf{3^{n(n-1)/2}}$.
8. **Both Symmetric AND Antisymmetric**: Diagonal entries are free ($2^n$ choices); every off-diagonal pair must be $(0, 0)$ ($1$ choice) $\implies \mathbf{2^n}$.
9. **Transitive**: No simple closed-form formula exists! For small $n$: $n=1 \to 2$, $n=2 \to 13$, $n=3 \to 171$.

### 3. Derivation: Counting Equivalence Relations (Bell Numbers $B_n$)
By the Fundamental Theorem of Equivalence Relations, the number of equivalence relations on $n$ elements equals the number of partitions $B_n$ (the **$n$-th Bell number**):
- Let $S(n, k)$ (**Stirling number of the second kind**) be the number of partitions of $n$ elements into $k$ non-empty blocks. Then:
  $$B_n = \sum_{k=0}^{n} S(n, k).$$
- **Bell Recurrence** (derived from first principles): Consider element $n+1$ in a set of size $n+1$. Suppose its block contains $n - k$ *other* elements (leaving $k$ elements outside its block, where $0 \le k \le n$). We can choose those $k$ outside elements in $\binom{n}{k}$ ways, and partition them in $B_k$ ways:
  $$B_{n+1} = \sum_{k=0}^{n} \binom{n}{k} B_k, \qquad B_0 = 1.$$
  - $B_1 = \binom{0}{0}B_0 = 1$
  - $B_2 = \binom{1}{0}B_0 + \binom{1}{1}B_1 = 1 + 1 = 2$
  - $B_3 = \binom{2}{0}B_0 + \binom{2}{1}B_1 + \binom{2}{2}B_2 = 1 + 2(1) + 2 = 5$
  - $B_4 = \binom{3}{0}1 + \binom{3}{1}1 + \binom{3}{2}2 + \binom{3}{3}5 = 1 + 3 + 6 + 5 = 15$
  - $B_5 = 52$.

### 4. Derivation: Counting Functions ($|A| = m, |B| = n$)
1. **Total functions $A \to B$**: Each of the $m$ elements in $A$ independently picks any of the $n$ elements in $B \implies \mathbf{n^m}$.
2. **Injective functions ($m \le n$)**: The 1st element has $n$ choices, 2nd has $n-1$, ..., $m$-th has $n-m+1$:
   $$P(n, m) = \frac{n!}{(n-m)!}.$$
   (If $m > n$, count is $0$ by Pigeonhole Principle.)
3. **Surjective functions ($m \ge n$) via Principle of Inclusion-Exclusion (PIE)**:
   Let $U$ be all $n^m$ functions $A \to B$. For each $b_i \in B$ ($i = 1, \dots, n$), let $E_i$ be the set of functions that **miss** $b_i$ (i.e., $b_i \notin f(A)$).
   - A function is surjective iff it belongs to **none** of $E_1, \dots, E_n$:
     $$\text{Surj}(m, n) = \left| U \setminus \bigcup_{i=1}^n E_i \right|.$$
   - The intersection of any $k$ sets $E_{i_1} \cap \dots \cap E_{i_k}$ consists of functions from $A$ to the remaining $n - k$ elements of $B$, so its size is $(n - k)^m$. There are $\binom{n}{k}$ such $k$-tuples.
   - By PIE:
     $$\text{Surj}(m, n) = \sum_{k=0}^{n} (-1)^k \binom{n}{k} (n - k)^m = n!\, S(m, n).$$
   - (If $m < n$, count is $0$.)
4. **Bijective functions ($m = n$)**: $n!$.

### 5. Common Mistakes
1. **Using $n^2$ instead of $n(n-1)/2$** when counting symmetric or antisymmetric relations.
2. **Forgetting the diagonal $2^n$ factor** in antisymmetric relations (thinking antisymmetric means no self-loops—that's *asymmetric*!).
3. **Confusing composition order**: $(g \circ f)(x) = g(f(x))$ applies $f$ first, then $g$.
4. **Assuming $g \circ f$ injective implies $g$ is injective**: Counterexample: $A = \{1\}$, $B = \{1, 2\}$, $C = \{1\}$, $f(1) = 1$, $g(1) = g(2) = 1$. Then $(g \circ f)(1) = 1$ is injective, even though $g$ is NOT injective!

### 6. Numerical Example
How many surjective functions exist from $A = \{1, 2, 3, 4, 5\}$ ($m = 5$) to $B = \{a, b, c\}$ ($n = 3$)?
$$\begin{aligned}
\text{Surj}(5, 3) &= \binom{3}{0} 3^5 - \binom{3}{1} 2^5 + \binom{3}{2} 1^5 - \binom{3}{3} 0^5 \\
&= 1(243) - 3(32) + 3(1) - 0 = 243 - 96 + 3 = \mathbf{150}.
\end{aligned}$$

---

## E. Worked Examples

### Example 1 (Beginner): Identifying Relation Properties
**Problem**: Let $A = \{1, 2, 3\}$ and $R = \{(1, 1), (2, 2), (3, 3), (1, 2), (2, 3)\}$. Which properties does $R$ satisfy?
**Solution**:
- **Reflexive**: Yes, $(1,1), (2,2), (3,3) \in R$.
- **Irreflexive**: No (diagonal is present).
- **Symmetric**: No, $(1, 2) \in R$ but $(2, 1) \notin R$.
- **Antisymmetric**: Yes, no pair $(a, b)$ with $a \neq b$ has both $(a, b)$ and $(b, a)$ in $R$.
- **Asymmetric**: No (not irreflexive).
- **Transitive**: No! $(1, 2) \in R$ and $(2, 3) \in R$, but $(1, 3) \notin R$.

### Example 2 (Intermediate): Equivalence Classes of Congruence Modulo $m$
**Problem**: Define $R$ on $\mathbb{Z}$ by $(a, b) \in R \iff a \equiv b \pmod 4$ (i.e., $4 \mid (a - b)$). Prove $R$ is an equivalence relation and list its equivalence classes.
**Solution**:
- *Reflexive*: $a - a = 0 = 4 \cdot 0$, so $4 \mid (a - a)$.
- *Symmetric*: If $4 \mid (a - b)$, then $a - b = 4k \implies b - a = 4(-k)$, so $4 \mid (b - a)$.
- *Transitive*: If $a - b = 4k$ and $b - c = 4m$, adding gives $a - c = 4(k + m)$, so $4 \mid (a - c)$.
- *Equivalence classes*: By the Division Algorithm, every integer leaves remainder $0, 1, 2,$ or $3$ when divided by $4$:
  - $[0] = \{\dots, -4, 0, 4, 8, \dots\}$
  - $[1] = \{\dots, -3, 1, 5, 9, \dots\}$
  - $[2] = \{\dots, -2, 2, 6, 10, \dots\}$
  - $[3] = \{\dots, -1, 3, 7, 11, \dots\}$
  These 4 classes partition $\mathbb{Z}$.

### Example 3 (GATE-Level): Counting Relations with Combined Constraints
**Problem**: Let $|A| = 4$. How many relations on $A$ are **reflexive, antisymmetric, and contain $(1, 2)$**?
**Solution**:
In the $4 \times 4$ matrix $M_R$:
- All $4$ diagonal entries are forced to $1$ (reflexive): $1$ choice.
- Total off-diagonal pairs $= \frac{4 \times 3}{2} = 6$ pairs.
- For the pair $\{(1, 2), (2, 1)\}$: since $(1, 2) \in R$ and $R$ is antisymmetric, $(2, 1)$ MUST NOT be in $R$. So this pair is fixed to $(1, 0)$: $1$ choice.
- For the remaining $6 - 1 = 5$ off-diagonal pairs: each has $3$ choices ($(0,0), (1,0), (0,1)$) by antisymmetry.
- Total count $= 1 \times 1 \times 3^5 = \mathbf{243}$.

### Example 4 (Tricky): Composition & Invertibility of Functions
**Problem**: Let $f: \mathbb{R} \to \mathbb{R}$ and $g: \mathbb{R} \to \mathbb{R}$ be functions such that $g \circ f$ is bijective. Must $f$ be bijective? Must $g$ be bijective?
**Solution**:
- Since $g \circ f$ is bijective, it is both **injective** and **surjective**.
- $g \circ f$ is injective $\implies f$ is **injective** (if $f(a_1) = f(a_2)$, then $g(f(a_1)) = g(f(a_2)) \implies a_1 = a_2$).
- $g \circ f$ is surjective $\implies g$ is **surjective** (for any $c$, $\exists a$ with $g(f(a)) = c$, so $b = f(a)$ satisfies $g(b) = c$).
- **Wait**: Does $f$ have to be surjective, or $g$ injective? **NO!**
  Counterexample on $\mathbb{R}$ (or even $\mathbb{Z}^+$):
  Let $f: \mathbb{Z}^+ \to \mathbb{Z}^+$ be $f(n) = n + 1$ (injective, NOT surjective since $1 \notin \text{range}(f)$), and $g: \mathbb{Z}^+ \to \mathbb{Z}^+$ be $g(n) = \max(1, n - 1)$ (surjective, NOT injective since $g(1) = g(2) = 1$).
  Then $(g \circ f)(n) = g(n + 1) = n$ for all $n \in \mathbb{Z}^+$, which is the identity function (bijective)!
  *(Note: On **finite** sets of the **same** size $|A|=|B|=|C|$, injectivity $\iff$ surjectivity $\iff$ bijectivity, so then both $f$ and $g$ WOULD be bijective. On infinite sets or sets of different sizes, they need not be!)*

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Counting Relations**: "How many relations on a set of size $n$ are [combination of reflexive / irreflexive / symmetric / antisymmetric / asymmetric / equivalence]?"
   - *Strategy*: Always decompose the $n \times n$ matrix into $n$ diagonal entries + $\frac{n(n-1)}{2}$ off-diagonal pairs, and multiply independent choices.
2. **Equivalence Class / Partition**: Given a relation (often modular arithmetic, or pairs of integers like $(a,b) R (c,d) \iff a+d = b+c$), prove it's an equivalence relation or count equivalence classes.
3. **Function Properties**: Testing injectivity/surjectivity of compositions $g \circ f$, or counting onto/one-to-one functions between finite sets.
4. **Closure / Transitivity Checks**: Given a small relation on $\{1,2,3,4\}$, find the minimum number of pairs to add to make it transitive or an equivalence relation.

### Common Traps
- **Equivalence relation $\neq$ Reflexive + Symmetric + Transitive without checking**: If $R$ is symmetric and transitive, is it automatically reflexive? **NO!** Counterexample: $R = \emptyset$ on $A = \{1\}$, or $R = \{(1, 1)\}$ on $A = \{1, 2\}$. *(The "proof" $a\,R\,b \land b\,R\,a \implies a\,R\,a$ fails when $a$ is related to NO element $b$!)*
- **Finite vs. Infinite sets for $f: A \to A$**: For a *finite* set $A$, $f: A \to A$ is injective $\iff$ $f$ is surjective $\iff$ $f$ is bijective. For an *infinite* set (like $\mathbb{N}$), $f(n) = 2n$ is injective but NOT surjective!

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $A = \{1, 2, 3, 4\}$. How many relations on $A$ are **both symmetric and antisymmetric**?

<details>
<summary><b>Solution</b></summary>

**Answer: `16`**
For a relation $R$ to be both symmetric and antisymmetric, if $(a, b) \in R$ with $a \neq b$, symmetry forces $(b, a) \in R$, which violates antisymmetry. Thus **no off-diagonal pairs** can be in $R$. Each of the $4$ diagonal pairs $(i, i)$ can independently be in $R$ or not: $2^4 = \mathbf{16}$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Let $R$ be a relation on $\mathbb{Z} \times \mathbb{Z}$ defined by $(a, b)\, R\, (c, d) \iff a + d = b + c$. Which of the following is **TRUE**?
- (A) $R$ is reflexive and symmetric, but not transitive.
- (B) $R$ is an equivalence relation, and $[(2, 5)]_R$ contains $(0, 3)$.
- (C) $R$ is antisymmetric and transitive.
- (D) $R$ is an equivalence relation with only finitely many equivalence classes.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (B)**
Notice that $a + d = b + c \iff a - b = c - d$. So $(a, b)\, R\, (c, d)$ iff the differences $a - b$ and $c - d$ are equal! Equality is an equivalence relation, so $R$ is an equivalence relation.
For $(2, 5)$: $2 - 5 = -3$. For $(0, 3)$: $0 - 3 = -3$. Thus $(0, 3) \in [(2, 5)]_R$.
- **(A) is wrong**: $R$ is transitive ($a-b = c-d = e-f \implies a-b = e-f$).
- **(C) is wrong**: $(2, 5)\,R\,(0, 3)$ and $(0, 3)\,R\,(2, 5)$, yet $(2, 5) \neq (0, 3)$.
- **(D) is wrong**: Every integer $k \in \mathbb{Z}$ gives a distinct equivalence class $\{(a, b) \mid a - b = k\}$, so there are infinitely many classes.
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
Let $|A| = 4$ and $|B| = 3$. How many functions $f: A \to B$ are **NOT surjective**?

<details>
<summary><b>Solution</b></summary>

**Answer: `45`**
- Total functions $A \to B$: $3^4 = 81$.
- Surjective functions $A \to B$:
  $$\text{Surj}(4, 3) = \binom{3}{0}3^4 - \binom{3}{1}2^4 + \binom{3}{2}1^4 = 81 - 3(16) + 3(1) = 81 - 48 + 3 = 36.$$
- Non-surjective functions $= 81 - 36 = \mathbf{45}$.
*(Alternatively, by PIE directly: $\binom{3}{1}2^4 - \binom{3}{2}1^4 = 48 - 3 = 45$.)*
</details>

### Q4. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $f: A \to B$ and $g: B \to C$ be functions. Which of the following statements are **ALWAYS TRUE**?
- (A) If $g \circ f$ is injective, then $f$ is injective.
- (B) If $g \circ f$ is injective, then $g$ is injective.
- (C) If $g \circ f$ is surjective, then $g$ is surjective.
- (D) If $g \circ f$ is surjective, then $f$ is surjective.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (A), (C)**
- **(A) True**: If $f(x) = f(y)$, then $g(f(x)) = g(f(y)) \implies x = y$ by injectivity of $g \circ f$.
- **(B) False**: $g$ only needs to be injective on $f(A)$, not all of $B$.
- **(C) True**: For any $c \in C$, $\exists a \in A$ with $g(f(a)) = c$, so $b = f(a) \in B$ satisfies $g(b) = c$.
- **(D) False**: $f$ need not hit all of $B$ for $g(f(A))$ to cover $C$ (e.g., $A=\{1\}, B=\{1,2\}, C=\{1\}, f(1)=1, g(1)=g(2)=1$).
</details>

### Q5. [ORIGINAL PRACTICE — NAT, 1 Mark]
What is the minimum number of ordered pairs that must be added to $R = \{(1, 2), (2, 3), (3, 4)\}$ on $A = \{1, 2, 3, 4\}$ to make $R$ an **equivalence relation**?

<details>
<summary><b>Solution</b></summary>

**Answer: `13`**
Since $R$ connects $1 \to 2 \to 3 \to 4$, the smallest equivalence relation containing $R$ puts all $4$ elements in a single equivalence class $\{1, 2, 3, 4\}$, which is the universal relation $A \times A$ of size $4^2 = 16$.
Since $R$ currently has $3$ pairs, we must add $16 - 3 = \mathbf{13}$ pairs.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q32` | CS 2024 | NAT (1M) | Bijections & Set Cardinality | `2 to 2` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q17` | CS 2025 | MCQ (1M) | Surjective Function Composition Properties | `D` | `PYQ_DATABASE/CS/CS_2025.md` |

## I. Final Revision

### Formula & Property Sheet (for $|A| = n$)

| Quantity | Formula |
| :--- | :--- |
| Power set size $|\mathcal{P}(A)|$ | $2^n$ |
| Total relations on $A$ | $2^{n^2}$ |
| Reflexive relations / Irreflexive relations | $2^{n^2 - n}$ |
| Symmetric relations | $2^{n(n+1)/2}$ |
| Reflexive & Symmetric relations | $2^{n(n-1)/2}$ |
| Antisymmetric relations | $2^n \cdot 3^{n(n-1)/2}$ |
| Asymmetric relations | $3^{n(n-1)/2}$ |
| Equivalence relations on $A$ | $B_n$ (Bell number: $1, 1, 2, 5, 15, 52, \dots$) |
| Total functions $A \to B$ ($|A|=m, |B|=n$) | $n^m$ |
| Injective functions ($m \le n$) | $\frac{n!}{(n-m)!}$ |
| Surjective functions ($m \ge n$) | $\sum_{k=0}^{n} (-1)^k \binom{n}{k} (n-k)^m$ |

### Quick Recall Questions
1. *Can a relation be both symmetric and antisymmetric?* $\rightarrow$ Yes, any subset of the diagonal $\{(a, a) \mid a \in A\}$.
2. *Does symmetric + transitive imply reflexive?* $\rightarrow$ No (an isolated element with no outgoing/incoming edges breaks reflexivity).
3. *What is $B_4$ (number of equivalence relations on 4 elements)?* $\rightarrow 15$.
4. *If $g \circ f$ is onto, which function MUST be onto?* $\rightarrow g$ (the outer function).

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **(MCQ, 1 Mark)** Let $A = \{a, b, c\}$ and $B = \{1, 2\}$. How many elements are in $\mathcal{P}(A \times B)$?
   - (A) $6$
   - (B) $36$
   - (C) $64$
   - (D) $128$

2. **(NAT, 2 Marks)** How many **asymmetric** relations exist on a set of $3$ elements?

3. **(MCQ, 2 Marks)** Let $R$ be a relation on $\{1, 2, 3, 4\}$ defined by $R = \{(1, 1), (2, 2), (3, 3), (4, 4), (1, 2), (2, 1), (3, 4)\}$. What is the minimum number of pairs to add to $R$ to make it an equivalence relation?
   - (A) $0$
   - (B) $1$
   - (C) $2$
   - (D) $3$

4. **(NAT, 2 Marks)** How many injective functions exist from a set of size $3$ to a set of size $5$?

5. **(MSQ, 3 Marks)** Which of the following sets are **countably infinite**?
   - (A) $\mathbb{Q}$ (all rational numbers)
   - (B) $\mathcal{P}(\mathbb{N})$ (power set of natural numbers)
   - (C) $\{0, 1\}^*$ (set of all finite binary strings)
   - (D) $\mathbb{Z} \times \mathbb{Z}$

<details>
<summary><b>Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)**: $|A \times B| = 3 \times 2 = 6$, so $|\mathcal{P}(A \times B)| = 2^6 = 64$.
2. **`27`**: Asymmetric relations on $n = 3$: $3^{n(n-1)/2} = 3^{3(2)/2} = 3^3 = 27$.
3. **(B)**: $R$ is already reflexive and transitive (since $(1,2),(2,1)$ close to $(1,1),(2,2)$ which are present, and $(3,4)$ has no outgoing edge from $4$). It only lacks symmetry for $(3, 4)$, so adding just **`1`** pair $(4, 3)$ makes it an equivalence relation with classes $\{1, 2\}$ and $\{3, 4\}$.
4. **`60`**: $P(5, 3) = 5 \times 4 \times 3 = 60$.
5. **(A), (C), (D)**: $\mathbb{Q}$, $\{0,1\}^*$, and $\mathbb{Z} \times \mathbb{Z}$ are all countably infinite. $\mathcal{P}(\mathbb{N})$ is uncountable by Cantor's theorem.

**Mastery Criterion**: Score $\ge 8/10$ without notes.
</details>

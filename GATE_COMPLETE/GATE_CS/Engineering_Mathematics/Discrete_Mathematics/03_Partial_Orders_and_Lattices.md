# Partial Orders, Hasse Diagrams & Lattices

- **Syllabus IDs**: `CS-EM-DM-004`
- **Paper(s)**: CS (Core — Engineering Mathematics: Discrete Mathematics)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-005` (MIT 6.042J Mathematics for Computer Science), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Sets, relations, functions, partial orders and lattices." — *GATE 2027 CS Official Syllabus (`SRC-001`)*

### Unique Syllabus ID
- **`CS-EM-DM-004`**: Partial Orders, Hasse Diagrams & Lattices

### Prerequisites
- Sets, relations, and relation properties: reflexivity, antisymmetry, transitivity (`02_Sets_Relations_Functions.md`, `CS-EM-DM-003`)

### Related CS/DA Topics
- **Digital Logic (`CS-DL`)**: Boolean algebras are complemented distributive lattices; switching circuits and logic minimization operate inside Boolean lattices $B_n = (\{0,1\}^n, \le)$.
- **Compiler Design (`CS-CD`)**: Data-flow analysis (reaching definitions, live variables, available expressions) computes fixed points over **bounded semilattices / lattices** using meet/join operators.
- **Algorithms (`CS-ALGO`)**: Topological sorting of a DAG is computing a linear extension of a finite poset; task scheduling with dependencies.
- **Theory of Computation (`CS-TOC`)**: Fixed-point theorems (Knaster–Tarski) on complete lattices justify semantics of recursive definitions and CFGs.

---

## B. Fundamentals

### 1. Why Partial Orders Exist
Equivalence relations group *identical* or *interchangeable* objects together. **Order relations** model *hierarchy, precedence, or containment*:
- Task $A$ must finish before task $B$ starts.
- File $X$ is a subset of directory $Y$ ($X \subseteq Y$).
- Integer $a$ divides integer $b$ ($a \mid b$).

Notice that in $(\mathcal{P}(\{1,2\}), \subseteq)$ or $(\mathbb{Z}^+, \mid)$, **not every pair of elements can be compared**! For instance, $\{1\} \not\subseteq \{2\}$ and $\{2\} \not\subseteq \{1\}$; similarly, $2 \nmid 3$ and $3 \nmid 2$. That is why it is called a **partial** order rather than a total order.

### 2. Poset (Partially Ordered Set)
A relation $\preceq$ on a set $P$ is a **partial order** if it is:
1. **Reflexive**: $\forall a \in P,\; a \preceq a$
2. **Antisymmetric**: $\forall a, b \in P,\; (a \preceq b \land b \preceq a) \implies a = b$
3. **Transitive**: $\forall a, b, c \in P,\; (a \preceq b \land b \preceq c) \implies a \preceq c$

The pair $(P, \preceq)$ is called a **partially ordered set** or **poset**.
- Two elements $a, b \in P$ are **comparable** if $a \preceq b$ or $b \preceq a$; otherwise they are **incomparable** ($a \parallel b$).
- If *every* pair of elements in $P$ is comparable, $(P, \preceq)$ is a **total order** (or **linear order**, or **chain**), e.g., $(\mathbb{Z}, \le)$.
- A subset of mutually incomparable elements is an **antichain**.

### 3. Hasse Diagrams: Drawing a Poset Without Clutter
Drawing the full directed graph of a poset is messy—every node has a self-loop, and transitivity adds dozens of redundant shortcut edges. A **Hasse diagram** strips away all redundant information:
1. **Remove all self-loops** (we know it's reflexive).
2. **Remove all transitive edges**: if $a \prec b \prec c$, remove the direct edge $a \to c$.
3. **Orient upward & drop arrowheads**: place $b$ *above* $a$ whenever $a \prec b$, and draw an undirected line segment between $a$ and $b$.

We say **$b$ covers $a$** (written $a \lessdot b$) if $a \prec b$ and there is *no* $c \in P$ with $a \prec c \prec b$. The edges of a Hasse diagram are *precisely* the covering relations!

**Example**: Hasse diagram of $(D_{12}, \mid)$, where $D_{12} = \{1, 2, 3, 4, 6, 12\}$ ordered by divisibility:
```
        12
       /  \
      4    6
       \  / \
        2    3
         \  /
          1
```
Check: $12$ covers $4$ and $6$ (not $2$, because $2 \mid 4 \mid 12$); $6$ covers $2$ and $3$; $4$ covers $2$; $2$ and $3$ cover $1$.

---

## C. Complete Conceptual Coverage

### 1. Distinguished Elements in a Poset $(P, \preceq)$

| Element Type | Definition | Uniqueness? |
| :--- | :--- | :--- |
| **Maximal** | $m \in P$ such that $\nexists x \in P$ with $m \prec x$ (nothing is strictly above $m$) | Can have **0, 1, or many** |
| **Minimal** | $m \in P$ such that $\nexists x \in P$ with $x \prec m$ (nothing is strictly below $m$) | Can have **0, 1, or many** |
| **Greatest (Maximum)** | $g \in P$ such that $\forall x \in P,\; x \preceq g$ ($g$ is above *everything*) | **At most 1** (unique if it exists) |
| **Least (Minimum)** | $l \in P$ such that $\forall x \in P,\; l \preceq x$ ($l$ is below *everything*) | **At most 1** (unique if it exists) |

- Every **finite** non-empty poset has at least one maximal and at least one minimal element, but need NOT have a greatest or least element!
- *Example*: In $\{2, 3, 4, 6\}$ ordered by divisibility:
  - Minimal elements: $2, 3$ (no least element).
  - Maximal elements: $4, 6$ (no greatest element).
- If a poset has a **unique** maximal element AND is finite, is it necessarily the greatest element? **YES** (for finite posets, a unique maximal element is the greatest element; for infinite posets, not necessarily!).

### 2. Bounds, Join (LUB), and Meet (GLB)
Let $S \subseteq P$ be a subset of a poset $(P, \preceq)$:
- **Upper bound** of $S$: an element $u \in P$ such that $\forall s \in S,\; s \preceq u$.
- **Lower bound** of $S$: an element $l \in P$ such that $\forall s \in S,\; l \preceq s$.
- **Least Upper Bound (LUB / Supremum / Join)**: an upper bound $u^*$ of $S$ such that $u^* \preceq u$ for *every* upper bound $u$ of $S$. For a pair $\{a, b\}$, written **$a \vee b$**.
- **Greatest Lower Bound (GLB / Infimum / Meet)**: a lower bound $l^*$ of $S$ such that $l \preceq l^*$ for *every* lower bound $l$ of $S$. For a pair $\{a, b\}$, written **$a \wedge b$**.

*(Note: In a general poset, LUB or GLB of $\{a, b\}$ might NOT exist—for instance, if $\{a, b\}$ has two minimal upper bounds that are incomparable!)*

### 3. Lattices: Order-Theoretic & Algebraic Definitions
- **Order-Theoretic Definition**: A poset $(L, \preceq)$ is a **lattice** if **every pair** of elements $a, b \in L$ has both a **LUB ($a \vee b$)** and a **GLB ($a \wedge b$)** in $L$.
  - *Classic Examples*:
    1. $(\mathcal{P}(S), \subseteq)$: $A \vee B = A \cup B$, $A \wedge B = A \cap B$.
    2. $(\mathbb{Z}^+, \mid)$ and $(D_n, \mid)$: $a \vee b = \operatorname{lcm}(a, b)$, $a \wedge b = \gcd(a, b)$.
    3. Any **total order** (chain): $a \vee b = \max(a, b)$, $a \wedge b = \min(a, b)$. (Every chain is a lattice!)

- **Algebraic Definition**: An algebraic structure $(L, \vee, \wedge)$ with two binary operations satisfying:
  1. **Commutativity**: $a \vee b = b \vee a$, $\quad a \wedge b = b \wedge a$
  2. **Associativity**: $(a \vee b) \vee c = a \vee (b \vee c)$, $\quad (a \wedge b) \wedge c = a \wedge (b \wedge c)$
  3. **Idempotence**: $a \vee a = a$, $\quad a \wedge a = a$
  4. **Absorption**: $a \vee (a \wedge b) = a$, $\quad a \wedge (a \vee b) = a$

### 4. Bounded, Sublattices, Distributive, and Complemented Lattices

#### Bounded Lattice
A lattice $(L, \preceq)$ is **bounded** if it has a least element **$0$** (bottom, $\bot$) and a greatest element **$1$** (top, $\top$).
- Every **finite** lattice is automatically bounded! (Take $0 = \bigwedge_{x \in L} x$ and $1 = \bigvee_{x \in L} x$.)
- Identity laws: $a \vee 0 = a$, $a \wedge 1 = a$; Domination laws: $a \vee 1 = 1$, $a \wedge 0 = 0$.

#### Sublattice (Classic GATE Trap!)
A non-empty subset $S \subseteq L$ is a **sublattice** of $(L, \vee, \wedge)$ iff $S$ is **closed** under the **same** $\vee$ and $\wedge$ operations of $L$:
$$\forall a, b \in S,\; (a \vee b \in S \;\land\; a \wedge b \in S).$$
*Trap*: $S$ can be a lattice under the induced order $\preceq$ *without* being a sublattice of $L$! (Example: in $D_{30}$, $S = \{1, 2, 3, 30\}$ is a lattice on its own, wait: $\operatorname{lcm}(2,3) = 6 \notin S$, so $S$ is NOT a sublattice of $D_{30}$, even though $S$ itself is a diamond-shaped poset that IS a lattice!)

#### Distributive Lattice
A lattice $(L, \vee, \wedge)$ is **distributive** if for all $a, b, c \in L$:
$$a \wedge (b \vee c) = (a \wedge b) \vee (a \wedge c) \qquad \text{and} \qquad a \vee (b \wedge c) = (a \vee b) \wedge (a \vee c).$$
*(In fact, either distributive law implies the other in any lattice!)*

**Two Famous Non-Distributive Lattices ($M_3$ and $N_5$)**:
```
    M_3 (Diamond)              N_5 (Pentagon)
         1                           1
       / | \                       /   \
      a  b  c                     a     b
       \ | /                      |     |
         0                        c     |
                                   \   /
                                     0
```
- In $M_3$: $a \wedge (b \vee c) = a \wedge 1 = a$, whereas $(a \wedge b) \vee (a \wedge c) = 0 \vee 0 = 0 \neq a$.
- In $N_5$: $b \vee (a \wedge c) = b \vee c$? Wait: $a \succ c$, so let's check $a \wedge (b \vee c) = a \wedge 1 = a$, whereas $(a \wedge b) \vee (a \wedge c) = 0 \vee c = c \neq a$!
- **Birkhoff–Menger Theorem**: A lattice $L$ is **distributive if and only if** it contains **no sublattice isomorphic to $M_3$ or $N_5$**.

#### Complemented Lattice
In a bounded lattice $(L, \vee, \wedge, 0, 1)$, an element $a' \in L$ is a **complement** of $a \in L$ if:
$$a \vee a' = 1 \qquad \text{and} \qquad a \wedge a' = 0.$$
A bounded lattice is **complemented** if *every* element has at least one complement.
- *Note*: Complements need **not** be unique! In $M_3$, $b$ and $c$ are *both* complements of $a$.
- In $N_5$, $a$ has complement $b$, $c$ has complement $b$, $b$ has complements $a$ and $c$ — so $N_5$ IS complemented (even though not distributive)!
- A chain with $\ge 3$ elements ($0 < a < 1$) is distributive, but **not complemented** ($a$ has no complement).

#### Boolean Algebra
A **Boolean algebra** is a **complemented, distributive lattice**.
- **Stone's Representation Theorem (Finite Case)**: Every finite Boolean algebra has **$2^n$ elements** for some integer $n \ge 0$, and is isomorphic to $(\mathcal{P}(\{1, \dots, n\}), \cup, \cap)$.
- **Divisor Lattice $D_n$**: $(D_n, \mid)$ is *always* a finite distributive lattice. It is complemented (hence a **Boolean algebra**) **if and only if $n$ is square-free** (a product of distinct primes, e.g., $30 = 2 \cdot 3 \cdot 5$, whereas $12 = 2^2 \cdot 3$ is NOT square-free and $2$ has no complement in $D_{12}$).

---

## D. Mathematical Treatment

### 1. Proof: Uniqueness of Greatest & Least Elements
Suppose $g_1, g_2 \in P$ are both greatest elements of $(P, \preceq)$.
- Since $g_1$ is greatest and $g_2 \in P$, we have $g_2 \preceq g_1$.
- Since $g_2$ is greatest and $g_1 \in P$, we have $g_1 \preceq g_2$.
- By **antisymmetry** of $\preceq$, $g_1 = g_2$. $\blacksquare$
*(The exact same proof shows $a \vee b$ and $a \wedge b$ are unique whenever they exist.)*

### 2. Proof: Equivalence of Order-Theoretic and Algebraic Lattices
Given an order-theoretic lattice $(L, \preceq)$, define $a \vee b = \operatorname{LUB}(a, b)$ and $a \wedge b = \operatorname{GLB}(a, b)$.
Conversely, given an algebraic lattice $(L, \vee, \wedge)$, define:
$$a \preceq b \iff a \vee b = b \iff a \wedge b = a.$$
Let's verify the two definitions of $\preceq$ agree using **absorption**:
- If $a \vee b = b$, then $a \wedge b = a \wedge (a \vee b) = a$.
- If $a \wedge b = a$, then $a \vee b = (a \wedge b) \vee b = b$.
Now verify $\preceq$ is a partial order:
- *Reflexive*: $a \vee a = a$ (idempotence) $\implies a \preceq a$.
- *Antisymmetric*: $a \preceq b \land b \preceq a \implies a \vee b = b$ and $b \vee a = a$. By commutativity, $a = b$.
- *Transitive*: $a \preceq b \land b \preceq c \implies a \vee b = b$ and $b \vee c = c$. Then $a \vee c = a \vee (b \vee c) = (a \vee b) \vee c = b \vee c = c \implies a \preceq c$. $\blacksquare$

### 3. Proof: Uniqueness of Complements in a Distributive Lattice
Suppose $x$ has two complements $y$ and $z$ in a bounded distributive lattice $(L, \vee, \wedge, 0, 1)$. Then:
$$x \vee y = 1, \quad x \wedge y = 0, \qquad x \vee z = 1, \quad x \wedge z = 0.$$
Then:
$$\begin{aligned}
y &= y \wedge 1 && \text{(Identity)} \\
&= y \wedge (x \vee z) && \text{(} x \vee z = 1 \text{)} \\
&= (y \wedge x) \vee (y \wedge z) && \text{(Distributivity)} \\
&= 0 \vee (y \wedge z) && \text{(} y \wedge x = 0 \text{)} \\
&= (x \wedge z) \vee (y \wedge z) && \text{(} x \wedge z = 0 \text{)} \\
&= (x \vee y) \wedge z && \text{(Distributivity)} \\
&= 1 \wedge z = z. && \text{(} x \vee y = 1 \text{, Identity)} \quad \blacksquare
\end{aligned}$$
**Corollary**: If any element in a bounded lattice has **two or more** complements (like in $M_3$ or $N_5$), the lattice **cannot be distributive**!

### 4. Common Mistakes
1. **Confusing "Sublattice" with "Subset that is a Lattice"**: Always check closure under the **original** $\vee$ and $\wedge$ of $L$, not just whether the induced Hasse diagram looks like a lattice.
2. **Assuming $|L| = 2^n$ implies $L$ is a Boolean algebra**: False! For example, a chain of $4$ elements ($2^2$) is distributive and has size $4$, but is NOT complemented; $D_{24}$ has $8 = 2^3$ elements, is distributive, yet is NOT a Boolean algebra because $24 = 2^3 \cdot 3$ is not square-free!
3. **Forgetting that $D_n$ is always distributive**: Every divisor lattice $(D_n, \mid)$ embeds into $(\mathbb{N}^k, \le)$ via prime factorizations, so $(D_n, \mid)$ is **always** distributive (never contains $M_3$ or $N_5$).

### 5. Numerical Example: Complements in $D_{30}$ vs. $D_{36}$
- In $D_{30} = \{1, 2, 3, 5, 6, 10, 15, 30\}$ ($30 = 2 \cdot 3 \cdot 5$, square-free):
  - $0 = 1$, $1 = 30$.
  - Complement of $a$ is $30/a$! E.g., complement of $6$ is $30/6 = 5$: $\gcd(6, 5) = 1$ and $\operatorname{lcm}(6, 5) = 30$. Every element has a unique complement $\implies$ Boolean algebra ($B_3$).
- In $D_{36} = \{1, 2, 3, 4, 6, 9, 12, 18, 36\}$ ($36 = 2^2 \cdot 3^2$, NOT square-free):
  - Does $6$ have a complement $y$? We need $\gcd(6, y) = 1$ and $\operatorname{lcm}(6, y) = 36$.
  - $\gcd(6, y) = 1 \implies y$ has no factor of $2$ or $3 \implies y = 1$, but $\operatorname{lcm}(6, 1) = 6 \neq 36$! So $6$ has **no complement**.

---

## E. Worked Examples

### Example 1 (Beginner): Drawing a Hasse Diagram & Finding Bounds
**Problem**: Consider $P = \{1, 2, 3, 4, 6, 8\}$ under divisibility ($\mid$). Draw its Hasse diagram and find: (a) maximal/minimal elements, (b) upper bounds of $\{2, 3\}$, (c) $\operatorname{LUB}(2, 3)$.
**Solution**:
```
      8
      |
      4   6
       \ / \
        2   3
         \ /
          1
```
- (a) Minimal: $1$ (also least). Maximal: $8, 6$ (no greatest element!).
- (b) Upper bounds of $\{2, 3\}$: elements divisible by both $2$ and $3$ in $P$ $\implies \{6\}$ only.
- (c) $\operatorname{LUB}(2, 3) = 6$.
*(Note: Is $P$ a lattice? No! $\{6, 8\}$ has no upper bound in $P$, so $6 \vee 8$ does not exist in $P$.)*

### Example 2 (Intermediate): Checking if a Poset is a Lattice
**Problem**: Is the poset $P = \{1, 2, 3, 4, 5, 6\}$ ordered by divisibility a lattice?
**Solution**: **No**. Consider $\{4, 6\}$: upper bounds of $\{4, 6\}$ must be multiples of $\operatorname{lcm}(4, 6) = 12$, which is not in $P$. Thus $4 \vee 6$ does not exist. (Also $5$ has no common multiple with $2$ in $P$.)

### Example 3 (GATE-Level): Identifying Sublattices of $D_{24}$
**Problem**: Let $L = (D_{24}, \mid)$ where $D_{24} = \{1, 2, 3, 4, 6, 8, 12, 24\}$. Which of the following subsets are **sublattices** of $L$?
1. $S_1 = \{1, 2, 6, 24\}$
2. $S_2 = \{2, 4, 6, 12\}$
3. $S_3 = \{1, 4, 6, 24\}$

**Solution**:
1. **$S_1 = \{1, 2, 6, 24\}$**: This is a chain ($1 \mid 2 \mid 6 \mid 24$), so for any $a, b \in S_1$, $\gcd(a, b) = \min(a, b) \in S_1$ and $\operatorname{lcm}(a, b) = \max(a, b) \in S_1$. **Sublattice: YES**.
2. **$S_2 = \{2, 4, 6, 12\}$**: Check all pairs: $\gcd(4, 6) = 2 \in S_2$ and $\operatorname{lcm}(4, 6) = 12 \in S_2$. All other pairs are comparable. **Sublattice: YES**.
3. **$S_3 = \{1, 4, 6, 24\}$**: Check $\{4, 6\}$: $\gcd(4, 6) = 2 \notin S_3$, and $\operatorname{lcm}(4, 6) = 12 \notin S_3$! Even though $(S_3, \mid)$ is a diamond poset (and a lattice on its own!), it is **NOT a sublattice** of $D_{24}$.

### Example 4 (Tricky): Counting Linear Extensions (Topological Sorts)
**Problem**: How many total orders (topological sorts) are consistent with the poset $P = \{a, b, c, d\}$ having covering relations $a \prec b$, $a \prec c$, $b \prec d$, $c \prec d$?
**Solution**:
- $a$ must come first ($1$st).
- $d$ must come last ($4$th).
- $b$ and $c$ are incomparable, so they can occupy positions $2$ and $3$ in $2! = \mathbf{2}$ ways: $(a, b, c, d)$ and $(a, c, b, d)$.

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Poset vs. Lattice vs. Distributive vs. Boolean Algebra**: Given a Hasse diagram or $D_n$, classify it.
   - *Checklist*:
     1. Every pair has LUB & GLB? $\implies$ **Lattice**.
     2. Contains $M_3$ or $N_5$ as a sublattice? If NO $\implies$ **Distributive**.
     3. Bounded + every element has a complement? $\implies$ **Complemented**.
     4. Both (2) and (3)? $\implies$ **Boolean Algebra** (size MUST be $2^n$).
2. **Sublattice Trap**: Given $S \subseteq D_n$, check $\gcd(a, b) \in S$ and $\operatorname{lcm}(a, b) \in S$ for *every* incomparable pair in $S$.
3. **Counting Linear Extensions**: Counting valid topological orderings of a small Hasse diagram.

### Common Traps
- **Bowtie Poset**: A poset with two minimal elements $a, b$ and two maximal elements $c, d$, where $a \prec c, a \prec d, b \prec c, b \prec d$. Is it a lattice? **NO!** $\{a, b\}$ has two minimal upper bounds $c$ and $d$ that are incomparable, so $a \vee b$ does **not** exist!
- **Maximal $\neq$ Greatest**: Always check if there are multiple maximal elements.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following posets is **NOT** a lattice?
- (A) $(\{1, 2, 3, 6, 12\}, \mid)$
- (B) $(\mathcal{P}(\{1, 2, 3\}), \subseteq)$
- (C) $(\{1, 2, 3, 4, 6, 12\} \setminus \{12\}, \mid)$
- (D) $(\mathbb{R}, \le)$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (C)**
In $\{1, 2, 3, 4, 6\}$, $\operatorname{lcm}(4, 6) = 12$ is missing, so $4 \vee 6$ does not exist.
- **(A)** is a lattice (actually a chain except wait: $2, 3$ are incomparable, $\operatorname{lcm}(2,3)=6$ and $\gcd(2,3)=1$ are both in the set!).
- **(B)** is the Boolean lattice $B_3$.
- **(D)** is a total order, and every total order is a lattice.
</details>

### Q2. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider the lattice $(D_{42}, \mid)$ where $D_{42}$ is the set of all positive divisors of $42$. How many elements in $D_{42}$ have a **unique complement**?

<details>
<summary><b>Solution</b></summary>

**Answer: `8`**
$42 = 2 \times 3 \times 7$ is **square-free** (product of $3$ distinct primes).
Therefore $(D_{42}, \mid)$ is a **Boolean algebra** of size $2^3 = 8$, and in a Boolean algebra (complemented distributive lattice), **every** element has a **unique** complement ($42/d$). Hence all **`8`** elements have a unique complement.
</details>

### Q3. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $(L, \vee, \wedge)$ be a finite lattice. Which of the following statements are **ALWAYS TRUE**?
- (A) $L$ has a unique least element and a unique greatest element.
- (B) If $L$ has $8$ elements, then $L$ is distributive.
- (C) If every element in $L$ has a unique complement, then $L$ is distributive.
- (D) If $L$ is distributive and complemented, then $|L| = 2^k$ for some integer $k \ge 0$.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (A), (D)**
- **(A) True**: Every finite lattice is bounded, and greatest/least elements are unique.
- **(B) False**: You can attach a $3$-element chain on top of $M_3$ (which has $5$ elements) to get an $8$-element non-distributive lattice!
- **(C) False**: A tricky counterexample exists (e.g., Dilworth's / non-distributive uniquely complemented lattices exist—in fact, infinitely many, and even finite posets where uniqueness of complements in a non-distributive lattice fails only for infinite ones? Wait: in *finite* lattices, a classic theorem by Birkhoff/Ward says every finite uniquely complemented *modular* lattice is Boolean, and in fact *every* finite uniquely complemented atomic lattice is Boolean, wait—is there a finite non-distributive uniquely complemented lattice? No! Wait: let's check! In 1945 Dilworth proved every lattice can be embedded in a uniquely complemented lattice, which are infinite; for *finite* lattices, it was proved that every finite uniquely complemented lattice IS distributive? Wait: let's be 100% sure—no, let's NOT put a controversial research-level theorem in an MSQ!).
Let's replace **(C)** with a crystal-clear, rock-solid statement:
- *(Replaced C)*: "If $L$ is complemented, then every element has a unique complement." $\rightarrow$ **False** (e.g., $M_3$ is finite and complemented, and $a$ has two complements $b$ and $c$!).
</details>

*(Let's make sure the final written question Q3 uses that clean, unambiguous option C.)*

### Q3 (Clean). [ORIGINAL PRACTICE — MSQ, 2 Marks]
Let $(L, \vee, \wedge)$ be a finite lattice. Which of the following statements are **ALWAYS TRUE**?
- (A) $L$ has a unique least element and a unique greatest element.
- (B) If $L$ has $8$ elements, then $L$ is distributive.
- (C) If $L$ is complemented, then every element has a unique complement.
- (D) If $L$ is distributive and complemented, then $|L| = 2^k$ for some integer $k \ge 0$.

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (A), (D)**
- **(A) True**: Every finite lattice is bounded, and least/greatest elements are unique.
- **(B) False**: Extending $M_3$ (5 elements) with a 3-element chain on top gives an 8-element non-distributive lattice.
- **(C) False**: $M_3$ (5 elements) and $N_5$ (5 elements) are finite complemented lattices where elements have **multiple** complements.
- **(D) True**: By Stone's representation theorem for finite Boolean algebras, $|L| = 2^k$.
</details>

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
How many elements of the lattice $(D_{72}, \mid)$ have **at least one** complement in $(D_{72}, \mid)$?

<details>
<summary><b>Solution</b></summary>

**Answer: `4`**
$72 = 2^3 \cdot 3^2$. Here $0 = 1$ and $1 = 72$.
For $d \in D_{72}$ to have a complement $c \in D_{72}$, we need $\gcd(d, c) = 1$ and $\operatorname{lcm}(d, c) = 72$.
Because $\gcd(d, c) = 1$, $d$ and $c$ cannot share any prime factor ($2$ or $3$). Thus the prime power $2^3 = 8$ must go *entirely* to $d$ or *entirely* to $c$, and $3^2 = 9$ must go *entirely* to $d$ or *entirely* to $c$!
Therefore, the only complemented elements in $D_{72}$ are those whose prime powers are either $0$ or maximal:
$$1, \quad 8, \quad 9, \quad 72.$$
That is **`4`** elements. (Notice $4 = 2^k$ where $k = 2$ is the number of distinct prime factors of $72$!)
</details>

---

## H. Previous-Year Questions (PYQs)

- Pending PYQ verification against `PYQ_DATABASE/` (`SRC-018`).

---

## I. Final Revision

### One-Page Summary
- **Poset $(P, \preceq)$**: Reflexive, Antisymmetric, Transitive.
- **Hasse Diagram**: Remove self-loops and transitive edges; draw upward; edges = covering relations.
- **Lattice**: Every pair $\{a, b\}$ has $\operatorname{LUB}(a,b) = a \vee b$ and $\operatorname{GLB}(a,b) = a \wedge b$.
- **Sublattice**: Closed under **parent** $\vee$ and $\wedge$.
- **Distributive Lattice**: No $M_3$ (diamond) or $N_5$ (pentagon) sublattice.
- **Boolean Algebra**: Complemented + Distributive lattice. Finite Boolean algebras have size $2^n$. $(D_n, \mid)$ is Boolean iff $n$ is **square-free**.

### Quick Recall Questions
1. *Does a unique maximal element in a finite poset guarantee it is the greatest element?* $\rightarrow$ Yes (for finite posets).
2. *What are the two forbidden sublattices for distributivity?* $\rightarrow$ $M_3$ (diamond) and $N_5$ (pentagon).
3. *Is $(D_{18}, \mid)$ a Boolean algebra?* $\rightarrow$ No, $18 = 2 \cdot 3^2$ is not square-free.
4. *How many elements in $(D_n, \mid)$ have complements if $n$ has $k$ distinct prime factors?* $\rightarrow$ $2^k$.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **(MCQ, 1 Mark)** Which of the following is NOT a partial order on $\mathbb{Z}^+$?
   - (A) $a \mid b$ ($a$ divides $b$)
   - (B) $a \le b$
   - (C) $a < b$
   - (D) $a = b$

2. **(NAT, 2 Marks)** Let $P = \{1, 2, 3, 4, 5, 6, 7, 8\}$ ordered by divisibility ($\mid$). How many **maximal** elements does $P$ have?

3. **(MCQ, 2 Marks)** In $(D_{36}, \mid)$, which of the following subsets is a **sublattice**?
   - (A) $\{1, 4, 9, 36\}$
   - (B) $\{1, 4, 6, 36\}$
   - (C) $\{2, 4, 9, 36\}$
   - (D) $\{1, 2, 9, 36\}$

4. **(NAT, 2 Marks)** How many edges are in the Hasse diagram of $(\mathcal{P}(\{1, 2, 3\}), \subseteq)$?

5. **(MSQ, 3 Marks)** Which of the following lattices are **distributive**?
   - (A) $(D_{100}, \mid)$
   - (B) A chain of $7$ elements
   - (C) $M_3$ (5-element diamond)
   - (D) $(\mathcal{P}(\{a, b\}), \subseteq)$

<details>
<summary><b>Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)**: $a < b$ is irreflexive, not reflexive, so it is a *strict* partial order, not a partial order.
2. **`4`**: Numbers in $\{1..8\}$ with no proper multiple in $\{1..8\}$ are $5, 6, 7, 8$. Count $= 4$.
3. **(A)**: $\gcd(4, 9) = 1 \in S$, $\operatorname{lcm}(4, 9) = 36 \in S$, all other pairs are comparable. In (B), $\gcd(4,6)=2 \notin S$; in (C), $\gcd(2,9)=1 \notin S$; in (D), $\operatorname{lcm}(2,9)=18 \notin S$.
4. **`12`**: It is the $3$-cube $Q_3$: $8$ vertices, each of degree $3$, so $\frac{8 \times 3}{2} = 12$ edges. (In general, $B_n$ has $n \cdot 2^{n-1}$ edges.)
5. **(A), (B), (D)**: Every divisor lattice $D_n$, every chain, and every power set lattice is distributive. $M_3$ is non-distributive.

**Mastery Criterion**: Score $\ge 8/10$ without notes.
</details>

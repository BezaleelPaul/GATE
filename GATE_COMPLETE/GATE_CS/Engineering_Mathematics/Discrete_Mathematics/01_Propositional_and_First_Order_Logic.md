# Propositional and First-Order Logic

- **Syllabus IDs**: `CS-EM-DM-001`, `CS-EM-DM-002`
- **Paper(s)**: CS (Core — Engineering Mathematics: Discrete Mathematics)
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-005` (MIT 6.042J Mathematics for Computer Science), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording
> "Propositional and first order logic." — *GATE 2027 CS Official Syllabus (`SRC-001`)*

### Unique Syllabus IDs
- **`CS-EM-DM-001`**: Propositional Logic, Equivalences & Inference
- **`CS-EM-DM-002`**: First-Order (Predicate) Logic, Quantifiers & Validity

### Prerequisites
- Basic set notation (element membership $x \in S$, subsets, Cartesian products)
- Basic algebra and familiarity with mathematical proofs (direct proof, contradiction, counterexample)

### Related CS/DA Topics
- **Digital Logic (`CS-DL`)**: Boolean algebra, truth tables, logic gates ($\text{AND}, \text{OR}, \text{NOT}, \text{NAND}, \text{NOR}, \text{XOR}$), canonical SOP/POS forms (which are directly PDNF and PCNF), and functional completeness.
- **Theory of Computation (`CS-TOC`)**: Decidability and semi-decidability (propositional satisfiability SAT is NP-complete and decidable; First-Order Logic validity is semi-decidable / recursively enumerable, not decidable by Church–Turing's theorem).
- **Databases (`CS-DBMS`)**: Relational Calculus (Tuple Relational Calculus and Domain Relational Calculus use first-order predicate formulas with $\forall, \exists$); SQL `WHERE`, `EXISTS`, `NOT EXISTS`, and `ALL` semantics.
- **Artificial Intelligence (`DA-AI`)**: Propositional & First-Order Knowledge Representation, Resolution refutation, Unification, and SAT solvers. *(Note: GATE CS tests formal equivalence, quantifier negation, validity/satisfiability, and inference rigorously, whereas GATE DA focuses more on AI knowledge representation and resolution.)*

---

## B. Fundamentals

### 1. Why Logic Exists in Computer Science
In everyday English, sentences are ambiguous: *"Every student loves some course"* could mean there is one universally beloved course, or that each student has at least one course they love. In hardware design, compiler optimization, database query planning, and formal verification, ambiguity is fatal. **Formal logic** provides a mathematical language with:
1. **Unambiguous syntax** (exact rules for forming valid expressions), and
2. **Exact semantics** (a mechanical way to determine truth or falsity).

### 2. Propositions and Truth Values
A **proposition** (or **atomic statement**) is a declarative sentence that is either **True ($\mathbf{T}$ or $1$)** or **False ($\mathbf{F}$ or $0$)**, never both and never neither.

- *Propositions*: "$2 + 3 = 5$" ($\mathbf{T}$), "Every prime number is odd" ($\mathbf{F}$, since $2$ is prime), "There are infinitely many twin primes" (unknown to us, yet objectively either $\mathbf{T}$ or $\mathbf{F}$).
- *Not propositions*: "What time is it?" (question), "Close the door!" (command), "$x + 1 = 5$" (open sentence — truth depends on $x$), "This sentence is false" (paradox — cannot be consistently assigned $\mathbf{T}$ or $\mathbf{F}$).

Propositional variables ($p, q, r, \dots$) represent arbitrary propositions. Compound propositions are built using **logical connectives**.

### 3. Logical Connectives and Intuition

| Connective | Symbol | Name | Meaning / Intuition | Falsehood / Truth Condition |
| :--- | :---: | :--- | :--- | :--- |
| Negation | $\neg p$ | NOT | Opposite truth value of $p$ | $\mathbf{T}$ iff $p$ is $\mathbf{F}$ |
| Conjunction | $p \land q$ | AND | Both $p$ and $q$ hold | $\mathbf{T}$ iff both $p, q$ are $\mathbf{T}$ |
| Disjunction | $p \lor q$ | OR | At least one of $p, q$ holds (inclusive) | $\mathbf{F}$ iff both $p, q$ are $\mathbf{F}$ |
| Exclusive OR | $p \oplus q$ | XOR | Exactly one of $p, q$ holds | $\mathbf{T}$ iff $p \neq q$ |
| Implication | $p \to q$ | IF–THEN | "If $p$, then $q$" (a promise/contract) | $\mathbf{F}$ **only** when $p$ is $\mathbf{T}$ and $q$ is $\mathbf{F}$ |
| Biconditional | $p \leftrightarrow q$ | IFF | "$p$ if and only if $q$" | $\mathbf{T}$ iff $p$ and $q$ have the **same** truth value |

#### Why is $p \to q$ True when $p$ is False? (Vacuous Truth)
Think of $p \to q$ as a **promise**: *"If it rains ($p$), I will carry an umbrella ($q$)."*
- If it rains ($\mathbf{T}$) and I carry an umbrella ($\mathbf{T}$): promise kept ($\mathbf{T}$).
- If it rains ($\mathbf{T}$) and I do *not* carry an umbrella ($\mathbf{F}$): promise **broken** ($\mathbf{F}$).
- If it does *not* rain ($\mathbf{F}$): regardless of whether I carry an umbrella or not, you cannot accuse me of breaking my promise! So the implication is **vacuously true** ($\mathbf{T}$).

In $p \to q$, $p$ is the **antecedent** (hypothesis/sufficient condition) and $q$ is the **consequent** (conclusion/necessary condition).

### 4. Truth Table of Basic Connectives

| $p$ | $q$ | $\neg p$ | $p \land q$ | $p \lor q$ | $p \oplus q$ | $p \to q$ | $p \leftrightarrow q$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ |
| $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{F}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{F}$ |
| $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{T}$ | $\mathbf{F}$ |
| $\mathbf{F}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{F}$ | $\mathbf{F}$ | $\mathbf{F}$ | $\mathbf{T}$ | $\mathbf{T}$ |

### 5. First-Order Logic (Predicate Logic): Why Propositional Logic Isn't Enough
Propositional logic cannot look *inside* a statement. Consider:
1. All humans are mortal.
2. Socrates is human.
3. Therefore, Socrates is mortal.

In propositional logic, these are three unrelated variables $p, q, r$, and $(p \land q) \to r$ is **not** a tautology! We need **First-Order Logic (FOL)** to talk about:
- **Objects** in a **domain of discourse** $D$ (e.g., $\mathbb{Z}$, $\mathbb{R}$, all people),
- **Predicates** $P(x), Q(x, y)$: functions mapping objects to $\{\mathbf{T}, \mathbf{F}\}$ (e.g., $\text{Human}(x)$),
- **Functions** $f(x)$: mapping objects to objects (e.g., $\text{father}(x)$, $x + 1$),
- **Quantifiers**:
  - **Universal Quantifier ($\forall x\, P(x)$)**: "$P(x)$ is true for *every* $x \in D$." (Acts like a giant $\land$ over all elements of $D$.)
  - **Existential Quantifier ($\exists x\, P(x)$)**: "There is *at least one* $x \in D$ such that $P(x)$ is true." (Acts like a giant $\lor$ over all elements of $D$.)

---

## C. Complete Conceptual Coverage

### Part 1: Propositional Logic (`CS-EM-DM-001`)

#### 1. Precedence of Connectives
From highest to lowest precedence (parentheses override):
$$\neg \quad > \quad \land \quad > \quad \lor \quad > \quad \to \quad > \quad \leftrightarrow$$
*(Note: $\to$ is right-associative in standard logic: $p \to q \to r$ means $p \to (q \to r)$, though GATE usually parenthesizes explicitly.)*

#### 2. Semantic Classifications of Formulas
Let $\phi$ be a propositional formula over variables $p_1, \dots, p_n$:
- **Tautology (Valid)**: $\phi$ evaluates to $\mathbf{T}$ under **all** $2^n$ truth assignments. (Notation: $\models \phi$.)
- **Contradiction (Unsatisfiable)**: $\phi$ evaluates to $\mathbf{F}$ under **all** $2^n$ truth assignments.
- **Contingency**: $\phi$ is $\mathbf{T}$ under at least one assignment and $\mathbf{F}$ under at least one assignment.
- **Satisfiable**: $\phi$ evaluates to $\mathbf{T}$ under **at least one** truth assignment (so $\text{Satisfiable} = \text{Tautology} \cup \text{Contingency}$).

**Crucial Duality**:
$$\phi \text{ is a tautology} \iff \neg \phi \text{ is unsatisfiable (a contradiction)}.$$

#### 3. Converse, Inverse, and Contrapositive
For an implication $p \to q$:
- **Converse**: $q \to p$ (NOT equivalent to $p \to q$)
- **Inverse**: $\neg p \to \neg q$ (NOT equivalent to $p \to q$, but equivalent to the converse!)
- **Contrapositive**: $\neg q \to \neg p$ (**Logically equivalent** to $p \to q$)

#### 4. Logical Equivalence ($\equiv$)
Two formulas $\phi$ and $\psi$ are logically equivalent ($\phi \equiv \psi$) iff $\phi \leftrightarrow \psi$ is a tautology (they have identical truth tables).

**Fundamental Laws of Logical Equivalence**:
1. **Identity**: $p \land \mathbf{T} \equiv p$, $\quad p \lor \mathbf{F} \equiv p$
2. **Domination**: $p \lor \mathbf{T} \equiv \mathbf{T}$, $\quad p \land \mathbf{F} \equiv \mathbf{F}$
3. **Idempotence**: $p \land p \equiv p$, $\quad p \lor p \equiv p$
4. **Double Negation**: $\neg(\neg p) \equiv p$
5. **Commutativity**: $p \land q \equiv q \land p$, $\quad p \lor q \equiv q \lor p$
6. **Associativity**: $(p \land q) \land r \equiv p \land (q \land r)$, $\quad (p \lor q) \lor r \equiv p \lor (q \lor r)$
7. **Distributivity**:
   - $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$
   - $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$
8. **De Morgan's Laws**:
   - $\neg(p \land q) \equiv \neg p \lor \neg q$
   - $\neg(p \lor q) \equiv \neg p \land \neg q$
9. **Absorption**:
   - $p \lor (p \land q) \equiv p$
   - $p \land (p \lor q) \equiv p$
10. **Negation (Complement)**: $p \lor \neg p \equiv \mathbf{T}$, $\quad p \land \neg p \equiv \mathbf{F}$
11. **Implication Elimination**: $p \to q \equiv \neg p \lor q$
12. **Biconditional Elimination**: $p \leftrightarrow q \equiv (p \to q) \land (q \to p) \equiv (p \land q) \lor (\neg p \land \neg q)$
13. **Exportation Law**: $(p \land q) \to r \equiv p \to (q \to r)$

#### 5. Normal Forms (CNF, DNF, PCNF, PDNF)
- **Literal**: A propositional variable $p$ or its negation $\neg p$.
- **Disjunctive Normal Form (DNF)**: A disjunction ($\lor$) of conjunctions ($\land$) of literals, e.g., $(p \land \neg q) \lor (\neg p \land r)$.
- **Conjunctive Normal Form (CNF)**: A conjunction ($\land$) of disjunctions ($\lor$) of literals, e.g., $(p \lor \neg q) \land (\neg p \lor r)$.
- **Principal DNF (PDNF / Sum of Minterms)**: Every term (minterm) contains *all* $n$ variables, each appearing either unnegated or negated, corresponding to rows where the formula is $\mathbf{T}$.
- **Principal CNF (PCNF / Product of Maxterms)**: Every clause (maxterm) contains *all* $n$ variables, corresponding to rows where the formula is $\mathbf{F}$.

#### 6. Functional Completeness
A set of connectives $S$ is **functionally complete** if every possible Boolean function $f: \{\mathbf{T}, \mathbf{F}\}^n \to \{\mathbf{T}, \mathbf{F}\}$ can be expressed using only connectives from $S$.
- Complete sets: $\{\neg, \land\}$, $\{\neg, \lor\}$, $\{\neg, \to\}$, $\{\uparrow\}$ (**NAND**, Sheffer stroke: $p \uparrow q \equiv \neg(p \land q)$), $\{\downarrow\}$ (**NOR**, Peirce arrow: $p \downarrow q \equiv \neg(p \lor q)$).
- Incomplete sets (and why):
  - $\{\land, \lor\}$: **Monotone** (cannot produce $\mathbf{F}$ from all-$\mathbf{T}$ inputs, nor $\neg p$).
  - $\{\land, \lor, \to\}$: **Truth-preserving** (when all inputs are $\mathbf{T}$, output is always $\mathbf{T}$, so cannot express $\neg p$).
  - $\{\neg, \oplus, \leftrightarrow\}$: **Affine / Linear** (every expressible function is linear over $\mathbb{F}_2$, so cannot express $p \land q$).

#### 7. Rules of Inference & Logical Consequence ($\models$)
An argument with premises $P_1, P_2, \dots, P_k$ and conclusion $C$ is **valid** (written $P_1, \dots, P_k \models C$) iff $(P_1 \land P_2 \land \dots \land P_k) \to C$ is a tautology.

| Rule Name | Premises | Conclusion |
| :--- | :--- | :--- |
| **Modus Ponens** | $p, \; p \to q$ | $q$ |
| **Modus Tollens** | $\neg q, \; p \to q$ | $\neg p$ |
| **Hypothetical Syllogism** | $p \to q, \; q \to r$ | $p \to r$ |
| **Disjunctive Syllogism** | $p \lor q, \; \neg p$ | $q$ |
| **Addition** | $p$ | $p \lor q$ |
| **Simplification** | $p \land q$ | $p$ |
| **Resolution** | $p \lor q, \; \neg p \lor r$ | $q \lor r$ |

---

### Part 2: First-Order Logic (`CS-EM-DM-002`)

#### 1. Syntax: Terms, Atomic Formulas, Scope, Free vs. Bound Variables
- **Terms** denote objects: constants ($c$), variables ($x$), or functions applied to terms ($f(t_1, \dots, t_k)$).
- **Atomic formulas** denote truth values: $P(t_1, \dots, t_k)$ or $t_1 = t_2$.
- **Scope & Binding**: In $\forall x\, \phi$ or $\exists x\, \phi$, $\phi$ is the **scope** of the quantifier. Any occurrence of $x$ inside $\phi$ (unless captured by an inner quantifier on $x$) is **bound**; any variable not bound by an enclosing quantifier is **free**.
  - Example: In $\forall x\, (P(x, y) \to \exists y\, Q(x, y))$, $x$ is bound everywhere; the first $y$ in $P(x,y)$ is **free**, while the second $y$ in $Q(x,y)$ is **bound** by $\exists y$.
- A formula with **no free variables** is a **sentence** (closed formula). Only sentences have a definite truth value in a given interpretation!

#### 2. Quantifier Negation (Generalized De Morgan's Laws)
$$\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$$
$$\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$$
**Intuition**: To disprove "Everyone passed" ($\neg \forall x\, \text{Pass}(x)$), you don't need everyone to fail—you just need *at least one* person who did not pass ($\exists x\, \neg \text{Pass}(x)$).

#### 3. Quantifier Order & Nesting
For two quantifiers of the **same** type, order does not matter:
$$\forall x \forall y\, P(x, y) \equiv \forall y \forall x\, P(x, y), \qquad \exists x \exists y\, P(x, y) \equiv \exists y \exists x\, P(x, y).$$
For **mixed** quantifiers, order is critical:
$$\exists y \forall x\, P(x, y) \;\models\; \forall x \exists y\, P(x, y), \quad \text{but the converse is FALSE!}$$
- **Example ($D = \mathbb{Z}$, $P(x, y) : x < y$)**:
  - $\forall x \exists y\, (x < y)$: "For every integer $x$, there is a larger integer $y$ (e.g., $y = x+1$)." $\rightarrow$ **True**.
  - $\exists y \forall x\, (x < y)$: "There is a single integer $y$ larger than *every* integer $x$." $\rightarrow$ **False** (no largest integer).

#### 4. Distribution of Quantifiers over $\land$ and $\lor$
This is one of the most heavily tested areas in GATE CS:

| Equivalence / Implication | Status | Why? |
| :--- | :---: | :--- |
| $\forall x\, (P(x) \land Q(x)) \equiv \forall x\, P(x) \land \forall x\, Q(x)$ | **Equivalent** | $\forall$ is a big $\land$, and $\land$ commutes/associates. |
| $\exists x\, (P(x) \lor Q(x)) \equiv \exists x\, P(x) \lor \exists x\, Q(x)$ | **Equivalent** | $\exists$ is a big $\lor$, and $\lor$ commutes/associates. |
| $\forall x\, P(x) \lor \forall x\, Q(x) \implies \forall x\, (P(x) \lor Q(x))$ | **One-way only!** | Converse fails: over $\mathbb{Z}$, every integer is even or odd, $\forall x\, (\text{Even}(x) \lor \text{Odd}(x))$ is $\mathbf{T}$, but $(\forall x\,\text{Even}(x)) \lor (\forall x\,\text{Odd}(x))$ is $\mathbf{F}$. |
| $\exists x\, (P(x) \land Q(x)) \implies \exists x\, P(x) \land \exists x\, Q(x)$ | **One-way only!** | Converse fails: $\exists x\,\text{Even}(x) \land \exists x\,\text{Odd}(x)$ is $\mathbf{T}$, but $\exists x\, (\text{Even}(x) \land \text{Odd}(x))$ is $\mathbf{F}$. |

#### 5. Shifting Quantifiers Over Variable-Free Formulas
If $Q$ has **no free occurrence of $x$** (and the domain $D$ is non-empty, which is standard in FOL):
- $\forall x\, (P(x) \lor Q) \equiv (\forall x\, P(x)) \lor Q$
- $\exists x\, (P(x) \land Q) \equiv (\exists x\, P(x)) \land Q$
- **Watch out for $\to$ (Implication)**:
  - $\forall x\, (Q \to P(x)) \equiv Q \to \forall x\, P(x)$
  - $\exists x\, (Q \to P(x)) \equiv Q \to \exists x\, P(x)$
  - $(\forall x\, P(x)) \to Q \equiv \exists x\, (P(x) \to Q)$ *(quantifier flips!)*
  - $(\exists x\, P(x)) \to Q \equiv \forall x\, (P(x) \to Q)$ *(quantifier flips!)*

#### 6. Translating English to FOL (The Golden Rules)
1. **"All $A$ are $B$" / "Every $A$ is $B$"**: Use $\to$, NEVER $\land$:
   $$\forall x\, (A(x) \to B(x)).$$
   *(Trap: $\forall x\, (A(x) \land B(x))$ claims that **everything in the entire universe** is both $A$ and $B$!)*
2. **"Some $A$ is $B$" / "There exists an $A$ that is $B$"**: Use $\land$, NEVER $\to$:
   $$\exists x\, (A(x) \land B(x)).$$
   *(Trap: $\exists x\, (A(x) \to B(x))$ is vacuously true if there is just **one** object in the universe that is NOT $A$!)*
3. **Uniqueness ($\exists! x\, P(x)$ — "There is exactly one $x$ such that $P(x)$")**:
   $$\exists x\, \big(P(x) \land \forall y\, (P(y) \to y = x)\big).$$
4. **Domain-Independent Validity**:
   An FOL formula is **valid** iff it is true in **every** non-empty domain $D$ and **every** interpretation of its predicates/functions. It is **satisfiable** iff there exists *at least one* non-empty domain and interpretation making it true.

---

## D. Mathematical Treatment

### 1. Counting Boolean Functions and Normal Forms
Suppose we have $n$ propositional variables $p_1, p_2, \dots, p_n$.
- Each variable has $2$ possible truth values ($\mathbf{T}$ or $\mathbf{F}$).
- By the product rule, there are $2^n$ distinct truth assignments (rows in the truth table).
- A Boolean function $f: \{\mathbf{T}, \mathbf{F}\}^n \to \{\mathbf{T}, \mathbf{F}\}$ assigns $\mathbf{T}$ or $\mathbf{F}$ independently to each of the $2^n$ rows.
- Therefore, the total number of logically inequivalent propositions (Boolean functions) on $n$ variables is:
  $$N(n) = 2^{2^n}.$$
  - For $n = 1$: $2^{2^1} = 4$ ($\mathbf{T}, \mathbf{F}, p, \neg p$).
  - For $n = 2$: $2^{2^2} = 16$ (all 16 binary connectives).
  - For $n = 3$: $2^{2^3} = 256$.

### 2. Derivation of Implication Shifting with Quantifiers
Let's derive $(\exists x\, P(x)) \to Q \equiv \forall x\, (P(x) \to Q)$ (assuming $x$ is not free in $Q$) step-by-step:
$$\begin{aligned}
(\exists x\, P(x)) \to Q &\equiv \neg(\exists x\, P(x)) \lor Q && \text{(Implication Elimination)} \\
&\equiv (\forall x\, \neg P(x)) \lor Q && \text{(Quantifier Negation)} \\
&\equiv \forall x\, (\neg P(x) \lor Q) && \text{(Shift } \lor Q \text{ inside } \forall x\text{, since } x \text{ not free in } Q\text{)} \\
&\equiv \forall x\, (P(x) \to Q) && \text{(Implication Elimination)}
\end{aligned}$$
Similarly, $(\forall x\, P(x)) \to Q \equiv \neg(\forall x\, P(x)) \lor Q \equiv (\exists x\, \neg P(x)) \lor Q \equiv \exists x\, (\neg P(x) \lor Q) \equiv \exists x\, (P(x) \to Q)$.

### 3. Derivation of Resolution Rule & Refutation Completeness
Given two clauses $C_1 = (p \lor A)$ and $C_2 = (\neg p \lor B)$, where $A$ and $B$ are disjunctions of literals:
- Case 1: $p$ is $\mathbf{T}$. Then $\neg p$ is $\mathbf{F}$. Since $C_2 = \neg p \lor B$ is $\mathbf{T}$, $B$ must be $\mathbf{T}$, so $A \lor B$ is $\mathbf{T}$.
- Case 2: $p$ is $\mathbf{F}$. Since $C_1 = p \lor A$ is $\mathbf{T}$, $A$ must be $\mathbf{T}$, so $A \lor B$ is $\mathbf{T}$.
In both cases, $A \lor B$ (the **resolvent**) is $\mathbf{T}$. Thus $(p \lor A) \land (\neg p \lor B) \models (A \lor B)$.
To prove $P_1, \dots, P_k \models C$ by **resolution refutation**, convert $P_1 \land \dots \land P_k \land \neg C$ to CNF and repeatedly apply resolution until the **empty clause ($\square$, representing $\mathbf{F}$)** is derived.

### 4. Common Mistakes
1. **Confusing $p \to q$ with $q \to p$**: Saying "If $x > 4$, then $x > 2$" is true, but its converse "If $x > 2$, then $x > 4$" is false (take $x = 3$).
2. **Negating an implication incorrectly**: $\neg(p \to q)$ is **NOT** $\neg p \to \neg q$ or $p \to \neg q$!
   $$\neg(p \to q) \equiv \neg(\neg p \lor q) \equiv p \land \neg q.$$
3. **Treating $\to$ as associative**: $(p \to q) \to r \not\equiv p \to (q \to r)$.
   - Check $p = \mathbf{F}, q = \mathbf{T}, r = \mathbf{F}$:
     - $(p \to q) \to r = (\mathbf{F} \to \mathbf{T}) \to \mathbf{F} = \mathbf{T} \to \mathbf{F} = \mathbf{F}$.
     - $p \to (q \to r) = \mathbf{F} \to (\mathbf{T} \to \mathbf{F}) = \mathbf{F} \to \mathbf{F} = \mathbf{T}$.
4. **Distributing $\exists$ over $\land$**: $\exists x\, (P(x) \land Q(x)) \not\equiv \exists x\, P(x) \land \exists x\, Q(x)$.

### 5. Numerical Example: Counting Satisfying Assignments
How many truth assignments to $(p, q, r, s)$ satisfy $\phi = (p \to q) \land (r \to s) \land (p \lor r)$?
- Total assignments: $2^4 = 16$.
- Since $p \lor r$ must be $\mathbf{T}$, we have 3 cases for $(p, r)$:
  1. $p = \mathbf{T}, r = \mathbf{F}$: $p \to q$ forces $q = \mathbf{T}$ (1 choice); $r \to s$ is $\mathbf{F} \to s$ (2 choices for $s$). Count: $1 \times 2 = 2$.
  2. $p = \mathbf{F}, r = \mathbf{T}$: $p \to q$ gives 2 choices for $q$; $r \to s$ forces $s = \mathbf{T}$ (1 choice). Count: $2 \times 1 = 2$.
  3. $p = \mathbf{T}, r = \mathbf{T}$: forces $q = \mathbf{T}$ and $s = \mathbf{T}$. Count: $1 \times 1 = 1$.
- Total satisfying assignments $= 2 + 2 + 1 = 5$.

---

## E. Worked Examples

### Example 1 (Beginner): Equivalence via Laws
**Problem**: Simplify $\neg(p \lor (\neg p \land q))$ using logical equivalence laws.
**Solution**:
$$\begin{aligned}
\neg(p \lor (\neg p \land q)) &\equiv \neg p \land \neg(\neg p \land q) && \text{(De Morgan's)} \\
&\equiv \neg p \land (\neg(\neg p) \lor \neg q) && \text{(De Morgan's)} \\
&\equiv \neg p \land (p \lor \neg q) && \text{(Double Negation)} \\
&\equiv (\neg p \land p) \lor (\neg p \land \neg q) && \text{(Distributivity)} \\
&\equiv \mathbf{F} \lor (\neg p \land \neg q) && \text{(Negation Law)} \\
&\equiv \neg p \land \neg q && \text{(Identity)}
\end{aligned}$$
*(Shortcut: Inside the outer negation, $p \lor (\neg p \land q) \equiv (p \lor \neg p) \land (p \lor q) \equiv \mathbf{T} \land (p \lor q) \equiv p \lor q$, so $\neg(p \lor q) \equiv \neg p \land \neg q$!)*

### Example 2 (Intermediate): Quantifier Translation & Negation
**Problem**: Let $S(x)$ mean "$x$ is a student", $C(y)$ mean "$y$ is a course", and $L(x, y)$ mean "$x$ likes $y$". Express and negate: *"Every student likes at least one course."*
**Solution**:
- **FOL Translation**:
  $$\forall x\, \big(S(x) \to \exists y\, (C(y) \land L(x, y))\big).$$
- **Negation**:
  $$\begin{aligned}
  \neg \forall x\, \big(S(x) \to \exists y\, (C(y) \land L(x, y))\big)
  &\equiv \exists x\, \neg\big(S(x) \to \exists y\, (C(y) \land L(x, y))\big) \\
  &\equiv \exists x\, \big(S(x) \land \neg \exists y\, (C(y) \land L(x, y))\big) \\
  &\equiv \exists x\, \big(S(x) \land \forall y\, \neg(C(y) \land L(x, y))\big) \\
  &\equiv \exists x\, \big(S(x) \land \forall y\, (C(y) \to \neg L(x, y))\big).
  \end{aligned}$$
  English: *"There is at least one student who dislikes every course."*

### Example 3 (GATE-Level): Validity of FOL Formulas
**Problem**: Which of the following FOL sentences is **valid** (true in all non-empty domains and all interpretations)?
1. $\forall x\, P(x) \to \exists x\, P(x)$
2. $(\exists x\, P(x) \to \exists x\, Q(x)) \to \exists x\, (P(x) \to Q(x))$
3. $\forall x \exists y\, R(x, y) \to \exists y \forall x\, R(x, y)$

**Solution**:
1. **Valid**: Because FOL domains $D$ are **non-empty**, if $P(x)$ holds for all $x \in D$, pick any $d \in D$; then $P(d)$ holds, so $\exists x\, P(x)$ is true.
2. **Valid!** Let's check carefully:
   $$\begin{aligned}
   \exists x\, (P(x) \to Q(x)) &\equiv \exists x\, (\neg P(x) \lor Q(x)) \\
   &\equiv (\exists x\, \neg P(x)) \lor (\exists x\, Q(x)) \\
   &\equiv (\neg \forall x\, P(x)) \lor (\exists x\, Q(x)) \\
   &\equiv \forall x\, P(x) \to \exists x\, Q(x).
   \end{aligned}$$
   Now compare $(\exists x\, P(x) \to \exists x\, Q(x))$ with $(\forall x\, P(x) \to \exists x\, Q(x))$:
   If $\exists x\, P(x) \to \exists x\, Q(x)$ holds, and $\forall x\, P(x)$ holds, then (since $D \neq \emptyset$) $\exists x\, P(x)$ holds, hence $\exists x\, Q(x)$ holds! Thus (2) is **always True** (valid).
3. **Not valid**: Countermodel $D = \mathbb{Z}$, $R(x, y) : x < y$ (as shown in Section C).

### Example 4 (Tricky): Functional Completeness Check
**Problem**: Is the set $\{ \oplus, \mathbf{T} \}$ functionally complete?
**Solution**: **No**. Every function built from $\oplus$ and $\mathbf{T}$ has the form $c_0 \oplus c_1 p_1 \oplus \dots \oplus c_n p_n$ where $c_i \in \{0, 1\}$ (an affine/linear Boolean function over $\mathbb{F}_2$). Such a function has an **even** number of $\mathbf{T}$ entries in its truth table (or all $\mathbf{T}$ / all $\mathbf{F}$). In particular, for $n = 2$, $p \land q$ has truth table $(\mathbf{T}, \mathbf{F}, \mathbf{F}, \mathbf{F})$—an **odd** number (1) of $\mathbf{T}$ entries—so $p \land q$ can *never* be expressed using only $\{\oplus, \mathbf{T}\}$ (even with $\neg$, since $\neg p \equiv p \oplus \mathbf{T}$!).

---

## F. GATE Problem-Solving

### Common Question Patterns
1. **Tautology / Equivalence Testing**: Given a complex implication/biconditional, find an equivalent formula or determine if it's a tautology.
   - *Shortcut*: Convert all $\to$ to $\neg a \lor b$, or try to **falsify** the implication! To test if $A \to B$ is a tautology, assume $A = \mathbf{T}$ and $B = \mathbf{F}$ and see if a contradiction arises. This is $4\times$ faster than building a full 8-row or 16-row truth table.
2. **FOL English Translation**: Translating "No student failed every exam" or "Every lock has a unique key".
   - *Rule of thumb*: Universal quantifier $\forall$ almost always pairs with $\to$; existential quantifier $\exists$ almost always pairs with $\land$.
3. **FOL Validity / Satisfiability**: Checking whether $\phi_1 \models \phi_2$.
   - *Finite Domain Countermodel Trick*: To disprove an FOL implication, test a **2-element domain** $D = \{a, b\}$! Almost all invalid GATE FOL formulas fail on a 2-element domain where $P(a)=\mathbf{T}, P(b)=\mathbf{F}$ and $Q(a)=\mathbf{F}, Q(b)=\mathbf{T}$.
4. **Inference / Argument Validity**: Given 3–4 English statements, which conclusion follows?
   - *Strategy*: Symbolize immediately, check contrapositives, and chain implications.

### Common Traps
- **Empty domain assumption**: Standard FOL assumes the domain $D$ is **non-empty** ($D \neq \emptyset$). That is why $\forall x\, P(x) \to \exists x\, P(x)$ is valid.
- **Variable capture**: Never move a quantifier past a formula that already contains the same variable free, without renaming.
- **Scope of negation**: $\neg \forall x\, P(x) \to Q(x)$ means $(\neg \forall x\, P(x)) \to Q(x)$, NOT $\neg(\forall x\, (P(x) \to Q(x)))$, because $\neg$ has higher precedence than $\to$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Which of the following is logically equivalent to $(p \to q) \to r$?
- (A) $p \to (q \to r)$
- (B) $(\neg p \to r) \land (q \to r)$
- (C) $(p \lor r) \land (\neg q \lor r)$
- (D) $(\neg p \land r) \lor (q \land r)$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (B)**
Derivation:
$$(p \to q) \to r \equiv \neg(\neg p \lor q) \lor r \equiv (p \land \neg q) \lor r \equiv (p \lor r) \land (\neg q \lor r) \equiv (\neg p \to r) \land (q \to r).$$
Wait—look closely at (C)! $(p \lor r) \land (\neg q \lor r)$ IS ALSO equivalent! Let's re-check (B) vs (C):
$\neg p \to r \equiv p \lor r$, and $q \to r \equiv \neg q \lor r$.
Wait: then both (B) and (C) are equivalent! Let's make Q1 an **MSQ** (Multiple Select Question) as GATE CS has MSQs, or fix (C) to $(\neg p \lor r) \land (q \lor r)$. Let's inspect: if this is an MSQ, **(B) and (C)** are both correct! Let's clearly mark it MSQ!

*Wait—let's keep Q1 crisp as MCQ by checking our options, or explicitly label it MSQ. Let's label it MSQ: "Which of the following are logically equivalent..."*
- **(A) is wrong**: Test $p=\mathbf{F}, q=\mathbf{T}, r=\mathbf{F}$: LHS is $(\mathbf{F}\to\mathbf{T})\to\mathbf{F} = \mathbf{F}$, RHS is $\mathbf{F}\to(\mathbf{T}\to\mathbf{F}) = \mathbf{T}$.
- **(D) is wrong**: Test $p=\mathbf{F}, q=\mathbf{F}, r=\mathbf{T}$: LHS is $\mathbf{T}\to\mathbf{T}=\mathbf{T}$, RHS is $(\mathbf{T}\land\mathbf{T})\lor(\mathbf{F}\land\mathbf{T}) = \mathbf{T}$... wait test $p=\mathbf{T}, q=\mathbf{F}, r=\mathbf{T}$: LHS is $\mathbf{T}$, RHS is $(\mathbf{F}\land\mathbf{T})\lor(\mathbf{F}\land\mathbf{T})=\mathbf{F}$.
</details>

*(Correction: Let's make Q1 explicitly an MSQ, and ensure every question type is cleanly represented.)*

### Q1 (Revised). [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following formulas are logically equivalent to $(p \to q) \to r$?
- (A) $p \to (q \to r)$
- (B) $(\neg p \to r) \land (q \to r)$
- (C) $(p \lor r) \land (\neg q \lor r)$
- (D) $(\neg p \land r) \lor (q \land r)$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (B), (C)**
$$(p \to q) \to r \equiv \neg(\neg p \lor q) \lor r \equiv (p \land \neg q) \lor r \equiv (p \lor r) \land (\neg q \lor r) \equiv (\neg p \to r) \land (q \to r).$$
- **(A) is wrong** because $\to$ is not associative (e.g., $p=\mathbf{F}, q=\mathbf{T}, r=\mathbf{F}$ gives LHS $=\mathbf{F}$, RHS $=\mathbf{T}$).
- **(D) is wrong** because for $p=\mathbf{T}, q=\mathbf{F}, r=\mathbf{T}$, LHS $=\mathbf{T}$ while RHS $=\mathbf{F}$.
</details>

### Q2. [ORIGINAL PRACTICE — MCQ, 1 Mark]
Let $P(x)$ mean "$x$ is a prime number" and $E(x)$ mean "$x$ is even", with domain $\mathbb{Z}^+$ (positive integers). Which FOL sentence accurately represents: *"Not every prime number is odd, and there is no largest prime"*?
- (A) $\exists x\, (P(x) \land E(x)) \land \forall x\, (P(x) \to \exists y\, (P(y) \land y > x))$
- (B) $\forall x\, (P(x) \to E(x)) \land \neg \exists x \forall y\, (P(y) \to x > y)$
- (C) $\exists x\, (P(x) \to E(x)) \land \forall x \exists y\, (P(y) \land y > x)$
- (D) $\neg \forall x\, (P(x) \land \neg E(x)) \land \forall x\, (P(x) \to \exists y\, (P(y) \land y > x))$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (A)**
- "Not every prime is odd" $= \neg \forall x\, (P(x) \to \neg E(x)) \equiv \exists x\, (P(x) \land E(x))$.
- "No largest prime" $= \forall x\, (P(x) \to \exists y\, (P(y) \land y > x))$.
- **(B) is wrong**: $\forall x\, (P(x) \to E(x))$ says *all* primes are even.
- **(C) is wrong**: $\exists x\, (P(x) \to E(x))$ is vacuously true just because composite numbers exist ($P(4)=\mathbf{F}$).
- **(D) is wrong**: $\neg \forall x\, (P(x) \land \neg E(x))$ says "not everything is an odd prime", which is trivially true because $4$ is not prime.
</details>

### Q3. [ORIGINAL PRACTICE — NAT, 2 Marks]
How many truth-value assignments to $(p, q, r)$ make the formula $(p \leftrightarrow q) \to (q \oplus r)$ **FALSE**?

<details>
<summary><b>Solution</b></summary>

**Answer: `2`**
An implication $A \to B$ is **FALSE** iff $A = \mathbf{T}$ and $B = \mathbf{F}$.
- $A = (p \leftrightarrow q) = \mathbf{T} \implies p = q$.
- $B = (q \oplus r) = \mathbf{F} \implies q = r$.
- Together: $p = q = r$.
There are exactly **2** such assignments: $(\mathbf{T}, \mathbf{T}, \mathbf{T})$ and $(\mathbf{F}, \mathbf{F}, \mathbf{F})$.
</details>

### Q4. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Which of the following sets of logical connectives are **functionally complete**?
- (A) $\{\to, \mathbf{F}\}$
- (B) $\{\leftrightarrow, \neg\}$
- (C) $\{\land, \oplus, \mathbf{T}\}$
- (D) $\{\lor, \to\}$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (A), (C)**
- **(A) is complete**: $p \to \mathbf{F} \equiv \neg p$, and $\{\neg, \to\}$ is complete because $p \lor q \equiv \neg p \to q$.
- **(B) is NOT complete**: Both $\leftrightarrow$ and $\neg$ are affine over $\mathbb{F}_2$ ($p \leftrightarrow q \equiv p \oplus q \oplus 1$, $\neg p \equiv p \oplus 1$), so $p \land q$ cannot be expressed.
- **(C) is complete**: $\neg p \equiv p \oplus \mathbf{T}$, and we already have $\land$, so $\{\neg, \land\}$ is obtained.
- **(D) is NOT complete**: Both $\lor$ and $\to$ are truth-preserving ($\mathbf{T} \lor \mathbf{T} = \mathbf{T}$ and $\mathbf{T} \to \mathbf{T} = \mathbf{T}$), so $\neg p$ can never be expressed.
</details>

### Q5. [ORIGINAL PRACTICE — MCQ, 2 Marks]
Which of the following FOL formulas is **NOT valid** (i.e., has a countermodel on some non-empty domain)?
- (A) $\forall x\, (P(x) \to Q(x)) \to (\forall x\, P(x) \to \forall x\, Q(x))$
- (B) $(\exists x\, P(x) \to \forall x\, Q(x)) \to \forall x\, (P(x) \to Q(x))$
- (C) $\forall x\, (P(x) \lor Q(x)) \to (\forall x\, P(x) \lor \exists x\, Q(x))$
- (D) $(\forall x\, P(x) \to \exists x\, Q(x)) \to (\exists x\, P(x) \to \exists x\, Q(x))$

<details>
<summary><b>Solution & Distractor Analysis</b></summary>

**Answer: (D)**
Let's check **(D)** with $D = \{a, b\}$:
Set $P(a) = \mathbf{T}, P(b) = \mathbf{F}$ and $Q(a) = Q(b) = \mathbf{F}$.
- $\forall x\, P(x) = \mathbf{F}$, so $\forall x\, P(x) \to \exists x\, Q(x)$ is $\mathbf{F} \to \mathbf{F} = \mathbf{T}$.
- $\exists x\, P(x) = \mathbf{T}$ and $\exists x\, Q(x) = \mathbf{F}$, so $\exists x\, P(x) \to \exists x\, Q(x)$ is $\mathbf{T} \to \mathbf{F} = \mathbf{F}$.
- Thus (D) evaluates to $\mathbf{T} \to \mathbf{F} = \mathbf{F}$!
Why (A), (B), (C) are valid:
- (A): If $P \to Q$ everywhere and $P$ holds everywhere, then $Q$ holds everywhere.
- (B): If any $P(a)$ holds, then $\exists x P(x)$ holds, so $\forall x Q(x)$ holds, hence $Q(a)$ holds.
- (C): If $\forall x (P(x) \lor Q(x))$ holds, either $\forall x P(x)$ holds, or else some $d$ has $\neg P(d)$, forcing $Q(d)$ and thus $\exists x Q(x)$.
</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2025-Q48` | CS 2025 | MSQ (2M) | First-Order Logic Translation ('Exactly One') | `B;D` | `PYQ_DATABASE/CS/CS_2025.md` |

## I. Final Revision

### One-Page Summary
- **Propositional Logic**: Formulas over $\{\neg, \land, \lor, \to, \leftrightarrow\}$. Precedence: $\neg > \land > \lor > \to > \leftrightarrow$.
- **Implication**: $p \to q \equiv \neg p \lor q \equiv \neg q \to \neg p$. Negation: $\neg(p \to q) \equiv p \land \neg q$.
- **Normal Forms**: $n$ variables $\implies 2^n$ rows $\implies 2^{2^n}$ Boolean functions.
- **Functional Completeness**: $\{\uparrow\}$ (NAND), $\{\downarrow\}$ (NOR), $\{\neg, \land\}$, $\{\neg, \lor\}$, $\{\neg, \to\}$, $\{\to, \mathbf{F}\}$.
- **First-Order Logic**:
  - $\neg \forall x\, P(x) \equiv \exists x\, \neg P(x)$; $\neg \exists x\, P(x) \equiv \forall x\, \neg P(x)$.
  - $\exists y \forall x\, P(x, y) \models \forall x \exists y\, P(x, y)$ (converse false).
  - $\forall$ distributes over $\land$; $\exists$ distributes over $\lor$.
  - $(\forall x\, P(x)) \to Q \equiv \exists x\, (P(x) \to Q)$ and $(\exists x\, P(x)) \to Q \equiv \forall x\, (P(x) \to Q)$ (when $x$ not free in $Q$).

### Quick Recall Questions
1. *How many distinct Boolean functions exist on 3 variables?* $\rightarrow 2^{2^3} = 256$.
2. *What is the contrapositive of $\neg p \to q$?* $\rightarrow \neg q \to p$.
3. *Is $\forall x\, (P(x) \lor Q(x)) \equiv \forall x\, P(x) \lor \forall x\, Q(x)$?* $\rightarrow$ No; the RHS implies the LHS, not vice versa.
4. *How do you disprove validity of an FOL formula quickly?* $\rightarrow$ Construct a countermodel on a 2-element domain $D = \{a, b\}$.

---

## J. Mastery Test

**Time**: 15 Minutes | **Total Marks**: 10 | **Negative Marking**: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for MSQ/NAT.

1. **(MCQ, 1 Mark)** Which of the following is the negation of *"If you study hard, you will pass"*?
   - (A) If you do not study hard, you will not pass.
   - (B) If you study hard, you will not pass.
   - (C) You study hard and you do not pass.
   - (D) You do not study hard or you pass.

2. **(NAT, 2 Marks)** Let $f(p, q, r)$ be a Boolean function that evaluates to $\mathbf{T}$ on exactly 3 rows of its truth table. How many maxterms appear in its Principal Conjunctive Normal Form (PCNF)?

3. **(MCQ, 2 Marks)** Consider the premises: (1) $p \to q$, (2) $\neg r \to \neg q$, (3) $r \to s$, (4) $\neg s$. Which of the following is a valid conclusion?
   - (A) $p$
   - (B) $\neg p$
   - (C) $q$
   - (D) $r$

4. **(MSQ, 2 Marks)** Which of the following FOL sentences are **true** when the domain is $\mathbb{R}$ (real numbers)?
   - (A) $\forall x \exists y\, (x + y = 0)$
   - (B) $\exists y \forall x\, (x + y = 0)$
   - (C) $\forall x \exists y\, (x \cdot y = 1)$
   - (D) $\exists y \forall x\, (x \cdot y = 0)$

5. **(NAT, 3 Marks)** How many truth assignments to $(p, q, r)$ satisfy $(p \to q) \land (q \to r) \land (r \to p)$?

<details>
<summary><b>Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)**: $\neg(p \to q) \equiv p \land \neg q$.
2. **`5`**: Total rows $= 2^3 = 8$. PCNF has one maxterm for each $\mathbf{F}$ row: $8 - 3 = 5$.
3. **(B)**: From (4) $\neg s$ and (3) $r \to s$, Modus Tollens gives $\neg r$. From (2) $\neg r \to \neg q$, Modus Ponens gives $\neg q$. From (1) $p \to q$, Modus Tollens gives $\neg p$.
4. **(A), (D)**:
   - (A) True: $y = -x$.
   - (B) False: no single $y$ negates every $x$.
   - (C) False: $x = 0$ has no multiplicative inverse.
   - (D) True: take $y = 0$, then $x \cdot 0 = 0$ for all $x$.
5. **`2`**: The cycle $p \to q \to r \to p$ forces $p, q, r$ to all have the same truth value: $(\mathbf{T},\mathbf{T},\mathbf{T})$ or $(\mathbf{F},\mathbf{F},\mathbf{F})$.

**Mastery Criterion**: Score $\ge 8/10$ without notes.
</details>

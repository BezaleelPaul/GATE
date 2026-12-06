# Finite Automata and Regular Languages

- **Syllabus IDs**: `CS-TOC-001`, `CS-TOC-002`, `CS-TOC-003`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-010` (Sipser — *Introduction to the Theory of Computation*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (`SRC-001`)
> **Section 6: Theory of Computation**
> - Regular expressions and finite automata.
> - Regular and context-free languages, pumping lemma.

### Syllabus IDs Covered
| Syllabus ID | Sub-topic | Scope in This Module |
|---|---|---|
| `CS-TOC-001` | DFA, NFA, Epsilon-NFA, Minimization & Equivalence | Formal definitions, subset construction, $\varepsilon$-closure, Myhill–Nerode theorem, Hopcroft/table-filling minimization, Mealy & Moore machines |
| `CS-TOC-002` | Regular Expressions, Arden's Theorem & Closure Properties | Algebraic laws, Thompson's construction, state elimination, Arden's theorem (with $\varepsilon \in P$ edge case), closure under boolean & language operations |
| `CS-TOC-003` | Pumping Lemma & Decision Properties of Regular Languages | Pumping Lemma proof & quantifier logic, non-regularity proofs, counterexamples to the converse, decision algorithms & complexities |

### Prerequisites
- **Sets, Relations, and Equivalence Classes** (`CS-EM-DM-003` / Discrete Mathematics): Partitions, equivalence relations ($\equiv$), index of an equivalence relation, Pigeonhole Principle, mathematical induction.
- **Basic Proof Techniques**: Proof by contradiction, structural induction, contrapositive reasoning.

### Related CS/DA Topics
- **Compiler Design — Lexical Analysis** (`CS-CD-001`): Lexers/scanners (`lex`/`flex`) directly compile Regular Expressions $\to \varepsilon$-NFA $\to$ DFA $\to$ Minimized DFA to tokenize source code in $O(n)$ time.
- **Digital Logic — Sequential Circuits**: Finite State Machines (Mealy and Moore models) are hardware realizations of finite automata with output.
- **Note on GATE DA**: Theory of Computation is **CS-only** and does not appear in the GATE DA syllabus.

---

## B. Fundamentals

### 1. Why Finite Automata Exist
Imagine designing a simple digital controller—say, a vending machine that accepts ₹5 and ₹10 coins and dispenses a snack once at least ₹15 is inserted, or a lexical analyzer scanning a C program to recognize identifiers (`[a-zA-Z_][a-zA-Z0-9_]*`). Notice a crucial constraint: **you only need a fixed, finite amount of memory** regardless of how long the input stream is. You do not need to remember the entire history of inputs—only the *current state* (e.g., "₹0 inserted", "₹5 inserted", "₹10 inserted", "₹15+ inserted").

A **Finite Automaton (FA)** is the mathematical model of a machine with **finite memory** (a finite set of states) that reads an input string one symbol at a time from left to right and decides whether to *accept* or *reject* the string.

### 2. Core Terminology (From Scratch)
- **Alphabet ($\Sigma$)**: A finite, non-empty set of symbols.
  - Examples: $\Sigma = \{0, 1\}$ (binary alphabet), $\Sigma = \{a, b, c\}$.
- **String (or Word, $w$)**: A finite sequence of symbols chosen from $\Sigma$.
  - **Length ($|w|$)**: Number of symbols in $w$. E.g., $|0110| = 4$.
  - **Empty string ($\varepsilon$)**: The unique string of length $0$ ($|\varepsilon| = 0$). Note: $\varepsilon \notin \Sigma$ in standard definitions.
- **Powers of $\Sigma$**:
  - $\Sigma^k$: Set of all strings over $\Sigma$ of length exactly $k$. Note $\Sigma^0 = \{\varepsilon\}$.
  - **Kleene Star ($\Sigma^*$)**: Set of all finite-length strings over $\Sigma$, including $\varepsilon$:
    $$\Sigma^* = \bigcup_{k=0}^{\infty} \Sigma^k = \Sigma^0 \cup \Sigma^1 \cup \Sigma^2 \cup \cdots$$
  - **Kleene Plus ($\Sigma^+$)**: Set of all non-empty strings over $\Sigma$:
    $$\Sigma^+ = \bigcup_{k=1}^{\infty} \Sigma^k = \Sigma^* \setminus \{\varepsilon\}$$
- **Language ($L$)**: Any subset of $\Sigma^*$, i.e., $L \subseteq \Sigma^*$.
  - **Crucial distinction**: $\emptyset$ is the *empty language* (contains $0$ strings: $|\emptyset| = 0$), whereas $\{\varepsilon\}$ is a language containing *one* string, the empty string ($|\{\varepsilon\}| = 1$). Confusing $\emptyset$ and $\{\varepsilon\}$ is one of the most common beginner errors!

### 3. Intuition: DFA vs. NFA vs. $\varepsilon$-NFA
- **Deterministic Finite Automaton (DFA)**: In every state, for every symbol $a \in \Sigma$, there is **exactly one** outgoing transition. There is zero ambiguity about what happens next.
- **Nondeterministic Finite Automaton (NFA)**: From a state, on symbol $a$, there may be **zero, one, or multiple** outgoing transitions. Think of an NFA as a machine that can *clone itself* to explore all possible paths simultaneously, and it **accepts** if *at least one* clone ends in an accepting state after reading the entire string.
- **$\varepsilon$-NFA**: An NFA that is also allowed to jump between states *without reading any input symbol* (via $\varepsilon$-transitions).

**Surprising Fundamental Fact**: Despite seeming more powerful, NFAs and $\varepsilon$-NFAs recognize the **exact same class of languages** as DFAs—the **Regular Languages**. Nondeterminism adds *exponential succinctness* (fewer states), not extra computational power.

### 4. Concrete Example & State Diagram
Consider the language $L = \{w \in \{0, 1\}^* \mid w \text{ ends with } 01\}$.

- **DFA** (needs 3 states tracking "how much of `01` we have matched so far"):
  - $q_0$: start state (matched nothing, or last seen `1` not preceded by `0`)
  - $q_1$: last symbol seen was `0`
  - $q_2$: last two symbols seen were `01` (accepting state)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> q0
    q0 --> q0 : 1
    q0 --> q1 : 0
    q1 --> q1 : 0
    q1 --> q2 : 1
    q2 --> q1 : 0
    q2 --> q0 : 1
    q2 --> [*]
```
*(In standard state diagrams, the start state has an incoming arrow from `[*]`, and accepting states are drawn as double circles—represented here with an outgoing arrow to `[*]` or explicit label: $F = \{q_2\}$.)*

- **NFA** for the same language $L$:
  - $p_0 \xrightarrow{0,1} p_0$, $p_0 \xrightarrow{0} p_1$, $p_1 \xrightarrow{1} p_2$ ($F = \{p_2\}$).
  - Notice how the NFA simply "guesses" when the final `01` begins!

---

## C. Complete Conceptual Coverage

### 1. Deterministic Finite Automaton (DFA)
A DFA is a 5-tuple $M = (Q, \Sigma, \delta, q_0, F)$ where:
1. $Q$ is a finite, non-empty set of **states**.
2. $\Sigma$ is a finite **input alphabet**.
3. $\delta: Q \times \Sigma \to Q$ is the **total transition function** (defined for *every* $(q, a) \in Q \times \Sigma$).
4. $q_0 \in Q$ is the **initial (start) state**.
5. $F \subseteq Q$ is the set of **accepting (final) states**.

**Extended Transition Function ($\hat{\delta}: Q \times \Sigma^* \to Q$)**:
Defined inductively on string length:
- **Base case**: $\hat{\delta}(q, \varepsilon) = q$
- **Inductive step**: For $w \in \Sigma^*$ and $a \in \Sigma$, $\hat{\delta}(q, wa) = \delta(\hat{\delta}(q, w), a)$

**Language accepted by DFA $M$**:
$$L(M) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \in F\}$$

**Trap / Dead State**: Because $\delta$ must be a *total* function, if a string has already violated the language condition (e.g., `11` in a language forbidding consecutive `1`s), the DFA transitions to a non-accepting **trap (dead) state** $q_d$ with self-loops $\delta(q_d, a) = q_d$ for all $a \in \Sigma$.

#### Product Construction (For Boolean Operations on DFAs)
Given two DFAs $M_1 = (Q_1, \Sigma, \delta_1, q_{01}, F_1)$ and $M_2 = (Q_2, \Sigma, \delta_2, q_{02}, F_2)$, we run both in parallel using $M = (Q_1 \times Q_2, \Sigma, \delta, (q_{01}, q_{02}), F)$ where:
$$\delta((p, q), a) = (\delta_1(p, a), \delta_2(q, a))$$
By choosing $F$ appropriately, we get:
- **Intersection** $L(M_1) \cap L(M_2)$: $F = F_1 \times F_2 = \{(p, q) \mid p \in F_1 \text{ and } q \in F_2\}$
- **Union** $L(M_1) \cup L(M_2)$: $F = (F_1 \times Q_2) \cup (Q_1 \times F_2) = \{(p, q) \mid p \in F_1 \text{ or } q \in F_2\}$
- **Difference** $L(M_1) \setminus L(M_2)$: $F = F_1 \times (Q_2 \setminus F_2) = \{(p, q) \mid p \in F_1 \text{ and } q \notin F_2\}$
- **Symmetric Difference** $L(M_1) \oplus L(M_2)$: $F = \{(p, q) \mid (p \in F_1) \neq (q \in F_2)\}$

*(Note: For complement $\overline{L(M_1)}$, we do not even need product construction—just flip $F_1$ to $Q_1 \setminus F_1$ in the **complete** DFA $M_1$. Never flip final/non-final states on an NFA!)*

---

### 2. Nondeterministic Finite Automaton (NFA) and Subset Construction
An NFA is a 5-tuple $N = (Q, \Sigma, \delta, q_0, F)$ where $\delta: Q \times \Sigma \to \mathcal{P}(Q)$ (the power set of $Q$).
- **Extended transition function**:
  - $\hat{\delta}(q, \varepsilon) = \{q\}$
  - $\hat{\delta}(q, wa) = \bigcup_{p \in \hat{\delta}(q, w)} \delta(p, a)$
- **Language**: $L(N) = \{w \in \Sigma^* \mid \hat{\delta}(q_0, w) \cap F \neq \emptyset\}$.

#### Subset Construction (NFA $\to$ DFA)
Given NFA $N = (Q_N, \Sigma, \delta_N, q_0, F_N)$, construct equivalent DFA $D = (Q_D, \Sigma, \delta_D, \{q_0\}, F_D)$:
1. $Q_D = \mathcal{P}(Q_N)$ (in practice, generate only states **reachable** from $\{q_0\}$).
2. $\delta_D(S, a) = \bigcup_{p \in S} \delta_N(p, a)$ for each $S \subseteq Q_N, a \in \Sigma$.
3. $F_D = \{S \subseteq Q_N \mid S \cap F_N \neq \emptyset\}$.

**State Blowup**: An $n$-state NFA can require up to $2^n$ states in the equivalent minimal DFA. Classic example: $L_k = \{w \in \{0, 1\}^* \mid \text{the } k\text{-th symbol from the right is } 1\}$ has an $(k+1)$-state NFA, but any DFA for $L_k$ requires at least $2^k$ states (since it must remember the last $k$ bits).

---

### 3. $\varepsilon$-NFA and $\varepsilon$-Closure
An $\varepsilon$-NFA allows transitions on $\varepsilon$: $\delta: Q \times (\Sigma \cup \{\varepsilon\}) \to \mathcal{P}(Q)$.

- **$\varepsilon$-closure** of a state $q$, denoted $\varepsilon\text{-closure}(q)$ (or $ECLOSE(q)$), is the set of all states reachable from $q$ using **zero or more** $\varepsilon$-transitions. Always $q \in \varepsilon\text{-closure}(q)$.
- For a set $S \subseteq Q$, $\varepsilon\text{-closure}(S) = \bigcup_{q \in S} \varepsilon\text{-closure}(q)$.
- **Converting $\varepsilon$-NFA to DFA**:
  1. Start state of DFA: $S_0 = \varepsilon\text{-closure}(\{q_0\})$.
  2. Transition: $\delta_D(S, a) = \varepsilon\text{-closure}\left(\bigcup_{p \in S} \delta_N(p, a)\right)$.
  3. Accepting states: $F_D = \{S \mid S \cap F_N \neq \emptyset\}$.

---

### 4. Myhill–Nerode Theorem & DFA Minimization

#### Indistinguishability Relation ($\equiv_L$)
Let $L \subseteq \Sigma^*$ be any language. Two strings $x, y \in \Sigma^*$ are **indistinguishable with respect to $L$** (written $x \equiv_L y$) if they have no *distinguishing extension*:
$$x \equiv_L y \iff \forall z \in \Sigma^*, \; (xz \in L \iff yz \in L)$$
Conversely, $x$ and $y$ are **distinguishable** ($x \not\equiv_L y$) if there exists $z \in \Sigma^*$ such that exactly one of $xz, yz$ is in $L$.

It is easy to verify that $\equiv_L$ is an **equivalence relation** (reflexive, symmetric, transitive) and is **right-invariant** ($x \equiv_L y \implies \forall a \in \Sigma, \; xa \equiv_L ya$). The number of equivalence classes of $\equiv_L$ is called the **index** of $\equiv_L$, denoted $\text{index}(\equiv_L)$.

#### Myhill–Nerode Theorem
A language $L \subseteq \Sigma^*$ is **regular** if and only if $\equiv_L$ has a **finite** number of equivalence classes ($\text{index}(\equiv_L) < \infty$). Moreover, the **minimum number of states** in any DFA recognizing $L$ is **exactly** $\text{index}(\equiv_L)$, and this minimal DFA is **unique up to isomorphism** (state renaming).

**Why this is huge**:
1. It gives the *exact* lower bound on DFA size (no guessing!).
2. It gives a method to prove languages **non-regular** by exhibiting an infinite set of pairwise distinguishable strings (often cleaner than the Pumping Lemma!).

#### DFA Minimization Algorithm (Table-Filling / Moore-Hopcroft)
**Step 0 (CRITICAL — Never Skip!)**: Remove all **unreachable states** from $q_0$ using BFS/DFS. Unreachable states can never affect $L(M)$ and must be discarded before or after minimization.

**Step 1 (Base Case)**: Create a table of all unordered pairs $\{p, q\}$ with $p \neq q$. Mark $\{p, q\}$ as **distinguishable** if one is in $F$ and the other is in $Q \setminus F$ (distinguished by $z = \varepsilon$).

**Step 2 (Iterative Refinement)**: Repeat until no new pairs are marked:
- For every unmarked pair $\{p, q\}$ and every $a \in \Sigma$, if $\{\delta(p, a), \delta(q, a)\}$ is already marked, then mark $\{p, q\}$ as distinguishable.

**Step 3 (Merge)**: Any pair $\{p, q\}$ that remains unmarked at termination is **equivalent** ($p \equiv q$). Merge each equivalence class into a single state.

*Time complexity*: Table-filling takes $O(|Q|^2 |\Sigma|)$; Hopcroft's partition-refinement algorithm takes $O(|\Sigma| |Q| \log |Q|)$.

---

### 5. Mealy and Moore Machines (Finite Automata with Output)
Unlike DFAs (which output Accept/Reject at the end), **transducers** produce an output symbol on every step:
- **Moore Machine**: $(Q, \Sigma, \Delta, \delta, \lambda, q_0)$ where output depends **only on the current state**: $\lambda: Q \to \Delta$.
  - For an input $w$ of length $n$, a Moore machine outputs a string of length **$n + 1$** (because $q_0$ outputs $\lambda(q_0)$ before reading any symbol).
- **Mealy Machine**: $(Q, \Sigma, \Delta, \delta, \lambda, q_0)$ where output depends on **state and input symbol**: $\lambda: Q \times \Sigma \to \Delta$.
  - For an input $w$ of length $n$, a Mealy machine outputs a string of length **$n$**.
- **Equivalence**: Every Mealy machine has an equivalent Moore machine (ignoring the initial output $\lambda(q_0)$) and vice versa. Converting a Moore machine with $n$ states to Mealy requires at most $n$ states; converting a Mealy machine with $n$ states and $|\Delta|$ output symbols to Moore may require up to $n \cdot |\Delta|$ states.

---

### 6. Regular Expressions (RE) and Kleene's Theorem

#### Inductive Definition of Regular Expressions over $\Sigma$
1. **Basis**: $\emptyset$, $\varepsilon$, and $a$ (for each $a \in \Sigma$) are regular expressions denoting languages $\emptyset$, $\{\varepsilon\}$, and $\{a\}$ respectively.
2. **Induction**: If $R_1$ and $R_2$ are REs denoting $L(R_1)$ and $L(R_2)$, then:
   - **Union**: $(R_1 + R_2)$ or $(R_1 \mid R_2)$ denotes $L(R_1) \cup L(R_2)$
   - **Concatenation**: $(R_1 R_2)$ denotes $L(R_1) L(R_2) = \{xy \mid x \in L(R_1), y \in L(R_2)\}$
   - **Kleene Star**: $(R_1^*)$ denotes $(L(R_1))^* = \bigcup_{k=0}^\infty (L(R_1))^k$

**Operator Precedence (Highest to Lowest)**:
1. Parentheses `()`
2. Kleene Star `*` (and `+`)
3. Concatenation `.`
4. Union `+` or `|`

#### Important Algebraic Identities
- $R + \emptyset = \emptyset + R = R$ ($\emptyset$ is additive identity)
- $R \cdot \varepsilon = \varepsilon \cdot R = R$ ($\varepsilon$ is multiplicative identity)
- $R \cdot \emptyset = \emptyset \cdot R = \emptyset$ ($\emptyset$ is multiplicative annihilator)
- $\emptyset^* = \{\varepsilon\}$ (because $\emptyset^0 = \{\varepsilon\}$!)
- $\varepsilon^* = \varepsilon$
- $(R^*)^* = R^*$
- $R + R = R$ (idempotence of union)
- $R(S + T) = RS + RT$ and $(S + T)R = SR + TR$ (distributivity)
- $(R^* S^*)^* = (R + S)^* = (R^* + S^*)^*$

#### Kleene's Theorem (Equivalence of RE and FA)
$$\text{Regular Expression} \xrightarrow{\text{Thompson's}} \varepsilon\text{-NFA} \xrightarrow{\text{Subset}} \text{DFA} \xrightarrow{\text{State Elim. / Arden's}} \text{Regular Expression}$$

---

### 7. Arden's Theorem
**Statement**: Let $P$ and $Q$ be two regular expressions over $\Sigma$. If **$P$ does NOT contain $\varepsilon$** (i.e., $\varepsilon \notin L(P)$), then the linear language equation
$$R = Q + RP$$
has a **unique solution** given by $R = QP^*$.
Similarly, $R = Q + PR$ has the unique solution $R = P^*Q$ (when $\varepsilon \notin L(P)$).

**Edge Case (GATE Favorite Trap!)**: What if $\varepsilon \in L(P)$?
Then $R = Q + RP$ still has $QP^*$ as *a* solution, **but it is NOT unique**! In fact, for any language $T$, $R = (Q + T)P^*$ also satisfies $R = Q + RP$ when $\varepsilon \in L(P)$ (specifically, if $P = \varepsilon$, $R = Q + R$ is satisfied by *any* $R \supseteq Q$).

---

### 8. Pumping Lemma for Regular Languages
**Statement**: If $L$ is a regular language, then there exists a constant $p \ge 1$ (called the **pumping length**) such that for **every** string $w \in L$ with $|w| \ge p$, $w$ can be decomposed into three parts $w = xyz$ satisfying:
1. $|y| \ge 1$ (i.e., $y \neq \varepsilon$)
2. $|xy| \le p$
3. $\forall i \ge 0, \; xy^i z \in L$ (including $i = 0$, which *pumps down* to $xz$!)

**Crucial Warning — The Converse is FALSE**:
The Pumping Lemma is a **necessary** condition for regularity, **not sufficient**. There exist **non-regular** languages that satisfy the Pumping Lemma!
- Classic example: $L = \{a^i b^j c^k \mid i, j, k \ge 0 \text{ and if } i = 1 \text{ then } j = k\} = \{a b^n c^n \mid n \ge 0\} \cup \{a^i b^j c^k \mid i \neq 1\}$.
  - $L$ is **not regular** (intersecting with regular $a b^* c^*$ gives $\{a b^n c^n\}$, which is non-regular).
  - Yet $L$ satisfies the Pumping Lemma with $p = 2$! (If $w$ starts with $a^1 b^n c^n$, choose $x = \varepsilon, y = a, z = b^n c^n$; pumping $y$ gives $a^i b^n c^n$ with $i \neq 1$, which is in $L$!)

---

### 9. Closure Properties of Regular Languages
Let $L, L_1, L_2$ be regular languages over $\Sigma$. Regular languages are closed under **all** of the following:

| Operation | Closed? | Proof / Construction |
|---|---|---|
| **Union** ($L_1 \cup L_2$) | **Yes** | RE: $R_1 + R_2$; or Product DFA |
| **Concatenation** ($L_1 L_2$) | **Yes** | RE: $R_1 R_2$; or $\varepsilon$-NFA linking $F_1 \xrightarrow{\varepsilon} q_{02}$ |
| **Kleene Star** ($L^*$) | **Yes** | RE: $R^*$; or $\varepsilon$-NFA |
| **Complement** ($\overline{L} = \Sigma^* \setminus L$) | **Yes** | Swap $F$ and $Q \setminus F$ in a **complete** DFA |
| **Intersection** ($L_1 \cap L_2$) | **Yes** | Product DFA ($F_1 \times F_2$) or De Morgan's $\overline{\overline{L_1} \cup \overline{L_2}}$ |
| **Set Difference** ($L_1 \setminus L_2$) | **Yes** | $L_1 \cap \overline{L_2}$ or Product DFA |
| **Reversal** ($L^R = \{w^R \mid w \in L\}$) | **Yes** | Reverse all arrows in NFA, swap start & single final state |
| **Homomorphism** ($h(L)$) | **Yes** | Replace each symbol $a$ in RE by $h(a)$ |
| **Inverse Homomorphism** ($h^{-1}(L)$) | **Yes** | Run DFA of $L$ on $h(a)$: $\delta'(q, a) = \hat{\delta}(q, h(a))$ |
| **Quotient** ($L_1 / L_2 = \{x \mid \exists y \in L_2, xy \in L_1\}$) | **Yes** | Even if $L_2$ is **arbitrary** (non-regular, even undecidable!), $L_1 / L_2$ is regular when $L_1$ is regular! |
| **Finite Union / Finite Intersection** | **Yes** | By induction from binary closure |
| **Infinite Union / Infinite Intersection** | **No** | $\bigcup_{n \ge 0} \{a^n b^n\} = \{a^n b^n \mid n \ge 0\}$ (non-regular); every finite language is regular, yet its infinite union can be any language! |

---

### 10. Decision Properties of Regular Languages
Given DFAs $M, M_1, M_2$ (with $n, n_1, n_2$ states):

| Decision Problem | Question | Decidable? | Algorithm & Complexity |
|---|---|---|---|
| **Membership** | Is $w \in L(M)$? | **Yes** | Simulate DFA $M$ on $w$: $O(\|w\|)$ |
| **Emptiness** | Is $L(M) = \emptyset$? | **Yes** | BFS/DFS from $q_0$: is any state in $F$ reachable? $O(\|Q\| + \|\delta\|)$ |
| **Finiteness** | Is $L(M)$ finite? | **Yes** | Remove unreachable & dead states; $L(M)$ is **infinite $\iff$ there is a directed cycle** on a path from $q_0$ to $F$. $O(\|Q\| + \|\delta\|)$ |
| **Universality** | Is $L(M) = \Sigma^*$? | **Yes** | Check emptiness of $\overline{L(M)}$ (after minimizing or directly on complete DFA: all reachable states $\in F$). $O(\|Q\|)$ for DFA; **PSPACE-complete** for NFA/RE! |
| **Equivalence** | Is $L(M_1) = L(M_2)$? | **Yes** | Check emptiness of $(L_1 \cap \overline{L_2}) \cup (\overline{L_1} \cap L_2)$, or compare minimized DFAs for isomorphism. $O(n_1 n_2)$ |
| **Containment** | Is $L(M_1) \subseteq L(M_2)$? | **Yes** | Check emptiness of $L(M_1) \cap \overline{L(M_2)}$. $O(n_1 n_2)$ |

---

## D. Mathematical Treatment

### 1. Proof of Arden's Theorem
**Theorem**: If $\varepsilon \notin L(P)$, then $R = Q + RP$ has the unique solution $R = QP^*$.

**Proof**:
1. **Existence** (Verification): Substitute $R = QP^*$ into the RHS:
   $$Q + (QP^*)P = Q(\varepsilon + P^* P) = QP^*$$
   since $\varepsilon + P^* P = P^0 \cup \bigcup_{k=1}^\infty P^k = P^*$. Thus $QP^*$ is always a solution (even if $\varepsilon \in L(P)$).
2. **Uniqueness**: Suppose $R$ is any solution to $R = Q + RP$.
   Repeatedly substituting $R$ into the RHS:
   $$R = Q + (Q + RP)P = Q + QP + RP^2 = \cdots = Q(\varepsilon + P + P^2 + \cdots + P^k) + RP^{k+1}$$
   This immediately shows $QP^* \subseteq R$ (since for any $k \ge 0$, $QP^k \subseteq R$).
   Conversely, let $w \in R$ with $|w| = n$. Since $\varepsilon \notin L(P)$, every string in $P$ has length $\ge 1$, so every string in $P^{n+1}$ (and hence $RP^{n+1}$) has length $\ge n + 1 > |w|$.
   Therefore, $w \notin RP^{n+1}$. Using the expansion above for $k = n$:
   $$w \in Q(\varepsilon + P + \cdots + P^n) \subseteq QP^*$$
   Hence $R \subseteq QP^*$. Combining both inclusions, $R = QP^*$. $\blacksquare$

### 2. Proof of the Pumping Lemma (via Pigeonhole Principle)
Let $L$ be regular, so $L = L(M)$ for some DFA $M = (Q, \Sigma, \delta, q_0, F)$. Set $p = |Q| \ge 1$.
Take any $w = a_1 a_2 \cdots a_n \in L$ with $n \ge p$.
As $M$ reads the prefix $a_1 \cdots a_p$ of length $p$, it visits $p + 1$ states:
$$r_0, r_1, r_2, \dots, r_p \quad \text{where } r_0 = q_0, \; r_i = \delta(r_{i-1}, a_i)$$
Since $|Q| = p$ and there are $p + 1$ states in the sequence $r_0, \dots, r_p$, by the **Pigeonhole Principle**, at least two indices $0 \le j < k \le p$ must satisfy $r_j = r_k$.
Split $w = xyz$ where:
- $x = a_1 \cdots a_j$ (takes $q_0 \leadsto r_j$)
- $y = a_{j+1} \cdots a_k$ (takes $r_j \leadsto r_k = r_j$, a cycle!)
- $z = a_{k+1} \cdots a_n$ (takes $r_k \leadsto r_n \in F$)

Check the 3 conditions:
1. $|y| = k - j \ge 1$ because $j < k$.
2. $|xy| = k \le p$.
3. For any $i \ge 0$, $xy^i z$ starts at $q_0$, reaches $r_j$ on $x$, loops around $r_j \leadsto r_j$ $i$ times on $y^i$, and follows $z$ from $r_j$ to $r_n \in F$. Thus $xy^i z \in L$. $\blacksquare$

### 3. Counting & Myhill–Nerode Lower Bounds
- **Finiteness bound**: If a DFA with $n$ states accepts a language $L$:
  - $L \neq \emptyset \iff M$ accepts some string of length $< n$. (Because any accepting path of length $\ge n$ has a cycle that can be removed.)
  - $L$ is infinite $\iff M$ accepts some string $w$ with $n \le |w| < 2n$. (Proof: Take the shortest string of length $\ge n$; if $|w| \ge 2n$, removing a cycle of length $\le n$ inside the first $n$ steps yields a shorter string of length $\ge n$!)

---

## E. Worked Examples

### Example 1 (Beginner): $\varepsilon$-NFA to DFA Conversion
Convert the $\varepsilon$-NFA for `a*b*` into a DFA:
States: $Q = \{q_0, q_1\}$, start $q_0$, final $F = \{q_1\}$.
Transitions: $\delta(q_0, a) = \{q_0\}$, $\delta(q_0, \varepsilon) = \{q_1\}$, $\delta(q_1, b) = \{q_1\}$.

**Step 1**: Compute $\varepsilon$-closures:
- $\varepsilon\text{-closure}(q_0) = \{q_0, q_1\}$
- $\varepsilon\text{-closure}(q_1) = \{q_1\}$

**Step 2**: Subset construction starting from $A = \varepsilon\text{-closure}(q_0) = \{q_0, q_1\}$:
- On $a$ from $A$: $\delta_N(q_0, a) \cup \delta_N(q_1, a) = \{q_0\} \cup \emptyset = \{q_0\} \xrightarrow{\varepsilon\text{-cl}} \{q_0, q_1\} = A$.
- On $b$ from $A$: $\delta_N(q_0, b) \cup \delta_N(q_1, b) = \emptyset \cup \{q_1\} = \{q_1\} \xrightarrow{\varepsilon\text{-cl}} \{q_1\} = B$.
- On $a$ from $B$: $\delta_N(q_1, a) = \emptyset \xrightarrow{\varepsilon\text{-cl}} \emptyset = C$ (trap state).
- On $b$ from $B$: $\delta_N(q_1, b) = \{q_1\} \xrightarrow{\varepsilon\text{-cl}} \{q_1\} = B$.
- From $C = \emptyset$: both $a, b$ go to $C$.

**Final states**: $A$ and $B$ both contain $q_1$, so $F_D = \{A, B\}$.
Result: 3-state DFA ($A$ start/final, $B$ final, $C$ trap).

---

### Example 2 (Intermediate): DFA to Regular Expression via Arden's Theorem
Find the regular expression for the 2-state DFA over $\{0, 1\}$ with $q_0$ (start & final), $q_1$:
- $\delta(q_0, 0) = q_0$, $\delta(q_0, 1) = q_1$
- $\delta(q_1, 0) = q_1$, $\delta(q_1, 1) = q_0$
*(This recognizes strings with an even number of `1`s.)*

**Solution using Arden's Theorem** (writing equations for languages *reaching* each state from $q_0$, i.e., backward equations):
- $R_0 = \varepsilon + R_0 0 + R_1 1$ (start state gets $+\varepsilon$)
- $R_1 = R_0 1 + R_1 0$

From the second equation: $R_1 = R_0 1 + R_1 0$. Since $\varepsilon \notin \{0\}$, by Arden's Theorem:
$$R_1 = R_0 1 0^*$$
Substitute into the first equation:
$$R_0 = \varepsilon + R_0 0 + R_0 1 0^* 1 = \varepsilon + R_0 (0 + 1 0^* 1)$$
Since $\varepsilon \notin L(0 + 1 0^* 1)$, apply Arden's Theorem again:
$$R_0 = \varepsilon (0 + 1 0^* 1)^* = (0 + 1 0^* 1)^*$$
Since $q_0$ is the only final state, $L(M) = R_0 = (0 + 1 0^* 1)^*$.

---

### Example 3 (GATE-Level): DFA Minimization via Table-Filling
Minimize the DFA $M = (\{A, B, C, D, E, F\}, \{0, 1\}, \delta, A, \{C, D, E\})$:

| State | 0 | 1 | Final? |
|---|---|---|---|
| $\to A$ | $B$ | $C$ | No |
| $B$ | $A$ | $D$ | No |
| $*C$ | $E$ | $F$ | Yes |
| $*D$ | $E$ | $F$ | Yes |
| $*E$ | $E$ | $F$ | Yes |
| $F$ | $F$ | $F$ | No |

**Step 1 (Reachability)**: From $A$, all states $A, B, C, D, E, F$ are reachable.
**Step 2 (0-distinguishable)**: Partition into non-final $\{A, B, F\}$ and final $\{C, D, E\}$.
- Compare $\{A, B\}$: on `0`: $(B, A)$ (both non-final); on `1`: $(C, D)$ (both final). Not distinguished yet.
- Compare $\{A, F\}$: on `1`: $(C, F)$ $\to$ $C \in F, F \notin F$, so $\{A, F\}$ is **distinguishable**!
- Compare $\{B, F\}$: on `1`: $(D, F)$ $\to$ **distinguishable**!
- Compare $\{C, D\}, \{C, E\}, \{D, E\}$: on `0`, all go to $E$; on `1`, all go to $F$. None can ever be distinguished!

**Step 3 (Next round)**: Check $\{A, B\}$ again: on `0` $\to \{B, A\}$, on `1` $\to \{C, D\}$ (unmarked!).
Fixed point reached! Equivalence classes: $\{A, B\}$, $\{C, D, E\}$, $\{F\}$.
Minimal DFA has **3 states**!

---

### Example 4 (Tricky): Proving Non-Regularity with Both Pumping Lemma & Myhill–Nerode
Prove $L = \{0^p \mid p \text{ is prime}\}$ is not regular.

- **Method 1 (Pumping Lemma)**:
  Suppose $L$ is regular with pumping length $p \ge 1$. Pick a prime $q \ge p + 2$ (exists since primes are infinite). Let $w = 0^q \in L$.
  By PL, $w = xyz$ with $|y| = k \ge 1$, $|xy| \le p$, and $xy^i z = 0^{q + (i-1)k} \in L$ for all $i \ge 0$.
  Choose $i = q + 1$. Then:
  $$|xy^{q+1} z| = q + qk = q(1 + k)$$
  Since $q \ge 2$ and $k \ge 1$, $q(1 + k)$ is composite! Thus $xy^{q+1} z \notin L$, contradiction.

- **Method 2 (Myhill–Nerode)**:
  Consider the infinite set of strings $S = \{0^{p_1}, 0^{p_2}, \dots\}$? Careful! Simply picking primes doesn't directly distinguish $0^{p_i}$ and $0^{p_j}$ with a single $0^z$ unless we show $p_i + z$ is prime while $p_j + z$ is composite. Actually, for any $i < j$, by Dirichlet's/elementary argument or simply choosing $z$? Even simpler: let $p_i < p_j$ be primes; take $z = p_i - 1$? No, $2p_i - 1$ might not be prime. This shows why **Pumping Lemma is cleaner for $0^p$**, while **Myhill–Nerode is cleaner for $\{0^n 1^n\}$** (where $S = \{0^i \mid i \ge 1\}$ has $0^i 1^i \in L$ and $0^j 1^i \notin L$ for $i \neq j$). Always pick the right tool!

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Minimum number of states in a DFA** for a given language (e.g., "binary strings divisible by 5", "strings containing `abb` as substring", "strings where `#a(w) mod 3 == #b(w) mod 2`").
   - *Strategy*: Identify the exact **Myhill–Nerode equivalence classes** (what information must be remembered!). For `#a mod m` and `#b mod n`, if independent, you need $m \times n$ states.
2. **Identifying whether a given language is Regular** (often disguised with complements, intersections, or algebraic conditions).
   - *Shortcut*: Use **closure properties**! If $L$ were regular, would $L \cap R$ (for a clever regular $R$) be regular? Example: $L = \{a^n b^m \mid n \neq m\}$. Intersecting with $a^* b^*$ doesn't isolate $n=m$, so take $\overline{L} \cap a^* b^* = \{a^n b^n \mid n \ge 0\}$, which is non-regular! Hence $L$ is non-regular.
3. **Arden's theorem / RE equivalence**: Testing whether two REs denote the same language.
   - *Shortcut*: Test **small strings** ($\varepsilon$, length 1, length 2) first to eliminate wrong options in 15 seconds!
4. **Decision & Closure MCQs/MSQs**: Asking which of 4 statements about regular languages is true/false.
   - *Trap*: Infinite unions/intersections, subset of a regular language (every language is a subset of $\Sigma^*$, which is regular—so subsets of regular languages need NOT be regular!).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT]
Consider the language $L = \{w \in \{0, 1\}^* \mid \text{the binary value of } w \text{ is divisible by } 5 \text{ and } w \text{ ends with } 1\}$ (assume $\varepsilon$ has value $0$). What is the minimum number of states in a DFA accepting $L$?

### Q1. [ORIGINAL PRACTICE — NAT]
Consider the language $L = \{w \in \{0, 1\}^* \mid \text{the binary value of } w \text{ is divisible by } 5 \text{ and } w \text{ ends with } 1\}$ (assume $\varepsilon$ has value $0$). What is the minimum number of states in a DFA accepting $L$?

<details>
<summary>Solution</summary>

**Answer**: `6`

**Step-by-step Myhill–Nerode analysis (and why naive product $5 \times 2 = 10$ is a trap!)**:
A naive product DFA tracks `(remainder mod 5, last_bit)` giving $5 \times 2 = 10$ states. However, are all 10 states pairwise distinguishable?
Consider any non-empty extension $z \in \{0, 1\}^+$. When $z$ is appended to a string $x$, the last symbol of $xz$ depends **only on $z$**, NOT on the last symbol of $x$!
The *only* extension where the last symbol of $x$ matters is $z = \varepsilon$ (the empty extension):
- For $r \in \{1, 2, 3, 4\}$, neither $(r, 0)$ nor $(r, 1)$ is accepting (since $r \neq 0$). Thus $(r, 0) \equiv_L (r, 1)$ for each $r \in \{1, 2, 3, 4\}$!
- For $r = 0$, $(0, 0) \notin F$ (ends in `0` or is $\varepsilon$), whereas $(0, 1) \in F$ (divisible by $5$ and ends in `1`). So $z = \varepsilon$ distinguishes $(0, 0)$ from $(0, 1)$.

Are the remaining $6$ classes—$(0, 0), (0, 1), 1, 2, 3, 4$—pairwise distinguishable?
Yes: for any two distinct remainders $r_1 \neq r_2$, since $\gcd(2, 5) = 1$, there exists a suffix $0^k 1$ (which ends in `1`) that takes $r_1$ to $0 \pmod 5$ and $r_2$ to a non-zero remainder $\pmod 5$.
Hence there are **6** equivalence classes, so the minimal DFA has **6 states**.

</details>

---

### Q2. [ORIGINAL PRACTICE — MCQ]
Which of the following statements is **FALSE**?
- (A) Every subset of a regular language is regular.
- (B) If $L_1$ is regular and $L_2$ is any arbitrary language (possibly undecidable), then $L_1 / L_2 = \{x \mid \exists y \in L_2, \; xy \in L_1\}$ is regular.
- (C) If $L \cup R$ is regular and $R$ is regular, then $L$ need not be regular.
- (D) Every finite language is regular.

<details>
<summary>Solution</summary>

**Answer**: **(A)**

- **(A) is FALSE**: $\Sigma^*$ is regular (for $\Sigma = \{a, b\}$), and $\{a^n b^n \mid n \ge 0\} \subseteq \Sigma^*$ is non-regular.
- **(B) is TRUE**: Right quotient of a regular language $L_1$ by *any* language $L_2$ is regular. Proof sketch: Take a DFA $M$ for $L_1$ and change its accepting states to $F' = \{q \in Q \mid \exists y \in L_2, \; \hat{\delta}(q, y) \in F\}$. Notice $F'$ is a finite subset of $Q$, so $M' = (Q, \Sigma, \delta, q_0, F')$ is still a valid DFA!
- **(C) is TRUE**: Take $R = \Sigma^*$ and $L = \{a^n b^n \mid n \ge 0\}$. Then $L \cup R = \Sigma^*$ (regular), $R$ is regular, yet $L$ is non-regular.
- **(D) is TRUE**: Any finite language $L = \{w_1, \dots, w_k\}$ can be written as the regular expression $w_1 + w_2 + \cdots + w_k$ (or $\emptyset$ if $k = 0$).

</details>

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Let $L \subseteq \{a, b\}^*$ be a language. Which of the following guarantees that $L$ is **regular**?
- (A) $L$ satisfies the Pumping Lemma for regular languages.
- (B) $\overline{L}$ is regular.
- (C) There exists a regular language $R$ such that $L \cap R = \emptyset$ and $L \cup R = \{a, b\}^*$.
- (D) $L$ is a finite union of regular languages.

<details>
<summary>Solution</summary>

**Answer**: **(B), (C), (D)**

- **(A) is WRONG**: The Pumping Lemma is a *necessary* condition, not sufficient. Non-regular languages can satisfy the Pumping Lemma (e.g., $\{a b^n c^n\} \cup \{a^i b^j c^k \mid i \neq 1\}$).
- **(B) is CORRECT**: Regular languages are closed under complementation, so $L = \overline{\overline{L}}$ is regular.
- **(C) is CORRECT**: $L \cap R = \emptyset$ and $L \cup R = \Sigma^*$ means $L = \overline{R}$. Since $R$ is regular, $\overline{R} = L$ is regular.
- **(D) is CORRECT**: Regular languages are closed under finite union (by induction from binary union). *(Watch out: infinite union would be FALSE!)*

</details>

---

### Q4. [ORIGINAL PRACTICE — MCQ]
Consider the language equation $R = b + R(\varepsilon + a)$ over $\Sigma = \{a, b\}$. Which of the following is true?
- (A) $R = b a^*$ is the unique solution.
- (B) $R = b(\varepsilon + a)^*$ is the unique solution.
- (C) $R = b a^*$ is a solution, and it is not unique.
- (D) The equation has no solution.

<details>
<summary>Solution</summary>

**Answer**: **(C)**

Here $P = \varepsilon + a$, so $\varepsilon \in L(P)$. Thus **Arden's Theorem's uniqueness condition ($\varepsilon \notin L(P)$) does NOT hold**!
- $R = QP^* = b(\varepsilon + a)^* = b a^*$ is indeed *a* solution: $b + (ba^*)(\varepsilon + a) = b + ba^* + ba^+ = ba^*$.
- However, it is **not unique**: for instance, $R = (b + aa)a^*$ also satisfies $b + (b + aa)a^*(\varepsilon + a) = b + (b + aa)a^* = (b + aa)a^*$.
- **Distractor trap**: (A) and (B) both blindly apply Arden's theorem without checking $\varepsilon \notin L(P)$.

</details>

---

### Q5. [ORIGINAL PRACTICE — NAT]
An NFA $N$ has $4$ states over $\Sigma = \{0, 1\}$. What is the **maximum** number of states in the minimal DFA equivalent to $N$? (Note: $\emptyset$ is a valid subset state if reachable.)

<details>
<summary>Solution</summary>

**Answer**: `16`

By subset construction, an $n$-state NFA can have up to $2^n$ reachable states in the equivalent DFA. For $n = 4$, $2^4 = 16$. (In fact, for $L_3 = \{w \in \{0,1\}^* \mid 3\text{-rd symbol from right is } 1\}$? Wait: $L_3$ needs a $4$-state NFA and $2^3 = 8$-state DFA; to achieve all $2^4 = 16$ states with a $4$-state NFA, one uses a permutation/reset-style NFA over a binary alphabet, which is a known tight bound: $2^n$ is achievable for $n$-state NFAs over $\{0, 1\}$!)

</details>

---

### Q6. [ORIGINAL PRACTICE — MCQ]
Let $L_1 = \{a^n b^m \mid n \neq m\}$ and $L_2 = \{a^n b^m \mid n, m \ge 0\}$. Which of the following is true?
- (A) $L_1$ is regular because $L_2$ is regular and $L_1 \subseteq L_2$.
- (B) $L_1$ is not regular because $\overline{L_1} \cap a^* b^* = \{a^n b^n \mid n \ge 0\}$.
- (C) $L_1$ is regular because it can be written as $\{a^n b^m \mid n < m\} \cup \{a^n b^m \mid n > m\}$.
- (D) $L_1$ is not regular because its complement $\overline{L_1}$ is finite.

<details>
<summary>Solution</summary>

**Answer**: **(B)**

- **(B) is CORRECT**: If $L_1$ were regular, then $\overline{L_1}$ would be regular, and $\overline{L_1} \cap a^* b^*$ (intersection of two regular languages) would be regular. But $\overline{L_1} \cap a^* b^* = \{a^n b^n \mid n \ge 0\}$, which is famously non-regular. Contradiction!
- **(A) is WRONG**: Subsets of regular languages need not be regular.
- **(C) is WRONG**: Neither $\{a^n b^m \mid n < m\}$ nor $\{a^n b^m \mid n > m\}$ is regular; union of two non-regular languages can be regular or non-regular, and here it is non-regular.
- **(D) is WRONG**: $\overline{L_1}$ is infinite (it contains $\{a^n b^n \mid n \ge 0\}$ as well as strings not in $a^* b^*$).

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q23` | CS 2024 | MSQ (1M) | Closure Properties of Regular Languages | `C;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q61` | CS 2024 | NAT (2M) | Counting Strings Not Matched by Regular Expressions | `44 to 44` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q28` | CS 2025 | MSQ (1M) | NFA to DFA State Bounds | `D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q44` | CS 2025 | MCQ (2M) | Regularity of Concatenated Pattern Languages | `C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q59` | CS 2025 | NAT (2M) | FSM / Mealy Machine State Minimization | `5 to 5` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q26` | CS 2026 | MSQ (1M) | NFA to Minimal DFA State Count Bounds | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q51` | CS 2026 | MSQ (2M) | Regularity of Intersection & Closure Properties | `C` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary
1. **DFA $\equiv$ NFA $\equiv$ $\varepsilon$-NFA $\equiv$ Regular Expressions $\equiv$ Regular Languages**.
2. **Subset construction** converts an $n$-state NFA to a DFA with at most $2^n$ states.
3. **Myhill–Nerode Theorem**: $L$ is regular $\iff \text{index}(\equiv_L) < \infty$. Minimum DFA states $= \text{index}(\equiv_L)$. Always remove **unreachable** states before minimizing!
4. **Arden's Theorem**: $R = Q + RP \implies R = QP^*$ is **unique iff $\varepsilon \notin L(P)$**.
5. **Pumping Lemma**: Necessary for regularity, **not sufficient** (converse is false).
6. **Closure**: Regular languages are closed under $\cup, \cap, \overline{\phantom{L}}, \cdot, *, R, h, h^{-1}$, quotient, and *finite* boolean ops; **NOT** closed under infinite union/intersection or subsets.
7. **Decidability**: Membership, Emptiness, Finiteness, Universality, Equivalence, and Containment are **all decidable** for Regular Languages.

### Common Mistakes to Avoid
- **Flipping final/non-final states on an NFA** to get the complement: **WRONG!** You must convert to a *complete* DFA first.
- **Forgetting unreachable states** during DFA minimization: unreachable states do not belong in the minimal DFA.
- **Assuming $\emptyset^* = \emptyset$**: **WRONG!** $\emptyset^* = \{\varepsilon\}$.
- **Assuming Pumping Lemma proves regularity**: It can only **disprove** regularity!

### Quick Recall Questions
1. *What is the output length of a Moore machine vs. a Mealy machine on an input of length $n$?*
   - **Ans**: Moore outputs $n + 1$ symbols; Mealy outputs $n$ symbols.
2. *When is $L(M)$ infinite for a trimmed $n$-state DFA $M$?*
   - **Ans**: When there is a directed cycle on a path from $q_0$ to $F$ (equivalently, $M$ accepts a string $w$ with $n \le |w| < 2n$).
3. *Is $L_1 / L_2$ regular if $L_1$ is regular and $L_2$ is undecidable?*
   - **Ans**: **Yes!** Quotient of a regular language by *any* language is always regular.

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total: 8 marks (Q1–Q2: 1 mark each, $-1/3$ for MCQ; Q3–Q5: 2 marks each, $-2/3$ for MCQ, $0$ for MSQ/NAT). Target: $\ge 6.5/8$ ($\ge 80\%$) without notes.

1. **[1 Mark — MCQ]** Which of the following regular expressions is equivalent to $(a^* + b^*)^*$?
   - (A) $(a + b)^*$
   - (B) $a^* b^*$
   - (C) $(a^* b)^*$
   - (D) $a^* + b^*$

2. **[1 Mark — MCQ]** Let $M$ be a complete DFA with $n$ states. If $L(M)$ is finite, what is the maximum possible length of a string in $L(M)$?
   - (A) $n$
   - (B) $n - 1$
   - (C) $2n - 1$
   - (D) $2^n$

3. **[2 Marks — NAT]** What is the minimum number of states in a DFA over $\{a, b\}$ that accepts all strings containing `aba` as a substring?

4. **[2 Marks — MSQ]** Which of the following languages over $\{a, b\}$ are **regular**?
   - (A) $\{w \mid \#_a(w) \equiv \#_b(w) \pmod 3\}$
   - (B) $\{w \mid \#_a(w) = \#_b(w)\}$
   - (C) $\{a^n b^m \mid n \ge 0, m \ge 0, n + m \text{ is even}\}$
   - (D) $\{a^n b^m \mid n \ge 100, m \le 50\}$

5. **[2 Marks — MCQ]** Let $L_1$ be regular and $L_2$ be non-regular. Which of the following MUST be true?
   - (A) $L_1 \cup L_2$ is non-regular.
   - (B) $L_1 \cap L_2$ is non-regular.
   - (C) $L_2 \setminus L_1$ is non-regular if $L_1$ is finite.
   - (D) $L_1 \cdot L_2$ is non-regular.

<details>
<summary>Answer Key & Step-by-Step Solutions</summary>

1. **(A)**: $(a^* + b^*)^* = (a + b)^* = \Sigma^*$. Option (B) misses `ba`, (C) misses `a` alone? No, wait: $(a^* b)^*$ misses strings ending in `a`, (D) misses `ab`.
2. **(B)**: By Pigeonhole Principle, any string of length $\ge n$ visits at least $n + 1$ states, forcing a cycle. Since $L(M)$ is finite, no accepting path can have a cycle, so max length is $n - 1$.
3. **`4`**: States track longest suffix of input that is a prefix of `aba`: $\varepsilon$ (0), `a` (1), `ab` (2), `aba` (3, accepting trap). All 4 are reachable and pairwise distinguishable.
4. **(A), (C), (D)**:
   - (A) Regular: track $(\#_a - \#_b) \bmod 3$ in 3 states.
   - (B) Non-regular: unbounded counting.
   - (C) Regular: $a^* b^* \cap (\text{even-length strings}) = ((aa)^*(bb)^* \cup a(aa)^* b(bb)^*)$.
   - (D) Regular: $a^{100} a^* (\varepsilon + b + b^2 + \cdots + b^{50})$.
5. **(C)**: If $L_1$ is finite, $L_2 = (L_2 \setminus L_1) \cup (L_2 \cap L_1)$. Since $L_2 \cap L_1 \subseteq L_1$ is finite (hence regular), if $L_2 \setminus L_1$ were regular, $L_2$ would be the union of two regular languages, hence regular—contradiction! Counterexamples for others: (A) $L_1 = \Sigma^*$; (B) $L_1 = \emptyset$; (D) $L_1 = \emptyset$ (or $L_1 = \Sigma^*$ if $L_2$ contains $\varepsilon$, then $L_1 L_2 = \Sigma^*$).

</details>

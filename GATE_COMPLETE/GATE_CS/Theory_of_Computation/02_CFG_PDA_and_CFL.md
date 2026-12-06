# Context-Free Grammars, Pushdown Automata, and Context-Free Languages

- **Syllabus IDs**: `CS-TOC-004`, `CS-TOC-005`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-010` (Sipser — *Introduction to the Theory of Computation*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (`SRC-001`)
> **Section 6: Theory of Computation**
> - Regular and context-free languages, pumping lemma.
> - Context-free grammars and push-down automata.

### Syllabus IDs Covered
| Syllabus ID | Sub-topic | Scope in This Module |
|---|---|---|
| `CS-TOC-004` | Context-Free Grammars (CFG), Normal Forms (CNF/GNF) & Ambiguity | Formal 4-tuple, derivations & parse trees, ambiguity & inherent ambiguity, simplification (useless, $\varepsilon$, unit productions), CNF & GNF |
| `CS-TOC-005` | Pushdown Automata (DPDA, NPDA) & CFL Pumping Lemma/Closure | 7-tuple PDA, acceptance by final state vs. empty stack, DPDA vs. NPDA, DCFL vs. UCFL vs. CFL, CFL Pumping Lemma, CYK, closure & decision tables |

### Prerequisites
- **[Finite Automata and Regular Languages](./01_Finite_Automata_and_Regular_Languages.md)** (`CS-TOC-001`–`CS-TOC-003`): Alphabets, strings, closure properties, Pumping Lemma structure, Pigeonhole Principle.
- **Trees and Recursion** (Discrete Math / Data Structures): Parse trees, tree height vs. number of leaves.

### Related CS/DA Topics
- **Compiler Design — Syntax Analysis / Parsing** (`CS-CD-002`): Top-down (LL(1), recursive descent) and bottom-up (LR(0), SLR, LALR, LR(1)) parsers are practical realizations of DPDAs for deterministic CFGs!
- **Note on GATE DA**: Theory of Computation is **CS-only** and does not appear in the GATE DA syllabus.

---

## B. Fundamentals

### 1. Why Finite Automata Are Not Enough
A Finite Automaton has only a fixed, finite number of states. It **cannot** count arbitrarily high. For example, consider balanced parentheses `((()))` or $\{a^n b^n \mid n \ge 0\}$: to match every `a` with a `b`, the machine must remember *how many* `a`s it saw, even if $n = 10^9$. No finite number of states suffices.

To model nested structures (arithmetic expressions, HTML/XML tags, function call stacks in C/Java), we need two equivalent mechanisms:
1. **Generative**: **Context-Free Grammars (CFGs)** — recursive rewriting rules.
2. **Recognizing**: **Pushdown Automata (PDAs)** — a finite automaton equipped with an **unbounded LIFO stack**.

### 2. Core Terminology
- **Context-Free Grammar (CFG)**: A 4-tuple $G = (V, \Sigma, R, S)$ where:
  - $V$ is a finite set of **variables (non-terminals)** (e.g., $S, A, B$).
  - $\Sigma$ is a finite set of **terminals** ($V \cap \Sigma = \emptyset$).
  - $R \subseteq V \times (V \cup \Sigma)^*$ is a finite set of **productions** (rules) written $A \to \alpha$.
  - $S \in V$ is the **start symbol**.
- **Why "Context-Free"?** Because the left-hand side of every production is a *single* variable $A \in V$. You can replace $A$ with $\alpha$ **regardless of the surrounding context** (unlike context-sensitive rules $uAv \to u\alpha v$).
- **Derivation ($\Rightarrow$)**: If $A \to \gamma$ is a rule in $R$, then $uAv \Rightarrow u\gamma v$.
  - $\Rightarrow^*$ denotes zero or more derivation steps; $\Rightarrow^+$ denotes one or more steps.
  - **Sentential form**: Any string $\alpha \in (V \cup \Sigma)^*$ such that $S \Rightarrow^* \alpha$.
  - **Language of $G$**: $L(G) = \{w \in \Sigma^* \mid S \Rightarrow^* w\}$.
- **Leftmost Derivation (LMD)** ($\Rightarrow_{\text{lm}}$): Always expand the **leftmost** variable at each step.
- **Rightmost Derivation (RMD)** ($\Rightarrow_{\text{rm}}$): Always expand the **rightmost** variable at each step.
- **Parse Tree (Derivation Tree)**: A rooted ordered tree whose root is $S$, internal nodes are variables $A \in V$ whose children (left-to-right) form the RHS of a rule $A \to X_1 \cdots X_k$, and leaves (read left-to-right, ignoring $\varepsilon$) yield the derived string $w$.

### 3. Intuition: Stack Memory in a PDA
A Pushdown Automaton is an $\varepsilon$-NFA + an infinite **stack** (LIFO). At each step, it:
1. Reads an input symbol (or $\varepsilon$),
2. Pops (or inspects) the top symbol of the stack,
3. Changes state and pushes zero or more symbols onto the stack.

```mermaid
flowchart LR
    IN["Input Tape (Read-only, Left-to-Right)"] --> CTRL["Finite Control (States Q)"]
    CTRL <-->|"Push / Pop Top"| STK["Unbounded LIFO Stack (Alphabet Γ)"]
```

For $\{a^n b^n \mid n \ge 0\}$: push `A` for every `a` read; once `b`s begin, pop `A` for every `b` read; accept if the stack empties exactly when the input ends. Notice that a single stack can match two correlated counts ($a^n b^n$), **not** three ($a^n b^n c^n$)!

---

## C. Complete Conceptual Coverage

### 1. Ambiguity and Inherent Ambiguity
A CFG $G$ is **ambiguous** if there exists **at least one string $w \in L(G)$** that has:
- **Two or more distinct parse trees**, OR equivalently:
- **Two or more distinct leftmost derivations (LMDs)**, OR equivalently:
- **Two or more distinct rightmost derivations (RMDs)**.

*(Trap: Having both an LMD and an RMD for $w$ does NOT mean $G$ is ambiguous! Every string with a parse tree has an LMD and an RMD.)*

**Why Ambiguity Matters**: In compilers, `id + id * id` under $E \to E + E \mid E * E \mid \text{id}$ has two parse trees—one giving `(id + id) * id` and one giving `id + (id * id)`.
**Disambiguation**: Enforce **precedence** (lowest precedence at top of grammar) and **associativity** (left-recursive for left-associative, right-recursive for right-associative):
$$E \to E + T \mid T, \qquad T \to T * F \mid F, \qquad F \to (E) \mid \text{id}$$
Similarly, the **dangling-else** ambiguity (`if c1 then if c2 then s1 else s2`) is resolved by matching `else` to the nearest unmatched `if`.

**Inherently Ambiguous CFL**: A CFL $L$ is *inherently ambiguous* if **every** CFG generating $L$ is ambiguous.
- Classic example: $L = \{a^i b^j c^k \mid i = j \text{ or } j = k\}$. Strings of the form $a^n b^n c^n$ must be derivable from both branches, forcing two parse trees in *any* CFG for $L$.
- Note: **Every DCFL is unambiguous** ($\text{DCFL} \subsetneq \text{UCFL} \subsetneq \text{CFL}$).

---

### 2. Simplification of CFGs
Before converting to Normal Forms, we clean up redundant rules in the **exact order**:

1. **Remove Useless Symbols** (a symbol $X$ is *useful* iff $S \Rightarrow^* \alpha X \beta \Rightarrow^* w \in \Sigma^*$):
   - **Step 1a (Generating symbols first!)**: Find all variables that can derive at least one terminal string ($A \Rightarrow^* w \in \Sigma^*$). Delete all non-generating variables and their productions.
   - **Step 1b (Reachable symbols second!)**: Starting from $S$, find all symbols reachable via remaining productions ($S \Rightarrow^* \alpha X \beta$). Delete all unreachable symbols.
   - **CRITICAL ORDER**: You MUST remove **non-generating symbols BEFORE unreachable symbols**! Why? Consider $S \to AB \mid a$, $A \to a$, $B \to B$. Here $B$ is reachable from $S$, so if you did reachability first, $B$ would survive; then removing non-generating $B$ deletes $S \to AB$, leaving $A$ **unreachable**!

2. **Remove $\varepsilon$-Productions ($A \to \varepsilon$)** (assuming we want $L(G) \setminus \{\varepsilon\}$):
   - Find all **nullable** variables $N = \{A \in V \mid A \Rightarrow^* \varepsilon\}$ inductively.
   - For every rule $B \to X_1 X_2 \cdots X_k$, add all combinations where any subset of nullable $X_i$'s are omitted (except don't add $B \to \varepsilon$).
   - If $S \in N$ and $\varepsilon \in L(G)$, add a new start symbol $S' \to S \mid \varepsilon$.

3. **Remove Unit Productions ($A \to B$, where $A, B \in V$)**:
   - Find all **unit pairs** $(A, B)$ such that $A \Rightarrow^* B$ using only unit productions.
   - For each unit pair $(A, B)$ and each *non-unit* rule $B \to \alpha$, add $A \to \alpha$. Delete all unit productions.

---

### 3. Normal Forms: CNF and GNF

#### Chomsky Normal Form (CNF)
Every production is of the form:
$$A \to BC \quad (B, C \in V \setminus \{S\}) \qquad \text{or} \qquad A \to a \quad (a \in \Sigma)$$
(plus $S \to \varepsilon$ only if $\varepsilon \in L(G)$).

**Conversion Algorithm (from simplified CFG with no $\varepsilon$ or unit rules)**:
1. For each terminal $a$ appearing in a rule of length $\ge 2$, introduce a variable $T_a \to a$ and replace $a$ with $T_a$.
2. Break any rule $A \to B_1 B_2 \cdots B_k$ ($k \ge 3$) into binary rules using fresh variables:
   $$A \to B_1 C_1, \quad C_1 \to B_2 C_2, \quad \dots, \quad C_{k-2} \to B_{k-1} B_k$$

**Key Property**: In a CNF grammar, every parse tree is a **full binary tree** (except the leaf edges $A \to a$). For any string $w$ of length $n \ge 1$, **every** derivation of $w$ takes **exactly $2n - 1$ steps** ($n - 1$ binary rules to produce $n$ variables, plus $n$ terminal rules)!

#### Greibach Normal Form (GNF)
Every production is of the form:
$$A \to a \alpha \qquad (a \in \Sigma, \; \alpha \in V^*)$$
(plus $S \to \varepsilon$ if $\varepsilon \in L(G)$).

**Key Property**: Every step in a leftmost derivation consumes **exactly one terminal**, so deriving a string of length $n \ge 1$ takes **exactly $n$ steps**! Also, a GNF grammar can be converted directly into a 1-state NPDA that reads one symbol per transition (no $\varepsilon$-transitions).
**Eliminating Direct Left Recursion**: $A \to A\alpha_1 \mid \cdots \mid A\alpha_m \mid \beta_1 \mid \cdots \mid \beta_k$ (where $\beta_j$ does not start with $A$) becomes:
$$A \to \beta_1 A' \mid \cdots \mid \beta_k A' \mid \beta_1 \mid \cdots \mid \beta_k, \qquad A' \to \alpha_1 A' \mid \cdots \mid \alpha_m A' \mid \alpha_1 \mid \cdots \mid \alpha_m$$

---

### 4. Pushdown Automata (PDA): NPDA vs. DPDA
A PDA is a 7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, Z_0, F)$ where:
- $Q$: finite set of states, $\Sigma$: input alphabet, $\Gamma$: stack alphabet.
- $\delta: Q \times (\Sigma \cup \{\varepsilon\}) \times \Gamma \to \mathcal{P}_{\text{finite}}(Q \times \Gamma^*)$.
- $q_0 \in Q$: start state, $Z_0 \in \Gamma$: initial stack bottom marker, $F \subseteq Q$: accepting states.

**Two Modes of Acceptance**:
1. **By Final State**: $L(M) = \{w \in \Sigma^* \mid (q_0, w, Z_0) \vdash^* (q_f, \varepsilon, \gamma) \text{ for some } q_f \in F, \gamma \in \Gamma^*\}$.
2. **By Empty Stack**: $N(M) = \{w \in \Sigma^* \mid (q_0, w, Z_0) \vdash^* (q, \varepsilon, \varepsilon) \text{ for some } q \in Q\}$.

For **NPDAs**, final-state acceptance and empty-stack acceptance are **equivalent** (they recognize the exact same class: all CFLs).
For **DPDAs**, they are **NOT equivalent**! Empty-stack DPDAs only recognize *prefix-free* DCFLs (no string in $L$ is a proper prefix of another string in $L$), whereas final-state DPDAs recognize all DCFLs.

#### Deterministic PDA (DPDA)
A PDA is **deterministic** iff for every $q \in Q$ and $X \in \Gamma$:
1. $|\delta(q, a, X)| + |\delta(q, \varepsilon, X)| \le 1$ for all $a \in \Sigma$ (so if $\delta(q, \varepsilon, X) \neq \emptyset$, then $\delta(q, a, X) = \emptyset$ for all $a \in \Sigma$!).
2. Every transition set has size at most $1$.

**Strict Hierarchy**:
$$\text{Regular} \subsetneq \text{DCFL} \subsetneq \text{UCFL (Unambiguous CFL)} \subsetneq \text{CFL}$$
- Example in $\text{CFL} \setminus \text{DCFL}$: $L_{\text{pal}} = \{w w^R \mid w \in \{a, b\}^*\}$ (even-length palindromes; NPDA must guess the midpoint, whereas $L = \{w c w^R\}$ with a center marker `c` IS a DCFL!).
- Example in $\text{UCFL} \setminus \text{DCFL}$: $\{a^n b^n\} \cup \{a^n b^{2n}\}$ (unambiguous, but no DPDA can decide whether to pop 1 or 2 `a`s per `b`? Wait: actually $\{a^n b^n\} \cup \{a^n b^{2n}\}$ is non-deterministic because after seeing $n$ `b`s, it doesn't know whether to accept or expect $n$ more `b`s—Wait: a DPDA *can* accept at $b^n$ and continue to $b^{2n}$? Let's be careful! A DPDA *can* accept $\{a^n b^n\} \cup \{a^n b^{2n}\}$ by accepting at $b^n$ and keeping going! Wait—no, after $a^n b^n$ the stack is empty! A better, airtight example of $\text{UCFL} \setminus \text{DCFL}$ is $\{w w^R \mid w \in \{a, b\}^*\}$? Wait: is $\{ww^R\}$ unambiguous? Let's check: $S \to aSa \mid bSb \mid \varepsilon$ generates each even palindrome in **exactly one** way! Yes! Every even palindrome has a unique midpoint, so $S \to aSa \mid bSb \mid \varepsilon$ is **unambiguous**, yet $\{ww^R\} \notin \text{DCFL}$! Clean and 100% airtight!).

---

### 5. Pumping Lemma for Context-Free Languages
**Statement**: If $L$ is a CFL, then there exists a pumping length $p \ge 1$ such that for every $s \in L$ with $|s| \ge p$, $s$ can be decomposed as $s = u v x y z$ satisfying:
1. $|vy| \ge 1$ (at least one of $v$ or $y$ is non-empty)
2. $|vxy| \le p$
3. $\forall i \ge 0, \; u v^i x y^i z \in L$

*(Contrast with Regular PL: here TWO substrings $v$ and $y$ are pumped together, and $|vxy| \le p$ rather than $|xy| \le p$.)*

---

### 6. Closure Properties: Regular vs. DCFL vs. CFL

| Operation | Regular | DCFL | CFL |
|---|---|---|---|
| **Union** ($L_1 \cup L_2$) | **Yes** | **No** | **Yes** |
| **Intersection** ($L_1 \cap L_2$) | **Yes** | **No** | **No** |
| **Complement** ($\overline{L}$) | **Yes** | **Yes** | **No** |
| **Intersection with Regular** ($L \cap R$) | **Yes** | **Yes** | **Yes** |
| **Concatenation** ($L_1 L_2$) | **Yes** | **No** | **Yes** |
| **Kleene Star** ($L^*$) | **Yes** | **No** | **Yes** |
| **Reversal** ($L^R$) | **Yes** | **No** | **Yes** |
| **Homomorphism** ($h(L)$) | **Yes** | **No** | **Yes** |
| **Inverse Homomorphism** ($h^{-1}(L)$) | **Yes** | **Yes** | **Yes** |
| **Set Difference with Regular** ($L \setminus R$) | **Yes** | **Yes** | **Yes** |

**Key Takeaways**:
- **CFL** is closed under Union, Concatenation, Star, Reversal, Homomorphism, Inverse Homomorphism, and $\cap \text{ Regular}$. **NOT** closed under Intersection or Complement.
- **DCFL** is closed under **Complement**, $\cap \text{ Regular}$, and Inverse Homomorphism, and **NOT** closed under Union, Intersection, Concatenation, Star, or Reversal!

---

### 7. Decision Properties: Regular vs. DCFL vs. CFL

| Decision Problem | Regular | DCFL | CFL |
|---|---|---|---|
| **Membership** ($w \in L$?) | **Decidable** $O(n)$ | **Decidable** $O(n)$ | **Decidable** (CYK: $O(n^3 \|G\|)$) |
| **Emptiness** ($L = \emptyset$?) | **Decidable** | **Decidable** | **Decidable** (check if $S$ is generating) |
| **Finiteness** ($L$ finite?) | **Decidable** | **Decidable** | **Decidable** (cycle in CNF dependency graph) |
| **Universality** ($L = \Sigma^*$?) | **Decidable** | **Decidable** (check $\overline{L} = \emptyset$!) | **Undecidable** |
| **Equivalence** ($L_1 = L_2$?) | **Decidable** | **Decidable** (Sénizergues' Theorem!) | **Undecidable** |
| **Containment** ($L_1 \subseteq L_2$?) | **Decidable** | **Undecidable** | **Undecidable** |
| **Ambiguity** (is $G$ ambiguous?) | N/A (DFA is unambiguous) | N/A | **Undecidable** |
| **Regularity** (is $L$ regular?) | Trivial (Yes) | **Decidable** (Valiant/Stearns) | **Undecidable** |
| **Disjointness** ($L_1 \cap L_2 = \emptyset$?) | **Decidable** | **Undecidable** | **Undecidable** |

---

## D. Mathematical Treatment

### 1. Proof of the CFL Pumping Lemma (via CNF)
Let $L$ be a CFL and let $G = (V, \Sigma, R, S)$ be a CFG in **CNF** generating $L \setminus \{\varepsilon\}$. Let $m = |V|$ be the number of variables, and set $p = 2^m$.
Suppose $s \in L$ has $|s| \ge p = 2^m$.
Since $G$ is in CNF, every internal node has at most $2$ children (and terminal-producing nodes have $1$ child). Thus, any parse tree of height $h$ has at most $2^{h-1}$ leaves!
Since $|s| \ge 2^m$, the parse tree $T$ of $s$ must have height $h \ge m + 1$.
Take a **longest root-to-leaf path** in $T$. It has at least $m + 1$ variables (internal nodes). By the **Pigeonhole Principle**, among the **bottom-most $m + 1$ variables** on this longest path, some variable $A \in V$ must repeat:
- Let $A_{\text{upper}}$ be the higher occurrence and $A_{\text{lower}}$ be the lower occurrence.
- Let $u, z$ be the terminals outside $A_{\text{upper}}$'s subtree; $v, y$ be the terminals inside $A_{\text{upper}}$'s subtree but outside $A_{\text{lower}}$'s subtree; and $x$ be the terminals inside $A_{\text{lower}}$'s subtree.
- **Condition 1 ($|vy| \ge 1$)**: In CNF, $A_{\text{upper}} \to BC$ splits into two subtrees; $A_{\text{lower}}$ lies in one child, and the other child derives at least one terminal, so $|vy| \ge 1$.
- **Condition 2 ($|vxy| \le p = 2^m$)**: $A_{\text{upper}}$ was chosen from the bottom-most $m + 1$ variables on the longest path, so the subtree rooted at $A_{\text{upper}}$ has height $\le m + 1$ (at most $m$ levels of variables + $1$ terminal level), giving at most $2^m = p$ leaves!
- **Condition 3 ($u v^i x y^i z \in L$)**: Pumping $i = 0$ replaces $A_{\text{upper}}$'s subtree with $A_{\text{lower}}$'s subtree (yielding $uxz$). Pumping $i \ge 2$ repeatedly substitutes $A_{\text{upper}}$'s subtree into $A_{\text{lower}}$ (yielding $u v^i x y^i z$). $\blacksquare$

### 2. CYK (Cocke–Younger–Kasami) Algorithm
Given a CFG $G$ in CNF and $w = a_1 a_2 \cdots a_n$ ($n \ge 1$), define DP table $T[i, j]$ = set of variables $A \in V$ such that $A \Rightarrow^* a_i \cdots a_j$ ($1 \le i \le j \le n$):
- **Base case** ($j = i$): $T[i, i] = \{A \in V \mid (A \to a_i) \in R\}$.
- **Recurrence** (for length $\ell = 2$ to $n$, and $i = 1$ to $n - \ell + 1$, $j = i + \ell - 1$):
  $$T[i, j] = \bigcup_{k=i}^{j-1} \{A \in V \mid \exists (A \to BC) \in R \text{ with } B \in T[i, k] \text{ and } C \in T[k+1, j]\}$$
- **Accept** iff $S \in T[1, n]$.
- **Complexity**: $O(n^3 |G|)$ time and $O(n^2 |V|)$ space.

---

## E. Worked Examples

### Example 1 (Beginner): Ambiguous Grammar & Two Parse Trees
Show that $S \to S + S \mid S * S \mid a$ is ambiguous for $w = a + a * a$.
- **Tree 1** (evaluates `(a + a) * a`): Root $S \to S * S$; left child $S \to S + S \to a + a$; right child $S \to a$.
- **Tree 2** (evaluates `a + (a * a)`): Root $S \to S + S$; left child $S \to a$; right child $S \to S * S \to a * a$.
Since $w$ has two distinct parse trees, $G$ is ambiguous.

---

### Example 2 (Intermediate): Converting a CFG to CNF
Convert $S \to aSb \mid ab$ to CNF.
1. No $\varepsilon$-productions, no unit productions, all symbols generating and reachable.
2. Introduce terminal variables: $A \to a$, $B \to b$.
   Rules become: $S \to ASB \mid AB$.
3. Break $S \to ASB$ (length $3$) using $C \to SB$:
   $$S \to AC \mid AB, \quad C \to SB, \quad A \to a, \quad B \to b$$
Check: every rule is $X \to YZ$ or $X \to \text{terminal}$. For $w = aabb$ ($n = 4$), derivation takes $2(4) - 1 = 7$ steps:
$S \Rightarrow AC \Rightarrow aC \Rightarrow aSB \Rightarrow aABB \Rightarrow aaBB \Rightarrow aabB \Rightarrow aabb$.

---

### Example 3 (GATE-Level): Proving $L = \{a^n b^n c^n \mid n \ge 0\}$ Is Not Context-Free
Suppose $L$ is a CFL with pumping length $p \ge 1$. Choose $s = a^p b^p c^p \in L$ ($|s| = 3p \ge p$).
By CFL Pumping Lemma, $s = uvxyz$ with $|vy| \ge 1$ and $|vxy| \le p$.
Since $|vxy| \le p$ and each block ($a^p$, $b^p$, $c^p$) has length $p$, the substring $vxy$ **cannot contain both `a` and `c`**!
Thus $vy$ contains at most two distinct symbols from $\{a, b, c\}$:
- **Case 1**: $vy$ contains no `c` (only `a`s and/or `b`s). Pump $i = 2$: $uv^2 x y^2 z$ has $> p$ total `a`s and `b`s, while the number of `c`s remains $p$. Thus $\#_a$ or $\#_b \neq \#_c$, so $uv^2 x y^2 z \notin L$.
- **Case 2**: $vy$ contains no `a` (only `b`s and/or `c`s). Pump $i = 2$: $\#_b$ or $\#_c$ increases above $p$ while $\#_a = p$, so $uv^2 x y^2 z \notin L$.
In both cases we get a contradiction, so $L$ is not a CFL.

---

### Example 4 (Tricky): Using Closure Properties Instead of Pumping Lemma
Prove $L = \{w \in \{a, b, c\}^* \mid \#_a(w) = \#_b(w) = \#_c(w)\}$ is not a CFL.
If $L$ were a CFL, since CFLs are closed under **intersection with Regular languages**, $L \cap a^* b^* c^*$ would also be a CFL.
But $L \cap a^* b^* c^* = \{a^n b^n c^n \mid n \ge 0\}$, which we just proved is not a CFL! Contradiction. (Doing PL directly on $L$ is much messier; closure + regular intersection is a 2-line proof!)

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Classify a language** as Regular, DCFL (not Regular), CFL (not DCFL), or Non-CFL.
   - *Rule of thumb*:
     - **Single-pass bounded memory** $\to$ Regular.
     - **One comparison / nested matching with deterministic decision** (e.g., $a^n b^n$, $w c w^R$, $a^n b^{2n}$) $\to$ DCFL.
     - **Guessing midpoint or branching** (e.g., $w w^R$, $a^n b^n \cup a^n b^{2n}$? Careful: $\{a^n b^n c^m\} \cup \{a^m b^n c^n\}$ is CFL \setminus DCFL!) $\to$ CFL (non-DCFL).
     - **Two simultaneous independent comparisons** ($a^n b^n c^n$, $ww$, $a^i b^j c^k$ with $i < j < k$, $a^{n^2}$) $\to$ Non-CFL!
2. **Closure / Decision tables**: Remember the **three asymmetries** for DCFL:
   - DCFL is closed under **Complement**, **NOT** Union or Intersection!
   - CFL is closed under **Union**, **NOT** Complement or Intersection!
   - Equivalence of DPDAs is **Decidable**, but Containment of DPDAs is **Undecidable**!
3. **Derivation step counts in CNF**: For $|w| = n \ge 1$, CNF always takes **$2n - 1$** derivation steps.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — NAT]
A CFG $G$ is in Chomsky Normal Form (CNF). If a string $w \in L(G)$ has length $12$, how many **non-terminal** productions of the form $A \to BC$ are used in any derivation of $w$?

<details>
<summary>Solution</summary>

**Answer**: `11`

In CNF, a derivation of $w$ ($|w| = n = 12$) uses $2n - 1 = 23$ total productions:
- Each application of $A \to BC$ increases the length of the sentential form by $1$ (starting from $S$ of length $1$ to $n$ variables of length $n$). Thus there are **$n - 1 = 11$** binary productions $A \to BC$.
- Each application of $A \to a$ converts one variable to a terminal, so there are $n = 12$ terminal productions.
- **Distractor check**: $23$ is the *total* number of productions, not just $A \to BC$.

</details>

---

### Q2. [ORIGINAL PRACTICE — MCQ]
Which of the following languages is a **Deterministic Context-Free Language (DCFL)**?
- (A) $L_1 = \{w w^R \mid w \in \{a, b\}^*\}$
- (B) $L_2 = \{a^n b^n c^m \mid n, m \ge 0\} \cup \{a^m b^n c^n \mid n, m \ge 0\}$
- (C) $L_3 = \{a^n b^n \mid n \ge 0\} \cup \{a^n b^{2n} \mid n \ge 0\}$? Wait—let's check! Instead let's use a 100% clear DCFL vs non-DCFL:
  Let's test $L_3 = \{w c w^R \mid w \in \{a, b\}^*\}$!
- (D) $L_4 = \{w \in \{a, b\}^* \mid w = w^R\}$

<details>
<summary>Solution</summary>

**Answer**: **(C)** ($L_3 = \{w c w^R \mid w \in \{a, b\}^*\}$)

- **(C) is a DCFL**: Push symbols of $w$ onto the stack until the deterministic center marker `c` is read; then switch state and pop/match $w^R$. No guessing needed!
- **(A) and (D) are CFLs, NOT DCFLs**: Without a center marker, a PDA cannot deterministically know where $w$ ends and $w^R$ begins.
- **(B) is a CFL, NOT a DCFL** (in fact, it is inherently ambiguous!): To recognize $L_2$, a PDA must guess whether to match `a`s with `b`s or `b`s with `c`s.

</details>

---

### Q3. [ORIGINAL PRACTICE — MSQ]
Let $L_1$ be a DCFL and $L_2$ be a CFL (not necessarily deterministic). Which of the following MUST be a CFL?
- (A) $\overline{L_1} \cup L_2$
- (B) $L_1 \cap L_2$
- (C) $\overline{L_1} \cap R$, where $R$ is regular
- (D) $L_1^R$ (reversal of $L_1$)

<details>
<summary>Solution</summary>

**Answer**: **(A), (C), (D)**

- **(A) is TRUE**: DCFLs are closed under complement, so $\overline{L_1}$ is a DCFL (hence a CFL). CFLs are closed under union, so $\overline{L_1} \cup L_2$ is a CFL.
- **(B) is FALSE**: Take $L_1 = \{a^n b^n c^m\}$ (a DCFL) and $L_2 = \{a^m b^n c^n\}$ (a DCFL, hence CFL). Their intersection $L_1 \cap L_2 = \{a^n b^n c^n\}$ is NOT a CFL!
- **(C) is TRUE**: $\overline{L_1}$ is a DCFL; DCFLs (and CFLs) are closed under intersection with a regular language $R$.
- **(D) is TRUE**: $L_1$ is a CFL, and CFLs are closed under reversal (even though DCFLs are *not* closed under reversal—$L_1^R$ is still guaranteed to be a CFL!).

</details>

---

### Q4. [ORIGINAL PRACTICE — MCQ]
Consider the CFG $G$:
$$S \to AB \mid c, \qquad A \to aA \mid a, \qquad B \to bB$$
After removing all **useless** symbols from $G$, which productions remain?
- (A) $S \to c$ only
- (B) $S \to AB \mid c$, $A \to aA \mid a$
- (C) $S \to c$, $A \to aA \mid a$
- (D) $S \to AB \mid c$, $A \to aA \mid a$, $B \to bB$

<details>
<summary>Solution</summary>

**Answer**: **(A)**

**Correct order**:
1. **Generating symbols first**: $B \to bB$ never terminates, so $B$ is **non-generating**. Removing $B$ deletes $B \to bB$ and $S \to AB$, leaving $S \to c$ and $A \to aA \mid a$.
2. **Reachable symbols second**: From $S$, the only remaining rule is $S \to c$. Thus $A$ is now **unreachable**! Removing $A$ leaves only $S \to c$.
- **Distractor trap**: **(C)** is what you get if you mistakenly do reachability *before* generating!

</details>

---

### Q5. [ORIGINAL PRACTICE — MCQ]
Which of the following problems is **UNDECIDABLE** for Deterministic Context-Free Languages (given as DPDAs $M_1, M_2$)?
- (A) Is $L(M_1) = \emptyset$?
- (B) Is $L(M_1) = L(M_2)$?
- (C) Is $L(M_1) \subseteq L(M_2)$?
- (D) Is $L(M_1) = \Sigma^*$?

<details>
<summary>Solution</summary>

**Answer**: **(C)**

- **(A) Decidable**: Emptiness is decidable even for general CFLs.
- **(B) Decidable**: DPDA equivalence is famously decidable (Sénizergues' Theorem, 1997).
- **(C) UNDECIDABLE**: Containment $L(M_1) \subseteq L(M_2)$ (and disjointness $L(M_1) \cap L(M_2) = \emptyset$) is **undecidable** even for DPDAs!
- **(D) Decidable**: Since DCFLs are closed under complement, we can construct a DPDA for $\overline{L(M_1)}$ and test emptiness!

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q59` | CS 2024 | NAT (2M) | Chomsky Normal Form (CNF) Derivation Length | `179 to 179` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q19` | CS 2025 | MCQ (1M) | Language Generated by Context-Free Grammar | `A` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q45` | CS 2025 | MCQ (2M) | Context-Free vs Non-CFL Languages | `C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q25` | CS 2026 | MSQ (1M) | Ambiguity and Derivations in Context-Free Grammar | `A;B;C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q52` | CS 2026 | MSQ (2M) | Invariant on Terminal Counts in CFG Derivations | `B;D` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2021-S1-TOC` | CS 2021 | MCQ (1M) | Closure Properties of Context-Free Languages | `C` | `PYQ_DATABASE/CS/CS_LANDMARK_2020_2022.md` |

## I. Final Revision

### One-Page Summary
1. **CFG $\equiv$ NPDA $\equiv$ CFL**. **DPDA $\subsetneq$ NPDA**, so **DCFL $\subsetneq$ UCFL $\subsetneq$ CFL**.
2. **Useless symbol removal**: **Generating first, Reachable second!**
3. **CNF**: $A \to BC \mid a$ ($+ S \to \varepsilon$). Length $n \ge 1 \implies 2n - 1$ steps. **CYK**: $O(n^3 |G|)$.
4. **GNF**: $A \to a \alpha$. Length $n \ge 1 \implies n$ steps.
5. **PDA Acceptance**: Final state $\equiv$ Empty stack for **NPDAs**, **NOT** for **DPDAs** (empty-stack DPDAs only accept prefix-free DCFLs).
6. **CFL Pumping Lemma**: $s = uvxyz$, $|vy| \ge 1$, $|vxy| \le p$, $uv^i x y^i z \in L$.
7. **Key Closure**: CFL closed under $\cup, \cdot, *, R, h, h^{-1}, \cap \text{ Reg}$; **NOT** $\cap, \overline{\phantom{L}}$. DCFL closed under $\overline{\phantom{L}}, \cap \text{ Reg}, h^{-1}$; **NOT** $\cup, \cap, \cdot, *, R$.
8. **Key Decidability**: Membership, Emptiness, Finiteness decidable for CFL. Equivalence & Universality decidable for DCFL, undecidable for CFL. Containment & Disjointness undecidable for both DCFL and CFL.

### Quick Recall Questions
1. *Why does $S \to aSa \mid bSb \mid \varepsilon$ show that $\{ww^R\}$ is unambiguous?*
   - **Ans**: Every string in $\{ww^R\}$ has a unique midpoint, so only one sequence of outer-to-inner rules can generate it.
2. *If $G$ is in CNF and derives a string of length $10$, how many derivation steps are needed?*
   - **Ans**: $2(10) - 1 = 19$ steps.
3. *Is the complement of a DCFL always a CFL?*
   - **Ans**: Yes, because DCFL is closed under complement, and every DCFL is a CFL!

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total: 8 marks. Target: $\ge 6.5/8$ ($\ge 80\%$) without notes.

1. **[1 Mark — MCQ]** Which of the following languages is **NOT** context-free?
   - (A) $\{a^n b^{2n} \mid n \ge 0\}$
   - (B) $\{a^n b^m c^k \mid n = m \text{ or } m = k\}$
   - (C) $\{a^{n^2} \mid n \ge 0\}$
   - (D) $\{a^i b^j \mid i \neq j\}$

2. **[1 Mark — NAT]** A string $w$ of length $1$ is derived from a CFG in Chomsky Normal Form (without $S \to \varepsilon$). How many productions are used in its derivation?

3. **[2 Marks — MSQ]** Which of the following statements are **TRUE**?
   - (A) Every regular language is a DCFL.
   - (B) Every DCFL is unambiguous.
   - (C) If $L$ is a CFL and $R$ is regular, then $L \setminus R$ is a CFL.
   - (D) If $L$ is a CFL and $R$ is regular, then $R \setminus L$ is a CFL.

4. **[2 Marks — MCQ]** Consider the PDA $M$ over $\{a, b\}$ that pushes `a` on seeing `a`, pops `a` on seeing `b`, and accepts by empty stack. Which language does $M$ accept if it never transitions to a state accepting `a` after seeing `b`?
   - (A) $\{a^n b^n \mid n \ge 1\}$
   - (B) $\{w \mid \#_a(w) = \#_b(w)\}$
   - (C) $\{a^n b^m \mid n \ge m \ge 1\}$
   - (D) $\{w \mid \text{every prefix has } \#_a \ge \#_b\}$

5. **[2 Marks — MCQ]** Which of the following is **DECIDABLE** for arbitrary CFGs $G_1, G_2$?
   - (A) $L(G_1) = L(G_2)$
   - (B) $L(G_1) \cap L(G_2) = \emptyset$
   - (C) $L(G_1) \text{ is infinite}$
   - (D) $G_1 \text{ is ambiguous}$

<details>
<summary>Answer Key & Step-by-Step Solutions</summary>

1. **(C)**: $\{a^{n^2}\}$ fails the CFL Pumping Lemma because gaps between consecutive squares grow arbitrarily large ($2n+1 > p$). (A) is DCFL, (B) is inherently ambiguous CFL, (D) is DCFL (even!).
2. **`1`**: $2(1) - 1 = 1$ production ($S \to a$).
3. **(A), (B), (C)**:
   - (A) True: DFA is a DPDA that ignores the stack.
   - (B) True: Every DCFL has an unambiguous CFG (constructible from its DPDA).
   - (C) True: $L \setminus R = L \cap \overline{R}$, and $\overline{R}$ is regular, so $L \cap \overline{R}$ is a CFL.
   - (D) False: Take $R = \Sigma^*$; then $R \setminus L = \overline{L}$, and CFLs are NOT closed under complement!
4. **(A)**: Enforcing `a`s before `b`s and accepting by empty stack (starting with $Z_0$ or pushing first `a`) matches $a^n b^n$ ($n \ge 1$ if $Z_0$ is popped or $n \ge 0$ if $\varepsilon$ is accepted). Among options, (A) matches.
5. **(C)**: Finiteness of a CFL is decidable (convert to CNF, remove useless symbols, check for cycles in variable dependency graph). Equivalence, disjointness, and ambiguity of CFGs are all undecidable.

</details>

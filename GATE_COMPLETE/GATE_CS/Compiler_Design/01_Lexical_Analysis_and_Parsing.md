# Lexical Analysis and Parsing

- **Syllabus IDs**: `CS-CD-001`, `CS-CD-002`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-011` (Compilers: Principles, Techniques, and Tools — Aho, Lam, Sethi, Ullman)

---

## A. Syllabus Mapping

- **Official Syllabus Wording** (`SRC-001`, Section 7: Compiler Design):
  > *"Lexical analysis, parsing, syntax-directed translation."*
- **Unique Syllabus IDs**:
  - `CS-CD-001`: Lexical Analysis (Tokens, Lexemes, Regular Definitions)
  - `CS-CD-002`: Top-Down Parsing (LL(1), FIRST/FOLLOW) & Bottom-Up Parsing (LR(0), SLR, LALR, CLR)
- **Prerequisites**:
  - `CS-TOC-002`: Regular Expressions, Finite Automata (NFA, DFA, NFA-to-DFA subset construction, DFA minimization)
  - `CS-TOC-004`: Context-Free Grammars (CFGs), Derivations, Parse Trees, Ambiguity
- **Related CS/DA Topics**:
  - *Theory of Computation (`CS-TOC-002`, `CS-TOC-004`)*: TOC studies regular languages and context-free languages as abstract mathematical sets (membership, closure, decidability). Compiler Design turns those formalisms into deterministic, linear-time **scanners** (DFAs with maximal munch) and **parsers** (`LL(1)`, `LR(1)` pushdown transducers) that also build parse trees and trigger semantic actions.
  - *Next Module*: [02_SDT_Runtime_and_ICG.md](./02_SDT_Runtime_and_ICG.md) (`CS-CD-003` Syntax-Directed Translation).
  - *Note*: Compiler Design is exclusive to **GATE CS** (not in GATE DA).

---

## B. Fundamentals

### 1. Why Does a Compiler Separate Lexical Analysis from Parsing?
Suppose you are reading a C program:
```c
int count = 42 + x;
```
At the lowest level, the source file is just a raw stream of ASCII/Unicode characters: `'i'`, `'n'`, `'t'`, `' '`, `'c'`, `'o'`, `'u'`, `'n'`, `'t'`, `' '`, `'='`, ...

If a parser tried to work directly on individual characters, the grammar would have to describe whitespace, comments, multi-character operators (`==`, `<=`, `->`), and floating-point literals inside every expression rule! Separating **Lexical Analysis (Scanning)** from **Syntax Analysis (Parsing)** gives three huge benefits:
1. **Simplicity**: The parser receives clean, abstract **tokens** (e.g., `KEY_INT`, `ID`, `ASSIGN`, `NUM`) instead of worrying about spaces, tabs, newlines, and `/* ... */` comments.
2. **Efficiency**: Regular expressions compile to **Deterministic Finite Automata (DFAs)** that run in $O(n)$ time with a single character lookahead and no stack, whereas CFG parsing requires a stack.
3. **Portability**: Character-encoding quirks (UTF-8, `\r\n` vs `\n`) are isolated in the lexer's input buffer.

### 2. Tokens, Patterns, and Lexemes
These three terms are frequently confused in exam questions—keep them crystal clear:
- **Token**: A pair $\langle \text{token-name}, \text{attribute-value} \rangle$. The token name is an abstract terminal symbol (e.g., `ID`, `NUM`, `RELOP`) fed to the parser. The attribute value (optional) points to the symbol table entry or holds the numeric value.
- **Pattern**: A rule (usually a **regular expression**) describing the set of strings that can form a particular token. Example: `letter (letter | digit)*` for `ID`.
- **Lexeme**: The actual sequence of characters in the source program that matches the pattern for a token.

**Concrete Example** for `position = initial + rate * 60;`:

| Lexeme | Token Name | Attribute Value |
| :--- | :--- | :--- |
| `position` | `ID` | Pointer to symbol table entry for `position` |
| `=` | `ASSIGN` | — |
| `initial` | `ID` | Pointer to symbol table entry for `initial` |
| `+` | `PLUS` | — |
| `rate` | `ID` | Pointer to symbol table entry for `rate` |
| `*` | `MULT` | — |
| `60` | `NUM` | Integer value `60` |
| `;` | `SEMI` | — |

### 3. Input Buffering and Sentinels
Disk I/O is slow, so lexers read blocks of characters into a **two-buffer scheme** (each buffer of size $N$, e.g., 4096 bytes) using two pointers: `lexemeBegin` and `forward`.
- Without sentinels, advancing `forward` requires **two** checks per character: (1) did `forward` hit the end of the buffer? (2) what character is it?
- By placing a special **sentinel character `EOF`** (which cannot appear in valid source code) at the end of each half-buffer, the lexer performs only **one** check per character in the common case, and only checks which buffer ended when `EOF` is seen!

### 4. What is Parsing? (Top-Down vs. Bottom-Up Intuition)
Given a stream of tokens from the lexer and a Context-Free Grammar $G = (V, T, P, S)$, **parsing** constructs a parse tree rooted at $S$ whose leaves (read left to right) match the token stream—or reports a syntax error.

```
         S                        S
        / \                      / \
       A   B      (Top-Down)    A   B     (Bottom-Up)
      / \   \       |            ^   ^        ^
     a   b   c      v           a b  c        |
   (Start at S,               (Start at leaves a, b, c,
    expand down to a,b,c)      reduce up to S)
```

- **Top-Down Parsing** (e.g., `LL(1)`): Starts at the start symbol $S$ and tries to predict which production to apply to match the input from left to right. Corresponds to building a **leftmost derivation** in forward order.
- **Bottom-Up Parsing** (e.g., `LR(0)`, `SLR(1)`, `LALR(1)`, `CLR(1)`): Starts at the input tokens and repeatedly identifies a substring matching the RHS of a production (a **handle**) and **reduces** it to the LHS non-terminal, until it reaches $S$. Corresponds to tracing a **rightmost derivation in reverse**.

---

## C. Complete Conceptual Coverage

### 1. Lexical Analysis Details

#### Regular Definitions
A **regular definition** is a sequence of named regular expressions $d_1 \to r_1, d_2 \to r_2, \dots, d_n \to r_n$, where each $r_i$ may reference earlier names $d_1, \dots, d_{i-1}$ (no recursion allowed—otherwise it becomes a CFG!).
Example for identifiers and unsigned numbers:
$$\begin{aligned}
\text{digit} &\to [0\text{-}9] \\
\text{digits} &\to \text{digit}^+ \\
\text{letter\_} &\to [A\text{-}Za\text{-}z\_] \\
\text{id} &\to \text{letter\_} (\text{letter\_} \mid \text{digit})^* \\
\text{num} &\to \text{digits} (\text{.} \text{digits})? (\text{E} [+\text{-}]? \text{digits})?
\end{aligned}$$

#### Disambiguation Rules: Maximal Munch & Rule Priority
When scanning `<=` or `while1` or `if`, multiple patterns could match prefixes of the remaining input. Lexers (like `lex`/`flex`) resolve this using two universal rules:
1. **Longest Match (Maximal Munch)**: Always choose the lexeme that matches the **longest** prefix of the input.
   - Input `<=` matches `<=` (2 chars, `LE`), NOT `<` followed by `=`.
   - Input `while1` matches `ID` (6 chars), NOT keyword `while` (5 chars) followed by `1`.
2. **Rule Priority (First Listed)**: If two patterns match the **exact same** longest prefix, choose the pattern listed **first** in the lexer specification.
   - Input `while` matches both keyword `while` and `ID` (both length 5). Because keywords are listed *before* `ID` in the spec, `while` is tokenized as `KW_WHILE`.

#### Error Recovery in Lexical Analysis
When no pattern matches any prefix of the remaining input (e.g., an illegal character `@` in C), the lexer uses **Panic Mode**: delete successive characters from the remaining input until a well-formed token is found (other strategies: insert a missing char, replace a char, transpose two adjacent chars).

---

### 2. Grammar Transformations for Top-Down Parsing

Top-down parsers (`LL`) cannot handle **left recursion** (it causes infinite loops) or **common prefixes** (the parser wouldn't know which production to pick with 1 lookahead).

#### A. Eliminating Immediate Left Recursion
A production $A \to A\alpha \mid \beta$ (where $\beta$ does not begin with $A$) generates $\beta\alpha^*$. Replace it with right recursion:
$$A \to \beta A'$$
$$A' \to \alpha A' \mid \varepsilon$$
In general, for $A \to A\alpha_1 \mid \dots \mid A\alpha_m \mid \beta_1 \mid \dots \mid \beta_n$:
$$A \to \beta_1 A' \mid \dots \mid \beta_n A', \qquad A' \to \alpha_1 A' \mid \dots \mid \alpha_m A' \mid \varepsilon$$

#### B. Eliminating Indirect (General) Left Recursion
Suppose $A \Rightarrow^+ A\alpha$ via $A \to B\gamma$, $B \to A\delta$.
**Algorithm** (order non-terminals $A_1, A_2, \dots, A_n$):
```text
for i = 1 to n:
    for j = 1 to i - 1:
        replace each production A_i -> A_j gamma
        with A_i -> delta_1 gamma | delta_2 gamma | ... | delta_k gamma
        (where A_j -> delta_1 | ... | delta_k are all current A_j-productions)
    eliminate immediate left recursion among A_i-productions
```
*Edge case*: The grammar must have no cycles ($A \Rightarrow^+ A$) and no $\varepsilon$-productions (or eliminate $\varepsilon$-productions first) for this standard algorithm to be sound.

#### C. Left Factoring
If $A \to \alpha\beta_1 \mid \alpha\beta_2 \mid \gamma$ (where $\alpha \ne \varepsilon$ is the longest common prefix), defer the decision until after $\alpha$ is seen:
$$A \to \alpha A' \mid \gamma$$
$$A' \to \beta_1 \mid \beta_2$$
*Note*: Left factoring does **not** make every ambiguous grammar unambiguous (e.g., dangling `else` stays ambiguous even after left factoring!).

---

### 3. `FIRST` and `FOLLOW` Sets

Let $G = (V, T, P, S)$ be a CFG.

#### `FIRST(X)`
$\text{FIRST}(\alpha)$ is the set of terminals that can begin strings derived from $\alpha$. If $\alpha \Rightarrow^* \varepsilon$, then $\varepsilon \in \text{FIRST}(\alpha)$.

**Algorithm to compute `FIRST(X)` for all symbols $X$**:
1. If $X$ is a terminal, $\text{FIRST}(X) = \{X\}$.
2. If $X \to \varepsilon$ is a production, add $\varepsilon$ to $\text{FIRST}(X)$.
3. If $X$ is a non-terminal and $X \to Y_1 Y_2 \dots Y_k$ is a production:
   - Add $\text{FIRST}(Y_1) \setminus \{\varepsilon\}$ to $\text{FIRST}(X)$.
   - For each $i = 2, \dots, k$: if $\varepsilon \in \text{FIRST}(Y_1) \cap \dots \cap \text{FIRST}(Y_{i-1})$, add $\text{FIRST}(Y_i) \setminus \{\varepsilon\}$ to $\text{FIRST}(X)$.
   - If $\varepsilon \in \text{FIRST}(Y_j)$ for **all** $j = 1, \dots, k$, add $\varepsilon$ to $\text{FIRST}(X)$.
4. Repeat step 3 until no more terminals or $\varepsilon$ can be added.

#### `FOLLOW(A)`
$\text{FOLLOW}(A)$ (defined **only** for non-terminals $A \in V$) is the set of terminals (including the end-marker `$`) that can appear immediately to the right of $A$ in some sentential form ($S \Rightarrow^* \dots A a \dots$). Note: **$\varepsilon$ is NEVER in `FOLLOW(A)`!**

**Algorithm to compute `FOLLOW(A)`**:
1. Place `$` in $\text{FOLLOW}(S)$ (where $S$ is the start symbol).
2. If there is a production $A \to \alpha B \beta$, add $\text{FIRST}(\beta) \setminus \{\varepsilon\}$ to $\text{FOLLOW}(B)$.
3. If there is a production $A \to \alpha B$, **or** $A \to \alpha B \beta$ where $\varepsilon \in \text{FIRST}(\beta)$, add all of $\text{FOLLOW}(A)$ to $\text{FOLLOW}(B)$.
4. Repeat steps 2–3 until nothing new can be added.

---

### 4. `LL(1)` Parsing (Top-Down Predictive Parsing)

The name **`LL(1)`** stands for: **L**eft-to-right scan of input, **L**eftmost derivation, **1** lookahead token.

#### `LL(1)` Parsing Table $M[A, a]$
For each production $A \to \alpha$ in $G$:
1. For each terminal $a \in \text{FIRST}(\alpha)$, add $A \to \alpha$ to $M[A, a]$.
2. If $\varepsilon \in \text{FIRST}(\alpha)$, then for each terminal $b \in \text{FOLLOW}(A)$ (including `$`), add $A \to \alpha$ to $M[A, b]$.

#### `LL(1)` Grammar Conditions
A grammar $G$ is **`LL(1)`** if and only if its parsing table $M$ has **at most one** production in every cell $M[A, a]$. Equivalently, for every pair of distinct productions $A \to \alpha \mid \beta$:
1. $\text{FIRST}(\alpha) \cap \text{FIRST}(\beta) = \emptyset$.
2. At most one of $\alpha, \beta$ can derive $\varepsilon$.
3. If $\beta \Rightarrow^* \varepsilon$, then $\text{FIRST}(\alpha) \cap \text{FOLLOW}(A) = \emptyset$ (and symmetrically if $\alpha \Rightarrow^* \varepsilon$).

**Important properties of `LL(1)` grammars**:
- Every `LL(1)` grammar is **unambiguous**.
- No `LL(1)` grammar can be **left-recursive**.
- No `LL(1)` grammar needs backtracking.

---

### 5. Bottom-Up Parsing & Handles

A **handle** of a right-sentential form $\gamma$ is a production $A \to \beta$ and a position in $\gamma$ where $\beta$ may be found and replaced by $A$ to produce the previous right-sentential form in a rightmost derivation of $\gamma$.
- **Viable Prefix**: Any prefix of a right-sentential form that does not extend past the right end of its handle. The set of all viable prefixes of a CFG is a **regular language**! That is why an `LR` parser can use a **DFA** over grammar symbols to track viable prefixes on its stack.

**Shift-Reduce Parser Actions**:
1. **Shift**: Push the next input token onto the stack and advance input.
2. **Reduce**: When a handle $\beta$ is on top of the stack, pop $|\beta|$ symbols and push $A$ (for $A \to \beta$).
3. **Accept**: Stack has `$ S` and input is `$`.
4. **Error**: No valid shift or reduce.

---

### 6. The `LR` Parsing Family: `LR(0)`, `SLR(1)`, `LALR(1)`, `CLR(1)`

All `LR` parsers (**L**eft-to-right scan, **R**ightmost derivation in reverse, $k$ lookahead tokens) share the **exact same driver algorithm**—only the **ACTION** and **GOTO** tables differ!

First, **augment** the grammar $G$ with a new start symbol $S'$ and production $S' \to S$ so the parser knows unambiguously when to accept.

#### A. `LR(0)` Parser
- An **`LR(0)` item** is a production with a dot `·` somewhere on the RHS: e.g., $A \to X \cdot Y Z$ (meaning we have seen $X$ and expect $Y Z$). For $A \to \varepsilon$, the only item is $A \to \cdot$.
- **`CLOSURE(I)`**: If $A \to \alpha \cdot B \beta \in I$, add $B \to \cdot \gamma$ for all productions of $B$, until fixed point.
- **`GOTO(I, X)`**: Move the dot past $X$ in all items $[A \to \alpha \cdot X \beta] \in I$, then take `CLOSURE`.
- **Canonical Collection $C$**: Start with $I_0 = \text{CLOSURE}(\{[S' \to \cdot S]\})$ and apply `GOTO` for all grammar symbols $X \in V \cup T$ until no new states are formed.
- **`LR(0)` Table Rules** for state $i$ (corresponding to item set $I_i$):
  1. If $[A \to \alpha \cdot a \beta] \in I_i$ and $\text{GOTO}(I_i, a) = I_j$ (for terminal $a$): set $\text{ACTION}[i, a] = \text{shift } j$.
  2. If $[A \to \alpha \cdot] \in I_i$ ($A \ne S'$): set $\text{ACTION}[i, x] = \text{reduce } A \to \alpha$ for **ALL** terminals $x \in T \cup \{\$\}$.
  3. If $[S' \to S \cdot] \in I_i$: set $\text{ACTION}[i, \$] = \text{accept}$.
  4. For non-terminal $B$: if $\text{GOTO}(I_i, B) = I_j$, set $\text{GOTO}[i, B] = j$.

*Why `LR(0)` is weak*: It reduces on **every** terminal, even when the next input token cannot legally follow $A$! Thus, any state with both a complete item $[A \to \alpha \cdot]$ and a shift item $[B \to \beta \cdot a \gamma]$ has a **Shift-Reduce (SR) conflict**; any state with two complete items has a **Reduce-Reduce (RR) conflict**.

#### B. `SLR(1)` (Simple LR)
Uses the **exact same states** as `LR(0)`, but refines Rule 2:
- If $[A \to \alpha \cdot] \in I_i$ ($A \ne S'$), set $\text{ACTION}[i, x] = \text{reduce } A \to \alpha$ **only for** $x \in \text{FOLLOW}(A)$.

*Limitation of `SLR(1)`*: $\text{FOLLOW}(A)$ is a *global* over-approximation of what can follow $A$ anywhere in the grammar, not in *this specific state/context*.

#### C. `CLR(1)` / Canonical `LR(1)`
Fixes `SLR(1)`'s weakness by storing the exact **1-token lookahead** inside every item!
- An **`LR(1)` item** has the form $[A \to \alpha \cdot \beta, \; a]$, where $a \in T \cup \{\$\}$.
- **`CLOSURE(I)`** for `LR(1)`: If $[A \to \alpha \cdot B \beta, \; a] \in I$, then for every production $B \to \gamma$ and every terminal $b \in \text{FIRST}(\beta a)$, add $[B \to \cdot \gamma, \; b]$ to $I$.
- **Initial state**: $I_0 = \text{CLOSURE}(\{[S' \to \cdot S, \; \$]\})$.
- **Reduction Rule**: If $[A \to \alpha \cdot, \; a] \in I_i$ ($A \ne S'$), set $\text{ACTION}[i, a] = \text{reduce } A \to \alpha$ **only on lookahead $a$**.
- *Tradeoff*: `CLR(1)` is the most powerful 1-lookahead bottom-up parser, but it can have **hundreds or thousands** of states for real languages (e.g., C/Pascal).

#### D. `LALR(1)` (Lookahead LR)
Observes that many `CLR(1)` states have the **exact same core** (the set of `LR(0)` items obtained by stripping lookaheads) and differ only in their lookaheads.
- **Construction**: Merge all `CLR(1)` states that have the same core by taking the **union** of their lookahead sets for each item.
- **State count**: $\text{States}(\text{LALR}(1)) = \text{States}(\text{SLR}(1)) = \text{States}(\text{LR}(0)) \le \text{States}(\text{CLR}(1))$.
- **Crucial Theorem**: Merging `CLR(1)` states with the same core **NEVER** introduces a new **Shift-Reduce** conflict! Why? Because shifts depend *only* on the core (the symbol after the dot), not on lookaheads. If a merged state has a shift on $a$ and a reduce on $a$, then the shift on $a$ was in the core of *every* pre-merge state, and the lookahead $a$ must have come from *some* pre-merge state—so that pre-merge state *already* had the exact same SR conflict!
- **However**, merging `CLR(1)` states **CAN** introduce a **Reduce-Reduce** conflict if two different reductions had disjoint lookaheads in separate states that overlap after merging!

### 7. Grammar Hierarchy
For unambiguous grammars (with no $\varepsilon$-conflicts):
$$\text{LR}(0) \subsetneq \text{SLR}(1) \subsetneq \text{LALR}(1) \subsetneq \text{CLR}(1)$$
$$\text{LL}(1) \subsetneq \text{CLR}(1)$$
- **Incomparability**: $\text{LL}(1)$ and $\text{SLR}(1)$ (as well as $\text{LL}(1)$ and $\text{LALR}(1)$) are **incomparable**:
  - Left-recursive grammars ($A \to Aa \mid b$) are `LR(0)` / `SLR(1)` / `LALR(1)` but **not** `LL(1)`.
  - Certain non-left-recursive grammars (e.g., $S \to A a A b \mid B b B a$, $A \to \varepsilon$, $B \to \varepsilon$) are `LL(1)`? Wait: in fact, $S \to a A a \mid b A b \mid a B b \mid b B a$, $A \to c$, $B \to c$ is `LL(1)`? No, `LL(1)` requires `FIRST` disjointness, so $a A a$ and $a B b$ share `a`—not `LL(1)`! A true example of `LL(1)` but **not** `LALR(1)` (and not `SLR(1)`) is: $S \to ( X ) \mid [ Y ]$, $X \to a \mid b$, $Y \to a$? No, that's `LR(0)`. A classic `LL(1)`-not-`LALR(1)` grammar is:
    $S \to a A d \mid b B d \mid a B e \mid b A e$? No, that's not `LL(1)` because `a` starts two productions.
    True `LL(1)`-not-`SLR(1)` example: $S \to A a \mid b A c \mid B c \mid b B a$, $A \to d$, $B \to d$? Still shares `b`.
    Actually, every `LL(1)` grammar **is** `CLR(1)`, and there exist `LL(1)` grammars that are **not** `SLR(1)` (e.g., $S \to A a A b \mid B b B a$, $A \to \varepsilon$, $B \to \varepsilon$: `FIRST(AaAb) = {a}`, `FIRST(BbBa) = {b}`—disjoint! So it is `LL(1)`! Yet in state $I_0$, both $A \to \cdot$ and $B \to \cdot$ are complete items, and $\text{FOLLOW}(A) = \{a, b\}$, $\text{FOLLOW}(B) = \{a, b\}$, so `SLR(1)` has an RR conflict!).
- Every grammar in $\text{LR}(0), \text{SLR}(1), \text{LALR}(1), \text{CLR}(1), \text{LL}(1)$ is **unambiguous** (if the parsing table has no conflicts).

---

## D. Mathematical Treatment

### 1. Formal `FIRST` and `FOLLOW` Fixed-Point Equations
For any string $\alpha = X_1 X_2 \dots X_n$:
$$\text{FIRST}(X_1 X_2 \dots X_n) = \left(\bigcup_{i=1}^{k} (\text{FIRST}(X_i) \setminus \{\varepsilon\})\right) \cup \begin{cases} \{\varepsilon\} & \text{if } \forall j \in \{1,\dots,n\}, \; \varepsilon \in \text{FIRST}(X_j) \\ \emptyset & \text{otherwise} \end{cases}$$
where $k \le n$ is the smallest index such that $\varepsilon \notin \text{FIRST}(X_k)$ (or $k=n$ if all are nullable).

**Common Mistake**: Putting $\varepsilon$ into `FOLLOW(A)` when $A \to \varepsilon$. $\varepsilon$ is the empty string, **not** a terminal symbol, so $\varepsilon$ can **never** appear in `FOLLOW(A)`.

### 2. Token Count & DFA State Complexity
- In `CLR(1)`, if a grammar has $m$ `LR(0)` items and $|T|$ terminals, the theoretical upper bound on `CLR(1)` states is $O(2^{m \cdot |T|})$, though in practice it is much smaller; `LALR(1)` has the exact same number of states as `LR(0)` ($O(2^m)$ worst case).
- Both `LL(1)` and `LR(1)` parsers run in **$O(n)$ time** for an input of length $n$ (each shift consumes 1 token, and each reduce pops $\ge 1$ symbol or at most a bounded chain of $\varepsilon$/unit reductions per token).

### 3. Why `LALR(1)` Never Creates Shift-Reduce Conflicts
Let $I = I_1 \cup I_2$ be a merged `LALR(1)` state formed from `CLR(1)` states $I_1$ and $I_2$ having the same core.
Suppose $I$ has a Shift-Reduce conflict on terminal $a$:
1. There is a shift item $[B \to \beta \cdot a \gamma, b] \in I$, so $B \to \beta \cdot a \gamma$ is in the **core** of both $I_1$ and $I_2$.
2. There is a reduce item $[A \to \alpha \cdot, a] \in I$. By definition of merging (union of lookaheads), $[A \to \alpha \cdot, a]$ must have belonged to either $I_1$ or $I_2$ (say $I_1$).
3. Therefore, $I_1$ contained **both** $[B \to \beta \cdot a \gamma, b']$ and $[A \to \alpha \cdot, a]$, meaning $I_1$ **already** had a Shift-Reduce conflict on $a$! Contradiction (if `CLR(1)` was conflict-free). $\blacksquare$

---

## E. Worked Examples

### Example 1 (Beginner): Eliminating Left Recursion & Left Factoring
**Problem**: Eliminate left recursion and left factor:
$$E \to E + T \mid E - T \mid T$$
$$S \to \text{if } E \text{ then } S \mid \text{if } E \text{ then } S \text{ else } S \mid a$$

**Solution**:
1. For $E$: $\alpha_1 = +T$, $\alpha_2 = -T$, $\beta_1 = T$:
   $$E \to T E'$$
   $$E' \to + T E' \mid - T E' \mid \varepsilon$$
2. For $S$: common prefix $\alpha = \text{if } E \text{ then } S$:
   $$S \to \text{if } E \text{ then } S \; S' \mid a$$
   $$S' \to \text{else } S \mid \varepsilon$$
   *(Note: $S$ is still ambiguous, so in `LL(1)` $M[S', \text{else}]$ has both $S' \to \text{else } S$ and $S' \to \varepsilon$ because $\text{else} \in \text{FOLLOW}(S')$!)*

### Example 2 (Intermediate): `FIRST`, `FOLLOW`, and `LL(1)` Table
**Problem**: Construct `FIRST`, `FOLLOW`, and the `LL(1)` parsing table for the standard expression grammar:
$$E \to T E', \quad E' \to + T E' \mid \varepsilon, \quad T \to F T', \quad T' \to * F T' \mid \varepsilon, \quad F \to ( E ) \mid \text{id}$$

**Solution** (verified with Python):
- **`FIRST` sets**:
  - $\text{FIRST}(F) = \{ (, \text{id} \}$
  - $\text{FIRST}(T') = \{ *, \varepsilon \}$
  - $\text{FIRST}(T) = \text{FIRST}(F) = \{ (, \text{id} \}$
  - $\text{FIRST}(E') = \{ +, \varepsilon \}$
  - $\text{FIRST}(E) = \text{FIRST}(T) = \{ (, \text{id} \}$
- **`FOLLOW` sets**:
  - $\text{FOLLOW}(E) = \{ \$, ) \}$ (from start symbol & $F \to (E)$)
  - $\text{FOLLOW}(E') = \text{FOLLOW}(E) = \{ \$, ) \}$
  - $\text{FOLLOW}(T) = (\text{FIRST}(E') \setminus \{\varepsilon\}) \cup \text{FOLLOW}(E) \cup \text{FOLLOW}(E') = \{ +, \$, ) \}$
  - $\text{FOLLOW}(T') = \text{FOLLOW}(T) = \{ +, \$, ) \}$
  - $\text{FOLLOW}(F) = (\text{FIRST}(T') \setminus \{\varepsilon\}) \cup \text{FOLLOW}(T) \cup \text{FOLLOW}(T') = \{ *, +, \$, ) \}$

- **`LL(1)` Parsing Table $M$**:

| Non-Terminal | `id` | `+` | `*` | `(` | `)` | `$` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| $E$ | $E \to T E'$ | | | $E \to T E'$ | | |
| $E'$ | | $E' \to + T E'$ | | | $E' \to \varepsilon$ | $E' \to \varepsilon$ |
| $T$ | $T \to F T'$ | | | $T \to F T'$ | | |
| $T'$ | | $T' \to \varepsilon$ | $T' \to * F T'$ | | $T' \to \varepsilon$ | $T' \to \varepsilon$ |
| $F$ | $F \to \text{id}$ | | | $F \to (E)$ | | |

Every cell has at most one entry $\implies$ the grammar is **`LL(1)`**.

### Example 3 (GATE-Level): `LR(0)` vs `SLR(1)` vs `LALR(1)`/`CLR(1)`
**Problem**: Consider the classic pointer-assignment grammar (Dragon Book):
$$S' \to S, \quad S \to L = R \mid R, \quad L \to * R \mid \text{id}, \quad R \to L$$
Classify this grammar into `LR(0)`, `SLR(1)`, `LALR(1)`, and `CLR(1)`.

**Solution** (verified with Python):
1. Compute `FOLLOW` sets:
   - $\text{FOLLOW}(S) = \{\$\}$
   - $\text{FOLLOW}(R) = \{\$\} \cup \text{FOLLOW}(S) \cup \text{FOLLOW}(L) = \{\$, =\}$ (since $L \to *R$ puts $\text{FOLLOW}(L)$ into $\text{FOLLOW}(R)$, and $S \to L = R$ puts `=` into $\text{FOLLOW}(L)$!)
   - $\text{FOLLOW}(L) = \{=, \$\}$ (from $S \to L = R$ and $R \to L$).
2. Construct `LR(0)` states (10 states total):
   - $I_0$: $\{S' \to \cdot S, \; S \to \cdot L = R, \; S \to \cdot R, \; L \to \cdot * R, \; L \to \cdot \text{id}, \; R \to \cdot L\}$
   - $I_2 = \text{GOTO}(I_0, L) = \{S \to L \cdot = R, \; R \to L \cdot\}$
3. Check $I_2$:
   - **`LR(0)`**: Has shift on `=` and reduce $R \to L$ on all terminals $\implies$ **Shift-Reduce conflict** $\implies$ Not `LR(0)`.
   - **`SLR(1)`**: Reduce $R \to L$ is placed on $\text{FOLLOW}(R) = \{\$, =\}$. Since `=` $\in \text{FOLLOW}(R)$, `SLR(1)` **still has a Shift-Reduce conflict** on `=` in state $I_2$! $\implies$ Not `SLR(1)`.
   - **`CLR(1)` & `LALR(1)`**: In `LR(1)` closure of $I_0$, $R \to \cdot L$ is generated from $S \to \cdot R$ with lookahead `$` (so $[R \to \cdot L, \; \$]$). Thus in $I_2$, the reduce item is $[R \to L \cdot, \; \$]$, which **only** reduces on `$`, while $[S \to L \cdot = R, \; \$]$ shifts on `=`. No conflict!
   - **Conclusion**: Grammar is **`LALR(1)`** and **`CLR(1)`**, but **neither `LR(0)` nor `SLR(1)`**.

### Example 4 (Tricky): `CLR(1)` but NOT `LALR(1)`
**Problem**: Show that the following grammar is `CLR(1)` but not `LALR(1)`:
$$S' \to S, \quad S \to a A d \mid b B d \mid a B e \mid b A e, \quad A \to c, \quad B \to c$$
**Trace**:
- After seeing `a c` (via `GOTO(GOTO(I_0, a), c)`), the `CLR(1)` state is:
  $$I_a = \{ [A \to c \cdot, \; d], \quad [B \to c \cdot, \; e] \}$$
  (Conflict-free: reduce $A \to c$ on `d`, reduce $B \to c$ on `e`.)
- After seeing `b c` (via `GOTO(GOTO(I_0, b), c)`), the `CLR(1)` state is:
  $$I_b = \{ [B \to c \cdot, \; d], \quad [A \to c \cdot, \; e] \}$$
  (Also conflict-free!)
- When `LALR(1)` merges $I_a$ and $I_b$ (they share the core $\{A \to c \cdot, \; B \to c \cdot\}$), the merged state becomes:
  $$I_{ab} = \{ [A \to c \cdot, \; d/e], \quad [B \to c \cdot, \; d/e] \}$$
  Now both `d` and `e` trigger **Reduce-Reduce conflicts** between $A \to c$ and $B \to c$! Thus the grammar is **`CLR(1)`** but **not `LALR(1)`**.

---

## F. GATE Problem-Solving

1. **Recognizing Question Types**:
   - *"Which of the following tokens are produced?"* $\implies$ Apply **Maximal Munch** first, then **Rule Priority**.
   - *"Find FIRST/FOLLOW of X"* $\implies$ Watch out for **nullable chains** ($A \to B C D$ where $B, C \Rightarrow^* \varepsilon$ means $\text{FIRST}(D)$ enters $\text{FIRST}(A)$!).
   - *"Is this grammar LL(1) / LR(0) / SLR(1) / LALR(1) / CLR(1)?"* $\implies$ Test top-down (`LL(1)`) via `FIRST`/`FOLLOW` overlap; test bottom-up by building only the **relevant states** (you rarely need the full DFA—just check states with `·` at the end of a rule!).
2. **Shortcuts & Elimination**:
   - **Ambiguous grammar?** $\implies$ Immediately **NOT** in any of `LL(1)`, `LR(0)`, `SLR(1)`, `LALR(1)`, `CLR(1)`.
   - **Left-recursive grammar?** $\implies$ Immediately **NOT** `LL(1)`.
   - **Has $A \to \varepsilon$ and $A$ is reachable?** $\implies$ In `LR(0)`, $\text{CLOSURE}$ creates $[A \to \cdot]$, which immediately conflicts with any shift item in that state $\implies$ almost never `LR(0)`!
   - **State count question**: Number of states in `LR(0)` = `SLR(1)` = `LALR(1)` $\le$ `CLR(1)`.
3. **Common Traps**:
   - Forgetting `$` in $\text{FOLLOW}(S)$!
   - Assuming `SLR(1)` is always conflict-free if `FOLLOW` sets of two LHS non-terminals are disjoint (what if there's a shift terminal in `FOLLOW(A)`?).

---

## G. Practice (ORIGINAL PRACTICE)

### Q1 (ORIGINAL PRACTICE — MCQ, 1 Mark)
A lexical analyzer uses the following regular definitions in order of priority (highest first):
1. `if` $\to$ `KW_IF`
2. `[a-z][a-z0-9]*` $\to$ `ID`
3. `<=` $\to$ `LE`
4. `<` $\to$ `LT`

What sequence of tokens is produced for the input `if1<=if`?
- (A) `KW_IF`, `ID`, `LE`, `KW_IF`
- (B) `ID`, `LT`, `ID`
- (C) `ID`, `LE`, `KW_IF`
- (D) `KW_IF`, `ID`, `LT`, `KW_IF`

<details>
<summary><b>Solution</b></summary>

**Answer: (C)**
- Starting at `if1<=if`: `KW_IF` matches `if` (length 2), while `ID` matches `if1` (length 3). By **Maximal Munch**, `if1` wins $\to$ `ID`.
- Remaining `<=if`: `LE` matches `<=` (length 2), `LT` matches `<` (length 1). Maximal Munch chooses `<=` $\to$ `LE`.
- Remaining `if`: Both `KW_IF` and `ID` match `if` (length 2). By **Rule Priority**, `KW_IF` (rule 1) beats `ID` (rule 2) $\to$ `KW_IF`.
- *Why distractors fail*: (A) and (D) violate Maximal Munch on `if1`; (B) violates Maximal Munch on `<=` (and `=` isn't even an `ID`).

</details>

### Q2 (ORIGINAL PRACTICE — NAT, 2 Marks)
Consider the grammar:
$$S \to A B C \mid D, \quad A \to a \mid \varepsilon, \quad B \to b \mid \varepsilon, \quad C \to c \mid \varepsilon, \quad D \to d$$
How many terminals (excluding $\varepsilon$) are in $\text{FIRST}(S)$?

<details>
<summary><b>Solution</b></summary>

**Answer: `4`**
- Since $A \Rightarrow^* \varepsilon$, $\text{FIRST}(S)$ gets $a$ and continues to $B$.
- Since $B \Rightarrow^* \varepsilon$, $\text{FIRST}(S)$ gets $b$ and continues to $C$.
- Since $C \Rightarrow^* \varepsilon$, $\text{FIRST}(S)$ gets $c$.
- Also $S \to D \to d$ contributes $d$.
- Total $\text{FIRST}(S) = \{a, b, c, d, \varepsilon\}$, which has **4** terminals excluding $\varepsilon$.

</details>

### Q3 (ORIGINAL PRACTICE — MSQ, 2 Marks)
Which of the following statements about `LR` parsers are **TRUE**?
- (A) Every `SLR(1)` grammar is also `LALR(1)`.
- (B) Merging two `CLR(1)` states with the same core can introduce a Shift-Reduce conflict.
- (C) For any CFG, the number of states in the `SLR(1)` parsing table equals the number of states in the `LALR(1)` parsing table.
- (D) Every `LL(1)` grammar is `SLR(1)`.

<details>
<summary><b>Solution</b></summary>

**Answer: (A), (C)**
- **(A) True**: $\text{SLR}(1) \subset \text{LALR}(1)$ because `LALR(1)` lookaheads are subsets of `FOLLOW` sets.
- **(B) False**: Merging `CLR(1)` states with identical cores can *only* introduce Reduce-Reduce conflicts, never Shift-Reduce conflicts.
- **(C) True**: Both `SLR(1)` and `LALR(1)` have the exact same states as the canonical `LR(0)` collection.
- **(D) False**: `LL(1)` and `SLR(1)` are incomparable (e.g., $S \to A a A b \mid B b B a, A \to \varepsilon, B \to \varepsilon$ is `LL(1)` but not `SLR(1)`).

</details>

### Q4 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider the augmented grammar:
$$S' \to S, \quad S \to a A, \quad A \to b A \mid c$$
How many states are in the canonical collection of `LR(0)` items for this grammar?
- (A) 5
- (B) 6
- (C) 7
- (D) 8

<details>
<summary><b>Solution</b></summary>

**Answer: (C) 7**
Let's trace all states (verified with Python):
- $I_0$: $\{S' \to \cdot S, \; S \to \cdot aA\}$
- $I_1 = \text{GOTO}(I_0, S)$: $\{S' \to S \cdot\}$
- $I_2 = \text{GOTO}(I_0, a)$: $\{S \to a \cdot A, \; A \to \cdot bA, \; A \to \cdot c\}$
- $I_3 = \text{GOTO}(I_2, A)$: $\{S \to aA \cdot\}$
- $I_4 = \text{GOTO}(I_2, b)$: $\{A \to b \cdot A, \; A \to \cdot bA, \; A \to \cdot c\}$
- $I_5 = \text{GOTO}(I_2, c)$: $\{A \to c \cdot\}$ (also $\text{GOTO}(I_4, c) = I_5$)
- $I_6 = \text{GOTO}(I_4, A)$: $\{A \to bA \cdot\}$
(Note: $\text{GOTO}(I_4, b) = I_4$.) Total = **7** states.
- *Why distractors fail*: Forgetting $I_1$ ($S' \to S \cdot$) gives 6; duplicating $I_5$ for $I_4 \xrightarrow{c}$ gives 8.

</details>

### Q5 (ORIGINAL PRACTICE — MCQ, 2 Marks)
Consider the grammar $G$:
$$S \to A a \mid b A c \mid B c \mid b B a, \qquad A \to d, \qquad B \to d$$
Which parser(s) can parse $G$ without conflicts?
- (A) `SLR(1)` only
- (B) `LALR(1)` and `CLR(1)`
- (C) `CLR(1)` only (among `SLR(1)`, `LALR(1)`, `CLR(1)`)
- (D) None of them (the grammar is ambiguous)

<details>
<summary><b>Solution</b></summary>

**Answer: (C)**
- Note: $L(G) = \{da, bdc, dc, bda\}$, which is finite and unambiguous (every string has a unique parse tree).
- In `CLR(1)`:
  - After `d` at start: $[A \to d \cdot, a]$ and $[B \to d \cdot, c]$ $\implies$ disjoint lookaheads ($a$ vs $c$).
  - After `b d`: $[A \to d \cdot, c]$ and $[B \to d \cdot, a]$ $\implies$ disjoint lookaheads ($c$ vs $a$).
  - So `CLR(1)` is conflict-free!
- In `LALR(1)`: Both states have core $\{A \to d \cdot, B \to d \cdot\}$. Merging gives lookaheads $\{a, c\}$ on both $A \to d$ and $B \to d$ $\implies$ **Reduce-Reduce conflict** on $a$ and $c$! Thus not `LALR(1)` (and not `SLR(1)`).

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q26` | CS 2024 | MSQ (1M) | Bottom-Up vs Top-Down Parsers | `A;D` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q33` | CS 2024 | NAT (1M) | Operator Precedence & Associativity | `6 to 6` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q38` | CS 2024 | MCQ (2M) | FIRST and FOLLOW Sets in CFG | `A` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q12` | CS 2025 | MCQ (1M) | Symbol Table Role & Lifecycle | `C` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2025-Q46` | CS 2025 | MSQ (2M) | FIRST and FOLLOW Set Computation Rules | `A;D` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q27` | CS 2026 | MSQ (1M) | Lexical vs Syntactic vs Semantic Errors in C | `C` | `PYQ_DATABASE/CS/CS_2026.md` |
| `CS-2026-Q28` | CS 2026 | MSQ (1M) | Properties of LL(1) Parsers | `C` | `PYQ_DATABASE/CS/CS_2026.md` |

## I. Final Revision

### One-Page Summary & Formula Sheet
1. **Lexical Analysis**: Token = $\langle \text{name}, \text{attr} \rangle$; Pattern = regex; Lexeme = matched substring. Ties broken by **Maximal Munch** (longest match) then **Rule Priority** (first listed).
2. **Left Recursion**: $A \to A\alpha \mid \beta \implies A \to \beta A', \; A' \to \alpha A' \mid \varepsilon$.
3. **`FIRST` & `FOLLOW`**:
   - $\varepsilon \in \text{FIRST}(A)$ iff $A \Rightarrow^* \varepsilon$.
   - $\varepsilon$ is **never** in $\text{FOLLOW}(A)$; `$` $\in \text{FOLLOW}(S)$.
4. **`LL(1)`**: $\text{FIRST}(\alpha) \cap \text{FIRST}(\beta) = \emptyset$; if $\beta \Rightarrow^* \varepsilon$, $\text{FIRST}(\alpha) \cap \text{FOLLOW}(A) = \emptyset$.
5. **`LR` Table Differences**:
   - `LR(0)`: Reduce on **all** terminals.
   - `SLR(1)`: Reduce $A \to \alpha$ on $\text{FOLLOW}(A)$.
   - `CLR(1)`: Reduce $[A \to \alpha \cdot, a]$ on $a$ only; closure adds $[B \to \cdot \gamma, b]$ for $b \in \text{FIRST}(\beta a)$.
   - `LALR(1)`: Merge `CLR(1)` states with same core; same state count as `LR(0)`; **never** adds SR conflicts, **can** add RR conflicts.
6. **Hierarchy**: $\text{LR}(0) \subset \text{SLR}(1) \subset \text{LALR}(1) \subset \text{CLR}(1)$; $\text{LL}(1) \subset \text{CLR}(1)$; $\text{LL}(1)$ and $\text{SLR}(1)$ are incomparable.

### Quick Recall Questions
1. *Can an ambiguous grammar be `CLR(1)`?* — **No.** Every `CLR(1)` grammar is unambiguous.
2. *If a grammar is `LR(0)`, can it have $\varepsilon$-productions?* — Only if the state containing $[A \to \cdot]$ has no other shift or reduce items (very rare, e.g., $S \to A, A \to \varepsilon$ alone).
3. *Why does `LALR(1)` never introduce Shift-Reduce conflicts?* — Shifts depend only on the core, not lookaheads; any conflicting lookahead in the merged state already existed in one of the pre-merge `CLR(1)` states.

---

## J. Mastery Test (15 Minutes, 10 Marks)

*Marking: Q1–Q2 (1 mark each, $-1/3$ for wrong MCQ); Q3–Q6 (2 marks each, $-2/3$ for wrong MCQ; 0 negative for NAT/MSQ). Target: $\ge 8/10$ without notes.*

1. **(1 Mark, MCQ)** Which of the following is NOT a function of a lexical analyzer?
   - (A) Stripping comments and whitespace
   - (B) Correlating error messages with source line numbers
   - (C) Checking whether parentheses in an expression are balanced
   - (D) Recognizing keywords and identifiers

2. **(1 Mark, NAT)** In the grammar $S \to a S b \mid \varepsilon$, how many terminals (including `$`) are in $\text{FOLLOW}(S)$?

3. **(2 Marks, MCQ)** For the grammar $S \to A A$, $A \to a A \mid b$, which of the following is true?
   - (A) It is `LL(1)` and `LR(0)`
   - (B) It is `LL(1)` and `SLR(1)` but not `LR(0)`
   - (C) It is `SLR(1)` but not `LL(1)`
   - (D) It is `CLR(1)` but not `SLR(1)`

4. **(2 Marks, MSQ)** Which of the following statements are TRUE?
   - (A) Left factoring can always convert an ambiguous grammar into an unambiguous `LL(1)` grammar.
   - (B) Removing left recursion from an `LR(0)` grammar is unnecessary for an `LR` parser.
   - (C) In `SLR(1)`, a reduce item $[A \to \alpha \cdot]$ is placed in $\text{ACTION}[i, a]$ for all $a \in \text{FOLLOW}(A)$.
   - (D) The set of viable prefixes of a CFG is always a regular language.

5. **(2 Marks, NAT)** How many `LR(0)` states are generated for the augmented grammar $S' \to S$, $S \to ( S ) \mid a$?

6. **(2 Marks, MCQ)** Suppose a `CLR(1)` parser for a grammar $G$ has 24 states and no conflicts. When we merge states with identical cores to form an `LALR(1)` parser, we get 14 states. Which of the following MUST be true?
   - (A) The `LALR(1)` parser is guaranteed to be conflict-free.
   - (B) The `LALR(1)` parser cannot have any Shift-Reduce conflicts, though it may have Reduce-Reduce conflicts.
   - (C) The `LALR(1)` parser cannot have any Reduce-Reduce conflicts, though it may have Shift-Reduce conflicts.
   - (D) $G$ is `SLR(1)`.

<details>
<summary><b>Mastery Test Answer Key & Step-by-Step Solutions</b></summary>

1. **(C)** Balancing arbitrarily nested parentheses $\{ (^n )^n \}$ is non-regular and requires a parser (stack), not a lexical analyzer (DFA).
2. **`2`** ($\text{FOLLOW}(S) = \{b, \$\}$).
3. **(A)** $S \to AA$, $A \to aA \mid b$: $\text{FIRST}(aA)=\{a\}$, $\text{FIRST}(b)=\{b\}$ (disjoint, no $\varepsilon$) $\implies$ `LL(1)`. In `LR(0)` states, $[A \to b \cdot]$ and $[S \to AA \cdot]$ and $[A \to aA \cdot]$ are all in states with no shift items $\implies$ `LR(0)`!
4. **(B), (C), (D)** — (A) is false because left factoring cannot fix ambiguity.
5. **`6`** — $I_0$: $\{S' \to \cdot S, S \to \cdot(S), S \to \cdot a\}$; $I_1$: $\{S' \to S\cdot\}$; $I_2$: $\{S \to (\cdot S), S \to \cdot(S), S \to \cdot a\}$; $I_3$: $\{S \to a\cdot\}$; $I_4$: $\{S \to (S\cdot)\}$; $I_5$: $\{S \to (S)\cdot\}$. Total = 6 states.
6. **(B)** Merging `CLR(1)` states with identical cores never introduces SR conflicts, but may introduce RR conflicts.

</details>

# Turing Machines, Computability, and Undecidability

- **Syllabus IDs**: `CS-TOC-006`
- **Paper(s)**: CS
- **Sources**: `SRC-001` (GATE 2027 CS Official Syllabus), `SRC-010` (Sipser — *Introduction to the Theory of Computation*), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (`SRC-001`)
> **Section 6: Theory of Computation**
> - Turing machines and undecidability.

### Syllabus IDs Covered
| Syllabus ID | Sub-topic | Scope in This Module |
|---|---|---|
| `CS-TOC-006` | Turing Machines, Recursively Enumerable Languages, Decidability & Rice's Theorem | 7-tuple TM, variants & equivalence (multi-tape, NTM, 2-stack PDA, LBA), Chomsky hierarchy, Recursive vs. RE vs. co-RE, countability & diagonalization, $A_{\text{TM}}$ & Halting Problem, mapping reductions, Rice's theorem, master decidability table |

### Prerequisites
- **[Finite Automata and Regular Languages](./01_Finite_Automata_and_Regular_Languages.md)** (`CS-TOC-001`–`CS-TOC-003`)
- **[CFG, PDA, and CFL](./02_CFG_PDA_and_CFL.md)** (`CS-TOC-004`–`CS-TOC-005`)
- **Countability & Diagonalization** (Discrete Math): Bijections, countable vs. uncountable sets, Cantor's theorem.

### Related CS/DA Topics
- **Algorithms — Complexity Classes (P, NP, NP-Complete)** (`CS-AL-009`): Reductions ($\le_m$ vs. $\le_p$) and nondeterminism (NTM) form the bridge between Computability Theory (what *can* be solved) and Complexity Theory (what can be solved *efficiently*).
- **Note on GATE DA**: Theory of Computation is **CS-only** and does not appear in the GATE DA syllabus.

---

## B. Fundamentals

### 1. Why Pushdown Automata Are Not Enough
A PDA can recognize $\{a^n b^n\}$ because it has one LIFO stack, but it **cannot** recognize $\{a^n b^n c^n\}$ or $\{ww \mid w \in \{a, b\}^*\}$ because a stack only exposes its *top* element and destroys elements as it pops them.

In 1936, Alan Turing proposed the **Turing Machine (TM)**—the simplest mathematical model of a general-purpose computer. It replaces the read-only input tape and LIFO stack with a **single infinite read/write tape** whose head can move **both left and right**.

```mermaid
flowchart LR
    TAPE["Infinite Read/Write Tape: ... | a | b | c | B | B | ..."] <-->|"Read / Write & Move L/R"| CTRL["Finite Control (States Q, q_accept, q_reject)"]
```

### 2. Three Possible Outcomes on an Input $w$
Unlike a DFA or PDA (which always halts after reading $|w|$ or finitely many $\varepsilon$-moves), a Turing Machine $M$ on input $w$ has **three** possible outcomes:
1. **Accept**: $M$ enters $q_{\text{accept}}$ and halts.
2. **Reject**: $M$ enters $q_{\text{reject}}$ and halts.
3. **Loop forever**: $M$ never enters $q_{\text{accept}}$ or $q_{\text{reject}}$ (runs indefinitely!).

This third outcome—**non-termination (infinite looping)**—is the root cause of **undecidability**!

### 3. The Language Hierarchy (Big Picture)
```mermaid
flowchart TB
    ALL["All Languages (Uncountable: 2^ℵ₀)"] --> NONRE["Non-RE Languages (e.g., ¬A_TM, ¬H_TM)"]
    ALL --> RE["Recursively Enumerable / RE (TM-Recognizable)"]
    RE --> R["Recursive / Decidable (Total TM-Decidable)"]
    R --> CSL["Context-Sensitive / CSL (LBA)"]
    CSL --> CFL["Context-Free / CFL (NPDA)"]
    CFL --> DCFL["Deterministic CFL (DPDA)"]
    DCFL --> REG["Regular Languages (DFA/NFA/RE)"]
```

---

## C. Complete Conceptual Coverage

### 1. Formal Definition of a Turing Machine
A deterministic Turing Machine is a 7-tuple $M = (Q, \Sigma, \Gamma, \delta, q_0, q_{\text{accept}}, q_{\text{reject}})$ where:
1. $Q$: finite set of states.
2. $\Sigma$: finite input alphabet, **not** containing the blank symbol $\sqcup$ ($\sqcup \notin \Sigma$).
3. $\Gamma$: finite tape alphabet, where $\sqcup \in \Gamma$ and $\Sigma \subsetneq \Gamma$.
4. $\delta: (Q \setminus \{q_{\text{accept}}, q_{\text{reject}}\}) \times \Gamma \to Q \times \Gamma \times \{L, R\}$ is the transition function (can also allow $S$ for Stay, which doesn't add power).
5. $q_0 \in Q$: start state.
6. $q_{\text{accept}} \in Q$: accept state.
7. $q_{\text{reject}} \in Q$: reject state ($q_{\text{accept}} \neq q_{\text{reject}}$).

**Configuration (Instantaneous Description)**: Written $uqv$ where $q \in Q$, $u, v \in \Gamma^*$, meaning the tape holds $uv$, the machine is in state $q$, and the head is scanning the **first symbol of $v$**.
- Start configuration on input $w$: $q_0 w$.
- **Language recognized by $M$**: $L(M) = \{w \in \Sigma^* \mid M \text{ enters } q_{\text{accept}} \text{ on } w\}$.

---

### 2. Church–Turing Thesis & TM Variants
**Church–Turing Thesis**: Any function that is intuitively "algorithmically computable" can be computed by a Turing Machine. (This is a *thesis*, not a mathematical theorem, because "intuitive algorithm" is informal; however, every computational model ever invented—$\lambda$-calculus, RAM machines, Python, C—has been proven equivalent to TMs.)

**Equivalence of TM Variants** (all recognize the **exact same** class of RE languages and decide the **exact same** class of Recursive languages):
1. **Multi-tape TM** ($k$ tapes, $k$ independent heads) $\equiv$ Single-tape TM (simulated with $O(T^2)$ time overhead).
2. **Nondeterministic TM (NTM)** ($\delta: Q \times \Gamma \to \mathcal{P}(Q \times \Gamma \times \{L, R\})$) $\equiv$ Deterministic TM (simulated via BFS over the computation tree—**never DFS**, because an infinite non-accepting branch would trap DFS forever!).
   - *Important*: NTM does **NOT** give extra computability power (unlike NPDA $>$ DPDA!), though it is conjectured to give exponential *time* speedup ($\text{P} \stackrel{?}{=} \text{NP}$).
3. **Two-way infinite tape TM** $\equiv$ One-way infinite tape TM.
4. **2-Stack PDA** $\equiv$ Turing Machine! (One stack holds symbols to the left of the head, the other holds symbols to the right of the head.)
5. **Linear Bounded Automaton (LBA)**: A NTM whose tape head is **restricted to the $n$ cells containing the input** (plus endmarkers). LBAs recognize **Context-Sensitive Languages (CSLs, Type 1)**.

#### The Chomsky Hierarchy

| Type | Language Class | Automaton | Grammar Production Form |
|---|---|---|---|
| **Type 3** | Regular | DFA / NFA | $A \to aB \mid a$ (Right-linear) or $A \to Ba \mid a$ |
| **Type 2** | Context-Free (CFL) | NPDA | $A \to \alpha$ ($A \in V, \alpha \in (V \cup \Sigma)^*$) |
| **Type 1** | Context-Sensitive (CSL) | LBA | $\alpha A \beta \to \alpha \gamma \beta$ ($\|\gamma\| \ge 1$) or $\|\alpha\| \le \|\beta\|$ |
| **Type 0** | Recursively Enumerable (RE) | Turing Machine | $\alpha \to \beta$ ($\alpha$ contains at least one variable) |

---

### 3. Recursive (Decidable) vs. Recursively Enumerable (RE) vs. co-RE

- **Recursively Enumerable (RE / TM-Recognizable)**: $L \in \text{RE}$ iff there exists a TM $M$ that **accepts** every $w \in L$, and for $w \notin L$, $M$ either **rejects or loops forever**.
  - Equivalent characterization: $L$ is the output of an **enumerator** TM (a TM with a printer that prints all strings in $L$, possibly in arbitrary order).
- **Recursive (R / Decidable)**: $L \in \text{R}$ iff there exists a **total** TM (a **decider**) $M$ that **halts on every input $w \in \Sigma^*$**—accepting if $w \in L$ and rejecting if $w \notin L$.
- **co-RE**: $L \in \text{co-RE}$ iff $\overline{L} \in \text{RE}$.

#### Fundamental Theorem: $\text{R} = \text{RE} \cap \text{co-RE}$
$$L \text{ is Recursive (Decidable)} \iff L \in \text{RE} \text{ and } \overline{L} \in \text{RE}$$
*(Proof: Run recognizers $M_L$ and $M_{\overline{L}}$ in parallel—alternating one step of each, called **dovetailing**. Since every $w \in \Sigma^*$ belongs to either $L$ or $\overline{L}$, one of the two machines MUST halt and accept!)*

#### Closure Properties of Recursive and RE Languages

| Operation | Recursive (R) | RE | co-RE |
|---|---|---|---|
| **Union** ($L_1 \cup L_2$) | **Yes** | **Yes** (dovetail $M_1, M_2$) | **Yes** |
| **Intersection** ($L_1 \cap L_2$) | **Yes** | **Yes** (run $M_1$, then $M_2$) | **Yes** |
| **Complement** ($\overline{L}$) | **Yes** | **No** ($A_{\text{TM}} \in \text{RE}$, $\overline{A_{\text{TM}}} \notin \text{RE}$) | **No** |
| **Concatenation** ($L_1 L_2$) | **Yes** | **Yes** (NTM guesses split) | **No** |
| **Kleene Star** ($L^*$) | **Yes** | **Yes** (NTM guesses splits) | **No** |
| **Homomorphism** ($h(L)$) | **No!** | **Yes** | **No** |
| **Inverse Homomorphism** ($h^{-1}(L)$) | **Yes** | **Yes** | **Yes** |

*(GATE Trap: Recursive languages are **NOT** closed under homomorphism! Why? Every RE language can be written as $h(L_{\text{rec}})$ for a decidable language $L_{\text{rec}}$ of valid accepting computation histories!)*

---

### 4. Countability, Universal TM, and the Halting Problem

1. **Cardinality Argument**:
   - Every TM can be encoded as a finite binary string $\langle M \rangle \in \{0, 1\}^*$.
   - Since $\{0, 1\}^*$ is **countably infinite** ($\aleph_0$), the set of all TMs (and hence all RE languages) is **countable**.
   - However, the set of all languages $\mathcal{P}(\Sigma^*)$ has cardinality $2^{\aleph_0}$ (**uncountable**, by Cantor's theorem).
   - Therefore, **almost all languages are non-RE** (and undecidable)!

2. **Universal Turing Machine ($U$)**: A single TM $U$ that takes $\langle M, w \rangle$ as input and simulates $M$ on $w$. Thus:
   $$A_{\text{TM}} = \{\langle M, w \rangle \mid M \text{ is a TM and } M \text{ accepts } w\} \in \text{RE}$$
   Similarly, the **Halting Problem**:
   $$H_{\text{TM}} = \{\langle M, w \rangle \mid M \text{ is a TM and } M \text{ halts on } w\} \in \text{RE}$$

3. **Undecidability of $A_{\text{TM}}$ and $H_{\text{TM}}$**: Both $A_{\text{TM}}$ and $H_{\text{TM}}$ are **RE but NOT Recursive** (undecidable), and their complements $\overline{A_{\text{TM}}}$ and $\overline{H_{\text{TM}}}$ are **not even RE**!

---

### 5. Mapping Reducibility ($\le_m$)
A language $A$ is **mapping reducible** (many-one reducible) to $B$, written $A \le_m B$, if there exists a **total computable function** $f: \Sigma^* \to \Sigma^*$ such that for all $w \in \Sigma^*$:
$$w \in A \iff f(w) \in B$$

**Golden Rules of Reduction ($A \le_m B$)**:
1. **Positive direction**:
   - $B \in \text{R} \implies A \in \text{R}$
   - $B \in \text{RE} \implies A \in \text{RE}$
   - $B \in \text{co-RE} \implies A \in \text{co-RE}$
2. **Contrapositive direction** (used to prove hardness/undecidability!):
   - $A \notin \text{R} \implies B \notin \text{R}$ (i.e., $A$ undecidable $\implies B$ undecidable!)
   - $A \notin \text{RE} \implies B \notin \text{RE}$
   - $A \notin \text{co-RE} \implies B \notin \text{co-RE}$

*(Remember the direction: **Known Undecidable $\le_m$ Target Problem**! Never reduce the target problem to a known undecidable problem to prove undecidability—that proves nothing!)*

**Turing Reducibility ($A \le_T B$)**: $A$ is decidable using an oracle for $B$. Note that $A \le_m B \implies A \le_T B$, and $\overline{A_{\text{TM}}} \le_T A_{\text{TM}}$ even though $\overline{A_{\text{TM}}} \not\le_m A_{\text{TM}}$!

---

### 6. Rice's Theorem
Let $\mathcal{P}$ be any **property of RE languages** (i.e., a set of RE languages, or equivalently a language of TM encodings $L_{\mathcal{P}} = \{\langle M \rangle \mid L(M) \in \mathcal{P}\}$).
$\mathcal{P}$ is called:
- **Semantic (language-based)**: Depends *only* on $L(M)$, not on the syntax/structure of $M$ (i.e., $L(M_1) = L(M_2) \implies (\langle M_1 \rangle \in L_{\mathcal{P}} \iff \langle M_2 \rangle \in L_{\mathcal{P}})$).
- **Non-trivial**: There exists at least one RE language $L_1 \in \mathcal{P}$ AND at least one RE language $L_2 \notin \mathcal{P}$ (i.e., $L_{\mathcal{P}} \neq \emptyset$ and $L_{\mathcal{P}} \neq \{\text{all TMs}\}$).

**Rice's Theorem**: **Every non-trivial semantic property of RE languages is UNDECIDABLE.**

**When Rice's Theorem Does NOT Apply (CRITICAL GATE TRAPS!)**:
1. **Syntactic properties** of $M$ (depend on the TM's description, not $L(M)$):
   - "Does $M$ have $\le 10$ states?" $\to$ **Decidable**!
   - "Does $M$ halt on $w$ within $100$ steps?" $\to$ **Decidable** (just simulate $100$ steps)!
   - "Does $M$ ever move its head left on input $\varepsilon$?" $\to$ **Decidable**!
2. **Trivial properties**:
   - "Is $L(M)$ an RE language?" $\to$ Always true, hence **Decidable**!
3. **Properties of DFAs/CFGs** (not TMs!):
   - "Is $L(D)$ finite?" for a **DFA** $D$ is **Decidable**, even though "Is $L(M)$ finite?" for a **TM** $M$ is **Undecidable** by Rice's theorem!

---

### 7. Master Decidability Table (GATE Exam Goldmine!)

| Problem | Regular (DFA) | DCFL (DPDA) | CFL (CFG/NPDA) | CSL (LBA) | Recursive / RE (TM) |
|---|---|---|---|---|---|
| **Membership** ($w \in L$?) | **Decidable** | **Decidable** | **Decidable** | **Decidable** | **R**: Decidable / **RE**: **Undecidable** ($A_{\text{TM}}$) |
| **Emptiness** ($L = \emptyset$?) | **Decidable** | **Decidable** | **Decidable** | **Undecidable** | **Undecidable** ($E_{\text{TM}} \in \text{co-RE} \setminus \text{R}$) |
| **Finiteness** ($L$ finite?) | **Decidable** | **Decidable** | **Decidable** | **Undecidable** | **Undecidable** (not RE, not co-RE) |
| **Universality** ($L = \Sigma^*$?) | **Decidable** | **Decidable** | **Undecidable** | **Undecidable** | **Undecidable** (not RE, not co-RE) |
| **Equivalence** ($L_1 = L_2$?) | **Decidable** | **Decidable** | **Undecidable** | **Undecidable** | **Undecidable** (not RE, not co-RE) |
| **Containment** ($L_1 \subseteq L_2$?) | **Decidable** | **Undecidable** | **Undecidable** | **Undecidable** | **Undecidable** |
| **Disjointness** ($L_1 \cap L_2 = \emptyset$?) | **Decidable** | **Undecidable** | **Undecidable** | **Undecidable** | **Undecidable** |
| **Regularity** ($L$ regular?) | Trivial (Yes) | **Decidable** | **Undecidable** | **Undecidable** | **Undecidable** (Rice's Thm) |

**Also Undecidable**:
- **Post Correspondence Problem (PCP)**: Given pairs $(u_1, v_1), \dots, (u_k, v_k)$, does there exist a non-empty sequence $i_1, \dots, i_m$ such that $u_{i_1}\cdots u_{i_m} = v_{i_1}\cdots v_{i_m}$? $\to$ **Undecidable** (specifically $\in \text{RE} \setminus \text{R}$), though **decidable over a unary alphabet $|\Sigma| = 1$**!

---

## D. Mathematical Treatment

### 1. Diagonalization Proof That $A_{\text{TM}}$ Is Undecidable
Suppose for contradiction that $A_{\text{TM}}$ is decidable, so there exists a decider TM $H$ such that:
$$H(\langle M, w \rangle) = \begin{cases} \text{accept} & \text{if } M \text{ accepts } w \\ \text{reject} & \text{if } M \text{ does not accept } w \end{cases}$$
Construct a new TM $D$ that takes $\langle M \rangle$ as input and runs:
1. Run $H$ on $\langle M, \langle M \rangle \rangle$.
2. Output the **opposite** of $H$: if $H$ accepts, $D$ **rejects**; if $H$ rejects, $D$ **accepts**.

Since $H$ always halts, $D$ always halts. Now run $D$ on its own encoding $\langle D \rangle$:
- $D(\langle D \rangle)$ accepts $\iff H(\langle D, \langle D \rangle \rangle)$ rejects $\iff D$ does not accept $\langle D \rangle$.
**Contradiction!** Therefore $H$ cannot exist, so $A_{\text{TM}}$ is undecidable. $\blacksquare$

**Corollary ($\overline{A_{\text{TM}}} \notin \text{RE}$)**:
We know $A_{\text{TM}} \in \text{RE}$ (via Universal TM $U$). If $\overline{A_{\text{TM}}}$ were also in $\text{RE}$, then by the theorem $\text{R} = \text{RE} \cap \text{co-RE}$, $A_{\text{TM}}$ would be decidable—contradiction! Thus $\overline{A_{\text{TM}}} \notin \text{RE}$.

### 2. Proof of Rice's Theorem (via Reduction from $A_{\text{TM}}$)
Let $\mathcal{P}$ be a non-trivial semantic property of RE languages, and let $L_{\mathcal{P}} = \{\langle M \rangle \mid L(M) \in \mathcal{P}\}$.
Without loss of generality, assume $\emptyset \notin \mathcal{P}$ (if $\emptyset \in \mathcal{P}$, apply the proof to $\overline{\mathcal{P}}$ instead, since $\text{R}$ is closed under complement).
Since $\mathcal{P}$ is non-trivial, there exists some TM $T$ such that $L(T) \in \mathcal{P}$.

We reduce $A_{\text{TM}} \le_m L_{\mathcal{P}}$: given $\langle M, w \rangle$, construct a TM $M'$ that on input $x$:
1. Simulates $M$ on $w$ (ignoring $x$).
2. If $M$ accepts $w$, then $M'$ simulates $T$ on $x$ and outputs whatever $T$ outputs.

Let's check $L(M')$:
- If $\langle M, w \rangle \in A_{\text{TM}}$ ($M$ accepts $w$), then $M'$ behaves identically to $T$, so $L(M') = L(T) \in \mathcal{P}$, hence $\langle M' \rangle \in L_{\mathcal{P}}$.
- If $\langle M, w \rangle \notin A_{\text{TM}}$ ($M$ does not accept $w$), then step 1 never accepts, so $L(M') = \emptyset \notin \mathcal{P}$, hence $\langle M' \rangle \notin L_{\mathcal{P}}$.

Since constructing $\langle M' \rangle$ from $\langle M, w \rangle$ is computable, $A_{\text{TM}} \le_m L_{\mathcal{P}}$. Because $A_{\text{TM}}$ is undecidable, $L_{\mathcal{P}}$ is **undecidable**. $\blacksquare$

---

## E. Worked Examples

### Example 1 (Beginner): Identifying Recursive vs. RE vs. Non-RE
Classify $L = \{\langle M \rangle \mid M \text{ is a TM and } L(M) = \emptyset\}$ (i.e., $E_{\text{TM}}$).
- By Rice's Theorem, $E_{\text{TM}}$ is a non-trivial semantic property ($L(M_{\emptyset}) = \emptyset$ satisfies it, $L(M_{\Sigma^*}) = \Sigma^*$ does not), so $E_{\text{TM}}$ is **undecidable**.
- Is $E_{\text{TM}} \in \text{RE}$? Consider $\overline{E_{\text{TM}}} = \{\langle M \rangle \mid L(M) \neq \emptyset\}$. Using **dovetailing**, a TM can simulate $M$ on $w_1, w_2, \dots$ for $1, 2, \dots$ steps and accept as soon as $M$ accepts *some* $w_i$. Thus $\overline{E_{\text{TM}}} \in \text{RE}$, meaning $E_{\text{TM}} \in \text{co-RE}$.
- Since $E_{\text{TM}} \notin \text{R}$ and $E_{\text{TM}} \in \text{co-RE}$, it **cannot** be in $\text{RE}$ (otherwise $\text{RE} \cap \text{co-RE} = \text{R}$).
- **Answer**: $E_{\text{TM}} \in \text{co-RE} \setminus \text{R}$ (undecidable, not RE).

---

### Example 2 (Intermediate): Reduction from $A_{\text{TM}}$ to $H_{\text{TM}}$
Prove $H_{\text{TM}} = \{\langle M, w \rangle \mid M \text{ halts on } w\}$ is undecidable via $A_{\text{TM}} \le_m H_{\text{TM}}$.
Given $\langle M, w \rangle$, construct $M'$ on input $x$:
- Run $M$ on $x$.
- If $M$ accepts $x$, accept; if $M$ rejects $x$, **enter an infinite loop**!
Now: $\langle M, w \rangle \in A_{\text{TM}} \iff M$ accepts $w \iff M'$ halts on $w \iff \langle M', w \rangle \in H_{\text{TM}}$.
Since $A_{\text{TM}}$ is undecidable, $H_{\text{TM}}$ is undecidable!

---

### Example 3 (GATE-Level): Syntactic vs. Semantic Trap
Consider two problems about an arbitrary TM $M$:
- $P_1$: "Does $M$ accept at least $3$ strings?"
- $P_2$: "Does $M$ have at least $3$ states?"
Which are decidable?
- $P_1$ is a **non-trivial semantic** property of $L(M)$ ($|L(M)| \ge 3$). By **Rice's Theorem**, $P_1$ is **undecidable**! (In fact, $P_1 \in \text{RE} \setminus \text{R}$ via dovetailing.)
- $P_2$ is a **syntactic** property of $\langle M \rangle$: simply count the states in the encoding $\langle M \rangle$. Thus $P_2$ is **decidable**!

---

### Example 4 (Tricky): Neither RE nor co-RE!
Show that $EQ_{\text{TM}} = \{\langle M_1, M_2 \rangle \mid L(M_1) = L(M_2)\}$ is **neither RE nor co-RE**.
- To show $EQ_{\text{TM}} \notin \text{RE}$: Reduce $\overline{A_{\text{TM}}} \le_m EQ_{\text{TM}}$. Given $\langle M, w \rangle$, let $M_1$ be a TM with $L(M_1) = \emptyset$, and let $M_2$ on input $x$ simulate $M$ on $w$ and accept $x$ if $M$ accepts $w$. Then $M$ does not accept $w \iff L(M_2) = \emptyset = L(M_1) \iff \langle M_1, M_2 \rangle \in EQ_{\text{TM}}$. Since $\overline{A_{\text{TM}}} \notin \text{RE}$, $EQ_{\text{TM}} \notin \text{RE}$.
- To show $EQ_{\text{TM}} \notin \text{co-RE}$ (i.e., $\overline{EQ_{\text{TM}}} \notin \text{RE}$): Reduce $\overline{A_{\text{TM}}} \le_m \overline{EQ_{\text{TM}}}$, or equivalently $A_{\text{TM}} \le_m EQ_{\text{TM}}$! Wait: $A_{\text{TM}} \le_m EQ_{\text{TM}}$ gives $\overline{A_{\text{TM}}} \le_m \overline{EQ_{\text{TM}}}$! Let $M_1$ accept $\Sigma^*$, and $M_2$ on $x$ simulate $M$ on $w$ and accept $x$ if $M$ accepts $w$. Then $M$ accepts $w \iff L(M_2) = \Sigma^* = L(M_1) \iff \langle M_1, M_2 \rangle \in EQ_{\text{TM}}$. Taking complements: $\langle M, w \rangle \in \overline{A_{\text{TM}}} \iff \langle M_1, M_2 \rangle \in \overline{EQ_{\text{TM}}}$, so $\overline{EQ_{\text{TM}}} \notin \text{RE}$, hence $EQ_{\text{TM}} \notin \text{co-RE}$!

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE CS
1. **Decidability / RE / co-RE classification**:
   - *Quick test for RE*: "Can I verify a YES answer in finite time by running $M$ (using dovetailing if needed)?"
     - YES for: $A_{\text{TM}}$, $H_{\text{TM}}$, $\overline{E_{\text{TM}}}$ ("$L(M) \neq \emptyset$"), "$|L(M)| \ge k$", PCP.
     - NO for: $E_{\text{TM}}$ ("$L(M) = \emptyset$"), $\overline{A_{\text{TM}}}$, $\overline{H_{\text{TM}}}$, "$L(M) = \Sigma^*$".
2. **Rice's Theorem traps**: Always check *both*:
   - Is it about **TMs** (not DFAs/CFGs)?
   - Is it **semantic** (depends only on $L(M)$) and **non-trivial**?
3. **Reduction direction**: $A \le_m B$ means $B$ is *at least as hard* as $A$. To prove $X$ is undecidable, reduce **Known Undecidable $\le_m X$**.
4. **Closure properties**: Remember Recursive is closed under $\overline{\phantom{L}}$, **NOT** homomorphism $h$. RE is closed under $h$, **NOT** $\overline{\phantom{L}}$.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MCQ]
Which of the following languages is **Recursively Enumerable (RE)** but **NOT Recursive (Decidable)**?
- (A) $\{\langle M \rangle \mid M \text{ is a TM and } L(M) = \emptyset\}$
- (B) $\{\langle M \rangle \mid M \text{ is a TM and } L(M) \text{ contains at least two strings}\}$
- (C) $\{\langle M \rangle \mid M \text{ is a TM and } M \text{ has at most } 5 \text{ states}\}$
- (D) $\{\langle M, w \rangle \mid M \text{ is a TM and } M \text{ does not halt on } w\}$

<details>
<summary>Solution</summary>

**Answer**: **(B)**

- **(B) is in $\text{RE} \setminus \text{R}$**: By Rice's theorem, "$|L(M)| \ge 2$" is a non-trivial semantic property, so it is undecidable ($\notin \text{R}$). However, a TM can dovetail $M$ on all strings $w_1, w_2, \dots \in \Sigma^*$ and accept as soon as $M$ accepts two distinct strings, so it is in $\text{RE}$.
- **(A) is $E_{\text{TM}}$**: Undecidable and in $\text{co-RE} \setminus \text{R}$, so **NOT** in $\text{RE}$.
- **(C) is Decidable ($\in \text{R}$)**: Syntactic property of $\langle M \rangle$ (just count states).
- **(D) is $\overline{H_{\text{TM}}}$**: Undecidable and in $\text{co-RE} \setminus \text{R}$, so **NOT** in $\text{RE}$.

</details>

---

### Q2. [ORIGINAL PRACTICE — MSQ]
Let $L_1$ and $L_2$ be languages over $\Sigma$. Which of the following statements are **TRUE**?
- (A) If $L_1 \le_m L_2$ and $L_2$ is decidable, then $L_1$ is decidable.
- (B) If $L_1 \le_m L_2$ and $L_1$ is RE, then $L_2$ is RE.
- (C) If $L_1 \cup L_2$ is decidable and $L_1 \cap L_2 = \emptyset$, then $L_1$ must be decidable.
- (D) If $L_1$ is RE and $\overline{L_1} \le_m L_1$, then $L_1$ is decidable.

<details>
<summary>Solution</summary>

**Answer**: **(A), (D)**

- **(A) is TRUE**: To decide $L_1$ on $w$, compute $f(w)$ and run the decider for $L_2$ on $f(w)$.
- **(B) is FALSE**: Knowing the *easier* problem $L_1$ is RE says nothing about $L_2$! (E.g., $\emptyset \le_m \overline{A_{\text{TM}}}$; $\emptyset$ is RE, $\overline{A_{\text{TM}}}$ is not RE.)
- **(C) is FALSE**: Take $L_1 = A_{\text{TM}}$ and $L_2 = \overline{A_{\text{TM}}}$. Their union is $\Sigma^*$ (decidable) and $L_1 \cap L_2 = \emptyset$, yet neither $L_1$ nor $L_2$ is decidable!
- **(D) is TRUE**: Since $L_1 \in \text{RE}$ and $\overline{L_1} \le_m L_1$, we get $\overline{L_1} \in \text{RE}$ (hence $L_1 \in \text{co-RE}$). Since $L_1 \in \text{RE} \cap \text{co-RE}$, $L_1$ is decidable!

</details>

---

### Q3. [ORIGINAL PRACTICE — MCQ]
Which of the following problems is **DECIDABLE**?
- (A) Given a CFG $G$, is $L(G) = \Sigma^*$?
- (B) Given a TM $M$, does $M$ accept $\varepsilon$ within $50$ steps?
- (C) Given a TM $M$, is $L(M)$ context-free?
- (D) Given an LBA $M$, is $L(M) = \emptyset$?

<details>
<summary>Solution</summary>

**Answer**: **(B)**

- **(B) is DECIDABLE**: Simulate $M$ on $\varepsilon$ for at most $50$ steps. If it enters $q_{\text{accept}}$ within $50$ steps, output YES; otherwise output NO. Guaranteed to halt!
- **(A) is UNDECIDABLE**: Universality of a CFG is undecidable.
- **(C) is UNDECIDABLE**: By Rice's theorem, "is $L(M)$ context-free?" is a non-trivial semantic property of RE languages.
- **(D) is UNDECIDABLE**: Emptiness of an LBA (Context-Sensitive Language) is undecidable (whereas membership for LBA is decidable).

</details>

---

### Q4. [ORIGINAL PRACTICE — NAT]
Consider the language $L = \{a^n b^n c^n \mid n \ge 0\}$. What is the minimum number of **stacks** required by a finite-state automaton (with read-only one-way input tape) to recognize $L$?

<details>
<summary>Solution</summary>

**Answer**: `2`

- With $0$ stacks (DFA/NFA): only Regular languages.
- With $1$ stack (PDA): only CFLs, and $L = \{a^n b^n c^n\}$ is not a CFL.
- With $2$ stacks (2-stack PDA): equivalent in power to a Turing Machine, which easily recognizes $L$ (push `a`s onto Stack 1; on `b`s, pop Stack 1 and push onto Stack 2; on `c`s, pop Stack 2).

</details>

---

### Q5. [ORIGINAL PRACTICE — MCQ]
Let $L$ be a language such that $L$ is **Recursive (Decidable)** and $h$ is a **homomorphism**. What can be said about $h(L)$?
- (A) $h(L)$ must be Recursive.
- (B) $h(L)$ must be Recursively Enumerable, and may not be Recursive.
- (C) $h(L)$ need not even be Recursively Enumerable.
- (D) $h(L)$ is Recursive iff $h$ is $\varepsilon$-free.

<details>
<summary>Solution</summary>

**Answer**: **(B)** (Wait: note that if $h$ IS $\varepsilon$-free, $h(L)$ IS Recursive! Let's check (D) carefully!)
Wait—is $h(L)$ Recursive iff $h$ is $\varepsilon$-free? No! If $h$ is *not* $\varepsilon$-free (e.g., $h(a) = \varepsilon$ for $L = a^*$), $h(L) = \{\varepsilon\}$ is STILL Recursive! So "iff" in (D) is FALSE; "if" is true, "only if" is false!
And **(B)** is completely accurate: Recursive languages are NOT closed under general homomorphism, because $h$ can erase arbitrarily long witnesses of an accepting TM computation, so $h(L)$ is guaranteed to be in $\text{RE}$ (since $L \in \text{R} \subseteq \text{RE}$ and $\text{RE}$ is closed under homomorphism) and may not be Recursive!

</details>

---

## H. Previous-Year Questions (PYQs)

- **Status**: `Pending PYQ verification` (no TOC PYQs are currently indexed in `PYQ_DATABASE/CS/`).
- Relevant verified GATE CS PYQs from `SRC-018` covering Recursive vs. RE languages, Rice's theorem, decidability tables, and reductions will be cross-linked here once added to `PYQ_DATABASE/CS/`.

---

## I. Final Revision

### One-Page Summary
1. **TM Variants**: Single-tape TM $\equiv$ Multi-tape TM $\equiv$ NTM $\equiv$ 2-stack PDA $\equiv$ Enumerator.
2. **$\text{R} = \text{RE} \cap \text{co-RE}$**: $L$ is decidable iff both $L$ and $\overline{L}$ are RE.
3. **Countability**: TMs are countable ($\aleph_0$); languages are uncountable ($2^{\aleph_0}$) $\implies$ non-RE languages exist.
4. **$A_{\text{TM}}$ and $H_{\text{TM}}$**: In $\text{RE} \setminus \text{R}$. Their complements are **not** in $\text{RE}$.
5. **Reductions ($A \le_m B$)**: $A$ undecidable $\implies B$ undecidable; $A \notin \text{RE} \implies B \notin \text{RE}$.
6. **Rice's Theorem**: Every non-trivial **semantic** property of RE languages is **undecidable**. (Does NOT apply to syntactic properties or DFA/CFG problems.)
7. **Closure**: $\text{R}$ is closed under $\cup, \cap, \overline{\phantom{L}}, \cdot, *, h^{-1}$ (NOT $h$). $\text{RE}$ is closed under $\cup, \cap, \cdot, *, h, h^{-1}$ (NOT $\overline{\phantom{L}}$).

### Quick Recall Questions
1. *Can an NTM recognize a language that a deterministic TM cannot?*
   - **Ans**: **No!** NTMs and DTMs recognize the exact same class (RE) and decide the exact same class (Recursive).
2. *Is $E_{\text{TM}}$ in RE, co-RE, or neither?*
   - **Ans**: **co-RE** (and not RE, because $\overline{E_{\text{TM}}} \in \text{RE}$ and $E_{\text{TM}} \notin \text{R}$).
3. *Why does Rice's theorem not say "Is $L(D)$ finite?" is undecidable for a DFA $D$?*
   - **Ans**: Rice's theorem applies to **Turing Machines** (RE languages), not DFAs! For DFAs, finiteness is decidable.

---

## J. Mastery Test

**Instructions**: 5 questions | Time: 15 minutes | Total: 8 marks. Target: $\ge 6.5/8$ ($\ge 80\%$) without notes.

1. **[1 Mark — MCQ]** Which of the following is **FALSE**?
   - (A) Every finite language is Recursive.
   - (B) The complement of an RE language is always RE.
   - (C) If $L$ is Recursive, then $L^*$ is Recursive.
   - (D) Every Context-Sensitive Language is Recursive.

2. **[1 Mark — MCQ]** Which of the following problems is **UNDECIDABLE**?
   - (A) Given a DFA $D$, is $L(D) = \Sigma^*$?
   - (B) Given a CFG $G$ and string $w$, is $w \in L(G)$?
   - (C) Given a DPDA $M_1$ and DPDA $M_2$, is $L(M_1) = L(M_2)$?
   - (D) Given a TM $M$, does $M$ halt on $\varepsilon$?

3. **[2 Marks — MSQ]** Which of the following properties of a Turing Machine $M$ are **DECIDABLE**?
   - (A) $M$ has an even number of states.
   - (B) $L(M)$ is a regular language.
   - (C) $M$ writes a non-blank symbol on the tape within its first $10$ steps on input `01`.
   - (D) $L(M)$ is finite.

4. **[2 Marks — MCQ]** Let $X$ be a language such that $A_{\text{TM}} \le_m X$. Which of the following MUST be true?
   - (A) $X$ is in $\text{RE} \setminus \text{R}$.
   - (B) $X$ is undecidable.
   - (C) $\overline{X}$ is in $\text{RE}$.
   - (D) $X$ is decidable.

5. **[2 Marks — MCQ]** Suppose $L_1 \in \text{RE} \setminus \text{R}$ and $L_2 \in \text{R}$. Which of the following MUST be undecidable?
   - (A) $L_1 \cup L_2$
   - (B) $L_1 \cap L_2$
   - (C) $L_1 \setminus L_2$ when $L_2$ is finite
   - (D) $L_1 \cdot L_2$

<details>
<summary>Answer Key & Step-by-Step Solutions</summary>

1. **(B)**: $A_{\text{TM}} \in \text{RE}$, but $\overline{A_{\text{TM}}} \notin \text{RE}$. (D) is true: $\text{CSL} \subsetneq \text{Recursive}$.
2. **(D)**: Halting on $\varepsilon$ is undecidable (reduces from $A_{\text{TM}}$). (A), (B), (C) are all decidable.
3. **(A), (C)**: (A) and (C) are syntactic/bounded-step properties, hence decidable. (B) and (D) are non-trivial semantic properties of RE languages, hence undecidable by Rice's theorem.
4. **(B)**: Since $A_{\text{TM}} \le_m X$ and $A_{\text{TM}} \notin \text{R}$, $X \notin \text{R}$ (undecidable). Note $X$ doesn't *have* to be in $\text{RE}$ (e.g., $X$ could be non-RE and non-co-RE).
5. **(C)**: If $L_2$ is finite, $L_1 = (L_1 \setminus L_2) \cup (L_1 \cap L_2)$. Since $L_1 \cap L_2$ is finite (hence Recursive), if $L_1 \setminus L_2$ were Recursive, $L_1$ would be Recursive—contradiction! Counterexamples: (A) $L_2 = \Sigma^*$; (B) $L_2 = \emptyset$; (D) $L_2 = \emptyset$.

</details>

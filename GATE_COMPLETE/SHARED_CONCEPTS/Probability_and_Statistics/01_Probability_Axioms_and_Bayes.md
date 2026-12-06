# Module 01: Counting, Probability Axioms, Conditional Probability & Bayes' Theorem

## Metadata
- **Syllabus IDs**: `CS-EM-PS-001`, `DA-PS-001`, `DA-PS-002`
- **Paper(s)**: Shared (CS + DA)
- **Sources**: `SRC-001` (GATE CS Official Syllabus), `SRC-002` (GATE DA Official Syllabus), `SRC-005` (MIT 6.042J Mathematics for Computer Science), `SRC-017` (IIT Madras / NPTEL Probability and Statistics)

---

## A. Syllabus Mapping

### Official Syllabus Wording
- **GATE CS (`CS-EM-PS-001`)**:
  > *"Conditional probability and Bayes theorem."*
- **GATE DA (`DA-PS-001`)**:
  > *"Counting (permutation and combinations), probability axioms, Sample space, events, independent events, mutually exclusive events,"*
- **GATE DA (`DA-PS-002`)**:
  > *"marginal, conditional and joint probability, Bayes Theorem,"*

### Prerequisites
- Basic set theory (union, intersection, complement, De Morgan's laws, partitions) — see `CS-EM-DM-007` (Discrete Mathematics: Combinatorics & Sets).
- Elementary algebra and summations.

### Related CS vs. DA Topics & Depth Distinction
| Dimension | GATE CS Emphasis | GATE DA Emphasis |
| :--- | :--- | :--- |
| **Counting** | Covered separately under Discrete Mathematics (`CS-EM-DM-007`). Used in probability problems involving uniform finite sample spaces (e.g., hashing, randomized algorithms). | Explicitly inside Probability & Statistics (`DA-PS-001`). Heavy emphasis on combinatorics with replacement, multinomial coefficients, and pigeonhole/inclusion-exclusion in probability. |
| **Axioms & Events** | Assumed as background for conditional probability; tested via tricky set-algebra/independence identities. | Explicitly tested (`DA-PS-001`): sample spaces, Kolmogorov axioms, mutually exclusive vs. independent events. |
| **Joint / Marginal / Conditional** | Mostly 1D event-based conditional probability and tree diagrams. | Explicitly tested (`DA-PS-002`) via **2D/multi-way joint probability tables**, marginalization ($\sum_y P(X,Y)$), and conditional distributions—directly foundational for Naive Bayes, Bayesian Networks, and ML classification. |
| **Bayes' Theorem** | Medical/urn/reliability problems, 2-step conditional probability, total probability partitions. | All of CS plus **sequential Bayesian updating**, base-rate fallacy, likelihood vs. prior vs. posterior terminology, and multi-class MAP/ML decision framing. |

---

## B. Fundamentals

### 1. Why Does Probability Exist?
In deterministic mathematics ($2 + 2 = 4$), knowing the inputs determines the output with certainty. In computer science and data science, we constantly face **uncertainty**:
- Will a packet drop on a noisy network link?
- Will a randomized Quicksort pivot split an array evenly?
- Given that a patient tests positive for a disease, or an email contains the word `"free"`, what is the probability the disease is present or the email is spam?

Probability theory is the mathematical framework for **quantifying uncertainty** consistently so that rational decisions and predictions can be made.

### 2. Core Definitions from Scratch

1. **Random Experiment ($\mathcal{E}$)**: Any process whose outcome cannot be predicted with certainty beforehand, even if repeated under identical conditions (e.g., tossing a coin twice, measuring server response time).
2. **Sample Space ($\Omega$ or $S$)**: The set of **all possible outcomes** of a random experiment.
   - *Discrete (finite or countably infinite)*: Tossing two coins $\Omega = \{HH, HT, TH, TT\}$; number of packet retries before success $\Omega = \{1, 2, 3, \dots\}$.
   - *Continuous (uncountably infinite)*: Server latency in milliseconds $\Omega = [0, \infty)$.
3. **Sample Point ($\omega$)**: A single element $\omega \in \Omega$ (an atomic outcome).
4. **Event ($E$)**: A subset of the sample space ($E \subseteq \Omega$).
   - **Elementary (Simple) Event**: A singleton subset $\{\omega\}$.
   - **Compound Event**: A subset with two or more outcomes (e.g., "at least one head" $= \{HH, HT, TH\}$).
   - **Impossible Event**: The empty set $\emptyset$.
   - **Sure (Certain) Event**: The entire sample space $\Omega$.
   - *Technical Note*: For uncountable $\Omega$ (like $\mathbb{R}$), not every pathological subset can be assigned a consistent probability; we restrict events to a well-behaved collection $\mathcal{F}$ called a **$\sigma$-algebra** (closed under complements and countable unions). For all GATE problems, every standard interval or discrete subset is a valid event.

5. **Set Operations as Logical Connectives**:
   - $A \cup B$: "$A$ **or** $B$ occurs" (at least one of $A, B$).
   - $A \cap B$ (or $AB$): "$A$ **and** $B$ both occur".
   - $A^c$ (or $\bar{A}$, $A'$): "$A$ does **not** occur" ($\Omega \setminus A$).
   - $A \setminus B = A \cap B^c$: "$A$ occurs **but** $B$ does not".

### 3. Intuition Behind Conditional Probability & Bayes' Theorem
Suppose you roll a fair 6-sided die: $\Omega = \{1, 2, 3, 4, 5, 6\}$.
- Without extra information, $P(\text{roll is } 6) = 1/6$.
- Now a friend peeks and tells you: *"The outcome is an even number"* ($B = \{2, 4, 6\}$).
- Your universe of possibilities **shrinks** from $\Omega$ (size 6) to $B$ (size 3). Within this reduced sample space $B$, only $\{6\}$ satisfies $A = \{6\}$. Thus $P(A \mid B) = 1/3$.

```
Original Universe Ω (size 6)         Conditioned on B = {2, 4, 6} (size 3)
+---+---+---+---+---+---+            +---+---+---+
| 1 | 2 | 3 | 4 | 5 | 6 |   =====>   | 2 | 4 | 6 |  --> P(6 | Even) = 1/3
+---+---+---+---+---+---+            +---+---+---+
```

**Bayes' Theorem** simply reverses the direction of conditioning: if we know how likely a *symptom* is given a *cause* ($P(\text{Positive} \mid \text{Disease})$), Bayes' theorem tells us how likely the *cause* is given the *symptom* ($P(\text{Disease} \mid \text{Positive})$).

---

## C. Complete Conceptual Coverage

### 1. Counting Principles (Crucial for `DA-PS-001` & Uniform Spaces)
When all outcomes in a finite sample space $\Omega$ are **equally likely**, probability reduces to counting:
$$P(E) = \frac{|E|}{|\Omega|}$$

- **Rule of Product (Multiplication Principle)**: If task 1 can be done in $m$ ways and task 2 in $n$ ways (for each choice of task 1), both together can be done in $m \times n$ ways.
- **Rule of Sum (Addition Principle)**: If task 1 (done in $m$ ways) and task 2 (done in $n$ ways) are mutually exclusive, either can be done in $m + n$ ways.

| Counting Scenario | Formula | Order Matters? | Repetition Allowed? |
| :--- | :---: | :---: | :---: |
| **$k$-tuples from $n$ distinct items** | $n^k$ | Yes | Yes |
| **Permutations ($k$ from $n$ distinct)** | $P(n, k) = \frac{n!}{(n-k)!}$ | Yes | No |
| **Permutations of multiset** ($n$ items with counts $n_1, \dots, n_r$) | $\frac{n!}{n_1! \, n_2! \cdots n_r!}$ | Yes | Limited |
| **Combinations ($k$ from $n$ distinct)** | $\binom{n}{k} = \frac{n!}{k!(n-k)!}$ | No | No |
| **Combinations with repetition (Stars & Bars)** | $\binom{n + k - 1}{k}$ | No | Yes |

- **Stars and Bars (Integer Solutions)**:
  - Number of non-negative integer solutions ($x_i \ge 0$) to $x_1 + x_2 + \dots + x_n = k$ is $\binom{n + k - 1}{k} = \binom{n + k - 1}{n - 1}$.
  - Number of **positive** integer solutions ($x_i \ge 1$) to $x_1 + \dots + x_n = k$ (with $k \ge n$) is $\binom{k - 1}{n - 1}$ (give 1 to each variable first, leaving $k-n$ to distribute).

- **Edge Case**: $0! = 1$, $\binom{n}{0} = \binom{n}{n} = 1$, and $\binom{n}{k} = 0$ if $k > n$ or $k < 0$.

### 2. Kolmogorov's Probability Axioms
A probability measure $P$ on $(\Omega, \mathcal{F})$ is any function $P: \mathcal{F} \to \mathbb{R}$ satisfying three axioms:
1. **Non-negativity**: $P(A) \ge 0$ for every event $A \in \mathcal{F}$.
2. **Normalization**: $P(\Omega) = 1$.
3. **Countable Additivity**: If $A_1, A_2, A_3, \dots$ are pairwise **mutually exclusive** (disjoint) events ($A_i \cap A_j = \emptyset$ for $i \ne j$), then:
   $$P\left(\bigcup_{i=1}^{\infty} A_i\right) = \sum_{i=1}^{\infty} P(A_i)$$

### 3. Mutually Exclusive vs. Independent Events (The #1 Conceptual Trap)
- **Mutually Exclusive (Disjoint) Events**: $A$ and $B$ cannot happen together: $A \cap B = \emptyset$, so $P(A \cap B) = 0$.
  - *Property*: Structural/set-theoretic property of the sample space (does not depend on $P$, except that $P(A \cap B)=0$).
- **Independent Events**: Knowing $B$ occurred gives **no information** about whether $A$ occurred:
  $$P(A \cap B) = P(A) P(B)$$
  Equivalently (when $P(B) > 0$), $P(A \mid B) = P(A)$.
  - *Property*: Depends on the probability measure $P$! Two events can be independent under one probability assignment and dependent under another.

> **Critical Theorem**: If $P(A) > 0$ and $P(B) > 0$, then **$A$ and $B$ CANNOT be both mutually exclusive and independent**.
> *Proof*: If mutually exclusive, $P(A \cap B) = 0$. If independent, $P(A \cap B) = P(A)P(B) > 0$. Contradiction ($0 \ne >0$).
> *Intuition*: If $A$ and $B$ are mutually exclusive, knowing $B$ happened tells you with 100% certainty that $A$ did *not* happen ($P(A \mid B) = 0 \ne P(A)$)—so they are maximally dependent!

- **Pairwise vs. Mutual Independence** (for 3+ events $A, B, C$):
  - **Pairwise independent**: $P(A\cap B)=P(A)P(B)$, $P(B\cap C)=P(B)P(C)$, $P(A\cap C)=P(A)P(C)$.
  - **Mutually independent**: Pairwise independent **AND** $P(A \cap B \cap C) = P(A)P(B)P(C)$.
  - *Classic Counterexample*: Toss 2 fair coins. Let $A = \{\text{1st is H}\}$, $B = \{\text{2nd is H}\}$, $C = \{\text{both coins match}\}$. Each has probability $1/2$. Pairwise intersections each have probability $1/4 = (1/2)(1/2)$. Yet $A \cap B \cap C = \{HH\}$ has probability $1/4 \ne 1/8$. So $A, B, C$ are pairwise independent but **not** mutually independent!
  - **Complement Property**: If $A$ and $B$ are independent, then $(A, B^c)$, $(A^c, B)$, and $(A^c, B^c)$ are all independent.

### 4. Marginal, Joint, and Conditional Probability (`DA-PS-002`)
In Data Science and ML, we frequently work with two (or more) discrete attributes $X$ and $Y$ simultaneously:
- **Joint Probability** $P(X = x, Y = y) = P(\{X = x\} \cap \{Y = y\})$: Probability that $X$ takes value $x$ AND $Y$ takes value $y$ simultaneously. Sum over all $(x, y)$ must equal $1$.
- **Marginal Probability** $P(X = x)$: Obtained by **marginalizing** (summing) out the other variable:
  $$P(X = x) = \sum_{y} P(X = x, Y = y)$$
- **Conditional Probability** $P(X = x \mid Y = y)$:
  $$P(X = x \mid Y = y) = \frac{P(X = x, Y = y)}{P(Y = y)}, \quad \text{provided } P(Y = y) > 0$$
- **Independence in Joint Tables**: $X$ and $Y$ are independent iff $P(X = x, Y = y) = P(X = x) P(Y = y)$ for **every** pair $(x, y)$.

### 5. Partition, Law of Total Probability, and Bayes' Theorem
Let $\{B_1, B_2, \dots, B_n\}$ be a **partition** of $\Omega$:
1. Pairwise disjoint: $B_i \cap B_j = \emptyset$ for $i \ne j$.
2. Exhaustive: $\bigcup_{i=1}^n B_i = \Omega$, with $P(B_i) > 0$.

Then for any event $A$:
- **Law of Total Probability (LTP)**:
  $$P(A) = \sum_{i=1}^n P(A \cap B_i) = \sum_{i=1}^n P(A \mid B_i) P(B_i)$$
- **Bayes' Theorem**:
  $$P(B_k \mid A) = \frac{P(A \mid B_k) P(B_k)}{P(A)} = \frac{P(A \mid B_k) P(B_k)}{\sum_{i=1}^n P(A \mid B_i) P(B_i)}, \quad \text{for } P(A) > 0$$

```
        P(B1)         P(A | B1)
      +-------> B1 -------------> A   (Joint: P(B1) P(A|B1))
     /
Root o--------> B2 -------------> A   (Joint: P(B2) P(A|B2))
     \  P(B2)         P(A | B2)
      \
       -------> Bn -------------> A   (Joint: P(Bn) P(A|Bn))
        P(Bn)         P(A | Bn)
```
In Bayesian inference (DA):
- $P(B_k)$ = **Prior** (belief before seeing evidence $A$).
- $P(A \mid B_k)$ = **Likelihood** (how probable the evidence is under hypothesis $B_k$).
- $P(A)$ = **Evidence / Marginal Likelihood** (normalizing constant).
- $P(B_k \mid A)$ = **Posterior** (updated belief after seeing evidence $A$).

---

## D. Mathematical Treatment

### 1. Deriving Key Identities from Kolmogorov's Axioms

1. **Complement Rule**: $P(A^c) = 1 - P(A)$.
   - *Derivation*: $A$ and $A^c$ are disjoint and $A \cup A^c = \Omega$. By Axiom 2 and Axiom 3:
     $$1 = P(\Omega) = P(A \cup A^c) = P(A) + P(A^c) \implies P(A^c) = 1 - P(A)$$
   - *Corollary*: $P(\emptyset) = 1 - P(\Omega) = 0$.

2. **Monotonicity**: If $A \subseteq B$, then $P(A) \le P(B)$.
   - *Derivation*: Write $B = A \cup (B \cap A^c)$, where $A$ and $B \cap A^c$ are disjoint. By Axiom 3 and Axiom 1:
     $$P(B) = P(A) + P(B \cap A^c) \ge P(A) + 0 = P(A)$$
   - *Corollary*: Since $A \subseteq \Omega$, $0 \le P(A) \le 1$ for all events $A$.

3. **Inclusion-Exclusion Principle (2 Events)**:
   $$P(A \cup B) = P(A) + P(B) - P(A \cap B)$$
   - *Derivation*: Decompose $A \cup B$ into three disjoint parts: $(A \setminus B)$, $(A \cap B)$, $(B \setminus A)$.
     - $P(A) = P(A \setminus B) + P(A \cap B)$
     - $P(B) = P(B \setminus A) + P(A \cap B)$
     - Adding both: $P(A) + P(B) = [P(A \setminus B) + P(A \cap B) + P(B \setminus A)] + P(A \cap B) = P(A \cup B) + P(A \cap B)$.
   - **3 Events**:
     $$P(A \cup B \cup C) = P(A) + P(B) + P(C) - P(A\cap B) - P(B\cap C) - P(A\cap C) + P(A\cap B\cap C)$$

4. **Boole's Inequality (Union Bound)**: For any events $A_1, \dots, A_n$ (not necessarily disjoint):
   $$P\left(\bigcup_{i=1}^n A_i\right) \le \sum_{i=1}^n P(A_i)$$
   - *Derivation*: By induction using $P(A \cup B) = P(A) + P(B) - P(A \cap B) \le P(A) + P(B)$ (since $P(A \cap B) \ge 0$).

5. **Bonferroni's Inequality**:
   $$P(A \cap B) \ge P(A) + P(B) - 1$$
   - *Derivation*: Since $P(A \cup B) \le 1$, we have $P(A) + P(B) - P(A \cap B) \le 1 \implies P(A \cap B) \ge P(A) + P(B) - 1$.

### 2. Chain Rule (Multiplication Rule) of Probability
From the definition $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, we get:
$$P(A \cap B) = P(B) P(A \mid B) = P(A) P(B \mid A)$$
By induction on $n$ events $A_1, A_2, \dots, A_n$ (assuming $P(A_1 \cap \dots \cap A_{n-1}) > 0$):
$$P(A_1 \cap A_2 \cap \dots \cap A_n) = P(A_1) P(A_2 \mid A_1) P(A_3 \mid A_1 \cap A_2) \cdots P(A_n \mid A_1 \cap \dots \cap A_{n-1})$$

### 3. Conditional Probability Satisfies All 3 Axioms
For a fixed conditioning event $B$ with $P(B) > 0$, the function $Q(A) = P(A \mid B)$ is a valid probability measure:
1. $Q(A) = \frac{P(A \cap B)}{P(B)} \ge 0$.
2. $Q(\Omega) = \frac{P(\Omega \cap B)}{P(B)} = \frac{P(B)}{P(B)} = 1$.
3. If $A_1, A_2$ are disjoint, $(A_1 \cap B)$ and $(A_2 \cap B)$ are disjoint, so $Q(A_1 \cup A_2) = Q(A_1) + Q(A_2)$.
**Why this matters**: Every theorem of probability works inside a conditioned world! For example:
- $P(A^c \mid B) = 1 - P(A \mid B)$ (Warning: $P(A \mid B^c) \ne 1 - P(A \mid B)$ in general!)
- $P(A \cup C \mid B) = P(A \mid B) + P(C \mid B) - P(A \cap C \mid B)$.

### 4. Common Mistakes
1. **Confusing $P(A \mid B)$ with $P(B \mid A)$** (Prosecutor's Fallacy): $P(\text{Positive} \mid \text{Disease}) = 0.99$ does NOT mean $P(\text{Disease} \mid \text{Positive}) = 0.99$.
2. **Assuming $P(A \mid B) + P(A \mid B^c) = 1$**: False! The complement applies to the *target* event ($P(A \mid B) + P(A^c \mid B) = 1$), not the *conditioning* event.
3. **Treating pairwise independence as mutual independence**.
4. **Forgetting conditional independence vs. marginal independence**: Two events can be conditionally independent given $C$ ($P(A \cap B \mid C) = P(A \mid C)P(B \mid C)$) while being marginally dependent ($P(A \cap B) \ne P(A)P(B)$), and vice versa!

---

## E. Worked Examples

### Example 1 (Beginner — Reduced Sample Space)
Two fair 6-sided dice are rolled. What is the probability that the sum is at least $9$, given that the first die shows $4$ or $5$?

**Solution**:
- Let $A = \{\text{sum} \ge 9\}$ and $B = \{\text{first die} \in \{4, 5\}\}$.
- $|B| = 2 \times 6 = 12$ outcomes: $(4,1)\dots(4,6)$ and $(5,1)\dots(5,6)$.
- Outcomes in $A \cap B$:
  - First die $= 4$: second die $\in \{5, 6\} \implies (4,5), (4,6)$ (2 outcomes).
  - First die $= 5$: second die $\in \{4, 5, 6\} \implies (5,4), (5,5), (5,6)$ (3 outcomes).
- $|A \cap B| = 2 + 3 = 5$.
- $P(A \mid B) = \frac{|A \cap B|}{|B|} = \frac{5}{12}$.

---

### Example 2 (Intermediate — Base-Rate Fallacy & Bayes' Theorem)
A rare disease affects $1\%$ of a population ($P(D) = 0.01$). A diagnostic test has $95\%$ sensitivity ($P(+ \mid D) = 0.95$) and a $5\%$ false positive rate ($P(+ \mid D^c) = 0.05$). If a randomly chosen person tests positive, what is the probability they actually have the disease?

**Solution**:
- **Step 1 (Total Probability for $P(+)$)**:
  $$P(+) = P(+ \mid D)P(D) + P(+ \mid D^c)P(D^c) = (0.95)(0.01) + (0.05)(0.99) = 0.0095 + 0.0495 = 0.059$$
- **Step 2 (Bayes' Theorem)**:
  $$P(D \mid +) = \frac{P(+ \mid D)P(D)}{P(+)} = \frac{0.0095}{0.059} = \frac{19}{118} \approx 0.1610 \text{ (only } 16.1\%\text{!)}$$
- **Intuition**: Out of 1000 people, 10 have the disease ($\approx 9.5$ test positive) and 990 do not ($\approx 49.5$ test positive). Most positives come from the huge healthy group!

---

### Example 3 (GATE-Level — Urn Problem with Combinatorics + Bayes)
There are 3 boxes, each containing 5 balls:
- Box 1: 3 Red, 2 Blue
- Box 2: 2 Red, 3 Blue
- Box 3: 4 Red, 1 Blue

A box is chosen uniformly at random ($P(B_i) = 1/3$), and **2 balls are drawn without replacement**. Both drawn balls are Red. What is the probability they came from Box 3?

**Solution**:
- Let $E = \{\text{both balls are Red}\}$.
- Compute likelihoods $P(E \mid B_i)$:
  - $P(E \mid B_1) = \frac{\binom{3}{2}}{\binom{5}{2}} = \frac{3}{10}$
  - $P(E \mid B_2) = \frac{\binom{2}{2}}{\binom{5}{2}} = \frac{1}{10}$
  - $P(E \mid B_3) = \frac{\binom{4}{2}}{\binom{5}{2}} = \frac{6}{10} = \frac{3}{5}$
- By Law of Total Probability:
  $$P(E) = \frac{1}{3}\left(\frac{3}{10} + \frac{1}{10} + \frac{6}{10}\right) = \frac{1}{3} \cdot \frac{10}{10} = \frac{1}{3}$$
- By Bayes' Theorem:
  $$P(B_3 \mid E) = \frac{P(E \mid B_3) P(B_3)}{P(E)} = \frac{\frac{6}{10} \cdot \frac{1}{3}}{\frac{1}{3}} = \frac{6}{10} = 0.6$$

---

### Example 4 (Tricky — Derangements & Inclusion-Exclusion)
Four distinct letters are placed randomly into four addressed envelopes (one per envelope). What is the probability that **at least one** letter goes into its correct envelope?

**Solution**:
- Let $E_i$ be the event that letter $i$ goes into envelope $i$. We want $P(E_1 \cup E_2 \cup E_3 \cup E_4)$.
- By Inclusion-Exclusion:
  $$|E_1 \cup E_2 \cup E_3 \cup E_4| = \binom{4}{1}3! - \binom{4}{2}2! + \binom{4}{3}1! - \binom{4}{4}0! = 4(6) - 6(2) + 4(1) - 1(1) = 24 - 12 + 4 - 1 = 15$$
- Total permutations $= 4! = 24$.
- Thus $P(\text{at least one match}) = \frac{15}{24} = \frac{5}{8} = 0.625$.
- *Alternative (Derangements)*: Number of derangements $D_4 = 4!\left(1 - \frac{1}{1!} + \frac{1}{2!} - \frac{1}{3!} + \frac{1}{4!}\right) = 9$. So $P(\text{at least one match}) = 1 - \frac{9}{24} = \frac{15}{24} = 0.625$.

---

## F. GATE Problem-Solving

### How Questions Are Framed in CS vs. DA
- **CS**: Set-identity bounds ($P(A \cup B)$, $P(A \cap B)$ bounds), conditional probability on trees/Markov-like transitions, uniform sample space counting (dice, balls, bitstrings), Bayes' theorem on 2–3 hypotheses.
- **DA**: Joint probability tables ($2 \times 2$ or $3 \times 3$), marginalization, checking independence from a table, sequential Bayes updating (2 tests), and combinatorics with restrictions (`DA-PS-001`).

### Recognition & Shortcut Patterns
1. **"At least one..."** $\implies$ Compute $1 - P(\text{none})$. Almost always faster than inclusion-exclusion.
2. **"Given that..., find the probability that..."** $\implies$ Identify the *cause/hypothesis* vs. *effect/observation*. If asking for $P(\text{Cause} \mid \text{Effect})$, use **Bayes' Theorem**.
3. **Symmetry in Sampling Without Replacement**: If a box has $r$ red and $b$ blue balls, the *marginal* probability that the $k$-th ball drawn without replacement is Red is still $\frac{r}{r+b}$ (same as the 1st ball!).
4. **Equal Priors Shortcut in Bayes**: If $P(B_1) = P(B_2) = \dots = P(B_n) = 1/n$, the priors cancel out:
   $$P(B_k \mid A) = \frac{P(A \mid B_k)}{\sum_{i=1}^n P(A \mid B_i)}$$

### Common Traps
- **Trap 1**: Assuming $P(A \cap B) = P(A)P(B)$ without verifying independence.
- **Trap 2**: Confusing "independent" with "mutually exclusive" in MSQs.
- **Trap 3**: In counting problems, double-counting identical items or forgetting whether order matters.

---

## G. Practice (`ORIGINAL PRACTICE`)

### Q1. [NAT — `DA-PS-001` Counting] *(ORIGINAL PRACTICE)*
In how many ways can 5 CS students and 4 DA students sit in a row such that **no two DA students sit adjacent to each other**?

<details>
<summary><b>Solution</b></summary>

- **Step 1**: Arrange the 5 CS students first in $5! = 120$ ways.
- **Step 2**: This creates $5 + 1 = 6$ gaps (including both ends): `_ C _ C _ C _ C _ C _`.
- **Step 3**: Choose 4 out of these 6 gaps for the 4 DA students in $\binom{6}{4} = 15$ ways, and arrange the 4 DA students in those chosen gaps in $4! = 24$ ways.
- **Total ways** $= 5! \times \binom{6}{4} \times 4! = 120 \times 15 \times 24 = \mathbf{43200}$.
- *Distractor note*: A common mistake is $5! \times 4!$ (forgetting to choose gaps) or $\binom{5}{4}$ (missing the end gaps).

</details>

---

### Q2. [MCQ — Axioms & Independence] *(ORIGINAL PRACTICE)*
Let $A$ and $B$ be two events in a sample space $\Omega$ such that $P(A) = 0.6$, $P(B) = 0.5$, and $P(A \mid B) = 0.4$. Which of the following is **TRUE**?
- (A) $A$ and $B$ are mutually exclusive.
- (B) $A$ and $B$ are independent.
- (C) $P(A \cup B) = 0.9$.
- (D) $P(B \mid A) = 0.5$.

<details>
<summary><b>Solution</b></summary>

- First compute $P(A \cap B) = P(A \mid B) P(B) = 0.4 \times 0.5 = 0.2$.
- **(A) Wrong**: $P(A \cap B) = 0.2 \ne 0$, so not mutually exclusive.
- **(B) Wrong**: $P(A)P(B) = 0.6 \times 0.5 = 0.3 \ne 0.2 = P(A \cap B)$, so not independent.
- **(C) Correct**: $P(A \cup B) = P(A) + P(B) - P(A \cap B) = 0.6 + 0.5 - 0.2 = \mathbf{0.9}$.
- **(D) Wrong**: $P(B \mid A) = \frac{P(A \cap B)}{P(A)} = \frac{0.2}{0.6} = \frac{1}{3} \ne 0.5$.
- **Answer**: **(C)**

</details>

---

### Q3. [MSQ — Properties of Probability & Independence] *(ORIGINAL PRACTICE)*
Let $A$ and $B$ be two events with $0 < P(A) < 1$ and $0 < P(B) < 1$. Which of the following statements is/are **ALWAYS TRUE**?
- (A) If $A$ and $B$ are independent, then $A^c$ and $B^c$ are independent.
- (B) If $P(A \mid B) > P(A)$, then $P(B \mid A) > P(B)$.
- (C) If $A$ and $B$ are mutually exclusive, then $A^c$ and $B^c$ are also mutually exclusive.
- (D) $P(A \mid B) + P(A \mid B^c) = 1$.

<details>
<summary><b>Solution</b></summary>

- **(A) TRUE**: $P(A^c \cap B^c) = 1 - P(A \cup B) = 1 - P(A) - P(B) + P(A)P(B) = (1 - P(A))(1 - P(B)) = P(A^c)P(B^c)$.
- **(B) TRUE**: $P(A \mid B) > P(A) \iff \frac{P(A \cap B)}{P(B)} > P(A) \iff P(A \cap B) > P(A)P(B) \iff \frac{P(A \cap B)}{P(A)} > P(B) \iff P(B \mid A) > P(B)$.
- **(C) FALSE**: Counterexample: Roll a die, $A=\{1\}$, $B=\{2\}$. Disjoint, yet $A^c \cap B^c = \{3,4,5,6\} \ne \emptyset$.
- **(D) FALSE**: $P(A \mid B) + P(A^c \mid B) = 1$, NOT $P(A \mid B) + P(A \mid B^c) = 1$ (e.g., if $A = \emptyset$, both are $0$, sum is $0 \ne 1$).
- **Answer**: **(A), (B)**

</details>

---

### Q4. [NAT — `DA-PS-002` Joint & Conditional Probability] *(ORIGINAL PRACTICE)*
Consider the joint probability table of two binary random variables $X, Y \in \{0, 1\}$:
| | $Y = 0$ | $Y = 1$ |
| :---: | :---: | :---: |
| **$X = 0$** | $0.2$ | $0.1$ |
| **$X = 1$** | $0.3$ | $0.4$ |

Compute $P(X = 1 \mid Y = 0)$.

<details>
<summary><b>Solution</b></summary>

- Marginal $P(Y = 0) = P(X=0, Y=0) + P(X=1, Y=0) = 0.2 + 0.3 = 0.5$.
- $P(X = 1 \mid Y = 0) = \frac{P(X=1, Y=0)}{P(Y=0)} = \frac{0.3}{0.5} = \mathbf{0.6}$.

</details>

---

### Q5. [NAT — Sequential Bayes' Updating] *(ORIGINAL PRACTICE)*
A server component fails with prior probability $P(F) = 0.02$. A diagnostic script runs **twice independently** (given the true state of the component). When the component has failed, the script flags an error with probability $0.9$; when the component is healthy, it falsely flags an error with probability $0.1$. If **both** runs flag an error, what is the posterior probability that the component has failed? (Round to 4 decimal places.)

<details>
<summary><b>Solution</b></summary>

- Let $E_1, E_2$ be the two error flags. By conditional independence:
  - $P(E_1 \cap E_2 \mid F) = 0.9 \times 0.9 = 0.81$.
  - $P(E_1 \cap E_2 \mid F^c) = 0.1 \times 0.1 = 0.01$.
- Total probability:
  $$P(E_1 \cap E_2) = (0.02)(0.81) + (0.98)(0.01) = 0.0162 + 0.0098 = 0.0260$$
- Posterior:
  $$P(F \mid E_1 \cap E_2) = \frac{0.0162}{0.0260} = \frac{81}{130} \approx \mathbf{0.6231}$$

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CS-2024-Q14` | CS 2024 | MCQ (1M) | Independence of Events in Random Permutations | `B` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q27` | CS 2024 | MSQ (1M) | Probability Axioms & Independence | `B;C` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2024-Q63` | CS 2024 | NAT (2M) | Conditional Probability Without Replacement | `0.370 to 0.380` | `PYQ_DATABASE/CS/CS_2024.md` |
| `CS-2025-Q32` | CS 2025 | NAT (1M) | Bayes' Theorem with Biased/Fake Coin | `0.49 to 0.51` | `PYQ_DATABASE/CS/CS_2025.md` |
| `CS-2026-Q11` | CS 2026 | MCQ (1M) | Polya's Urn Probability After Two Steps | `B` | `PYQ_DATABASE/CS/CS_2026.md` |
| `DA-2025-Q11` | DA 2025 | MCQ (1M) | Law of Total Expectation | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q31` | DA 2025 | NAT (1M) | Bayes Theorem with Multi-Box Ball Draws | `0.25 to 0.25` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q35` | DA 2025 | NAT (1M) | Naive Bayes Classifier Posterior Calculation | `0.39 to 0.41` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q45` | DA 2025 | MCQ (2M) | Complement Probability on Independent Dice Rolls | `C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q19` | DA 2026 | MCQ (1M) | Subset Product Parity Combinatorics | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q20` | DA 2026 | MCQ (1M) | Stars and Bars Positive Integer Solutions | `A` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q33` | DA 2026 | NAT (1M) | Counting Involutions (f(f(n)) = n) | `10 to 10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q34` | DA 2026 | NAT (1M) | Memoryless Property of Exponential Distribution | `0.34 to 0.36` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q57` | DA 2026 | NAT (2M) | Bayes Theorem in Medical Diagnostic Testing | `0.76 to 0.78` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q64` | DA 2026 | NAT (2M) | Joint Probability of Row & Column Sums in Bernoulli Matrix | `0.08 to 0.12` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula & Property Sheet
- **Permutations / Combinations**: $P(n,k) = \frac{n!}{(n-k)!}$, $\binom{n}{k} = \frac{n!}{k!(n-k)!}$, Stars & Bars ($x_i \ge 0$): $\binom{n+k-1}{k}$.
- **Kolmogorov Axioms**: $P(A) \ge 0$; $P(\Omega) = 1$; Disjoint countable union $\implies$ sum of probabilities.
- **Inclusion-Exclusion**: $P(A \cup B) = P(A) + P(B) - P(A \cap B)$.
- **Bonferroni**: $P(A \cap B) \ge P(A) + P(B) - 1$.
- **Conditional Probability**: $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ ($P(B) > 0$).
- **Independence**: $P(A \cap B) = P(A)P(B)$. Disjoint $+ P>0 \implies$ Dependent.
- **Marginalization**: $P(X=x) = \sum_y P(X=x, Y=y)$.
- **Total Probability**: $P(A) = \sum_i P(A \mid B_i) P(B_i)$ for partition $\{B_i\}$.
- **Bayes' Theorem**: $P(B_k \mid A) = \frac{P(A \mid B_k)P(B_k)}{\sum_i P(A \mid B_i)P(B_i)}$.

### Quick Recall Questions
1. *Can two events with positive probabilities be both mutually exclusive and independent?*
   **No.** $P(A \cap B) = 0 \ne P(A)P(B) > 0$.
2. *Does pairwise independence of 3 events imply mutual independence?*
   **No.** You also need $P(A \cap B \cap C) = P(A)P(B)P(C)$.
3. *In Bayes' theorem, what is the denominator $P(A)$ called?*
   **Evidence** (or marginal likelihood), computed via the Law of Total Probability.

---

## J. Mastery Test
**Time**: 15 Minutes | **Total Marks**: 8 | **Marking**: +1 for Q1–Q2, +2 for Q3–Q5 (No negative marking on NAT/MSQ; $-1/3$ on 1-mark MCQ, $-2/3$ on 2-mark MCQ).

1. **[1 Mark, NAT]** How many positive integer solutions ($x_i \ge 1$) exist for $x_1 + x_2 + x_3 + x_4 = 12$?
2. **[1 Mark, NAT]** Given $P(A) = 0.4$, $P(B) = 0.5$, and $P(A \mid B) = 0.6$, find $P(A \cup B)$.
3. **[2 Marks, NAT]** Three independent servers fail with probabilities $0.2$, $0.3$, and $0.5$. Find the probability that **at least one** server fails.
4. **[2 Marks, NAT]** Factory A produces $60\%$ of chips with a $2\%$ defect rate. Factory B produces $40\%$ of chips with a $5\%$ defect rate. A randomly chosen chip is defective. What is the probability it came from Factory B?
5. **[2 Marks, MSQ]** Which of the following is/are **TRUE** for any two events $A, B$?
   - (A) $P(A \cap B) \le \min(P(A), P(B))$
   - (B) $P(A \cup B) \ge \max(P(A), P(B))$
   - (C) If $P(A) = 0.7$ and $P(B) = 0.6$, then $P(A \cap B) \ge 0.3$
   - (D) $P(A \mid B) + P(A \mid B^c) = 1$ (assuming $0 < P(B) < 1$)

### Answer Key & Solutions
1. **165**: Positive solutions to $x_1 + x_2 + x_3 + x_4 = 12$ is $\binom{12-1}{4-1} = \binom{11}{3} = \frac{11 \times 10 \times 9}{6} = 165$.
2. **0.6**: $P(A \cap B) = P(A \mid B)P(B) = 0.6 \times 0.5 = 0.3$. Then $P(A \cup B) = 0.4 + 0.5 - 0.3 = 0.6$.
3. **0.72**: $P(\text{at least one}) = 1 - P(\text{none}) = 1 - (0.8)(0.7)(0.5) = 1 - 0.28 = 0.72$.
4. **0.625**: $P(B \mid \text{Def}) = \frac{0.4 \times 0.05}{0.6 \times 0.02 + 0.4 \times 0.05} = \frac{0.020}{0.012 + 0.020} = \frac{0.020}{0.032} = \frac{5}{8} = 0.625$.
5. **(A), (B), (C)**:
   - (A) True by monotonicity ($A \cap B \subseteq A$ and $A \cap B \subseteq B$).
   - (B) True by monotonicity ($A \subseteq A \cup B$ and $B \subseteq A \cup B$).
   - (C) True by Bonferroni: $P(A \cap B) \ge 0.7 + 0.6 - 1 = 0.3$.
   - (D) False (complement is on the first event, not the conditioning event).

**Mastery Criteria**: Score $\ge 6.5 / 8$ ($\ge 80\%$) without notes.

# Reasoning Under Uncertainty (AI)

- **Syllabus IDs**: `DA-AI-003`
- **Paper(s)**: DA (Data Science and Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> *"reasoning under uncertainty topics — conditional independence representation, exact inference through variable elimination, and approximate inference through sampling."*

### Unique Syllabus ID
- **`DA-AI-003`**: Bayesian Networks, Conditional Independence (d-Separation & Markov Blanket), Exact Inference (Variable Elimination) & Approximate Inference (Prior Sampling, Rejection Sampling, Likelihood Weighting, Gibbs Sampling)

### Prerequisites
- **`DA-PS-002`**: Probability & Statistics — Conditional Probability, Chain Rule, Bayes' Theorem, Law of Total Probability, Independence & Conditional Independence

### Related CS/DA Topics
- **`DA-AI-001` / `DA-AI-002`**: Classical Logic assumes deterministic, fully observable worlds. `DA-AI-003` generalizes logical reasoning to *probabilistic* reasoning when observations are partial or noisy.
- **`DA-ML-001` / `DA-ML-002`**: Naive Bayes and Probabilistic Graphical Models rely directly on the conditional independence and factorization principles introduced here.

---

## B. Fundamentals

### 1. Why Uncertainty?
Classical logic fails in real-world AI domains (medical diagnosis, autonomous driving, weather forecasting) because of:
1. **Partial Observability**: Sensors cannot measure every relevant variable.
2. **Nondeterminism**: Actions do not always have guaranteed outcomes.
3. **Laziness & Ignorance**: Listing every possible exception in a logical rule is infeasible.

Probability theory quantifies degrees of belief in $[0, 1]$. Given a set of random variables $X_1, \dots, X_n$, the **Full Joint Probability Distribution (JPD)** $P(X_1, \dots, X_n)$ completely specifies all probabilities—any query $P(Q \mid E = e)$ can be answered by summing out hidden variables.

#### The Curse of Dimensionality in the Full JPD
If there are $n$ binary random variables, the full JPD requires **$2^n - 1$** independent parameters!
- For $n = 30$ binary variables (a small medical diagnosis system), $2^{30} - 1 \approx 10^9$ parameters—impossible to store, estimate, or sum over.

### 2. Conditional Independence to the Rescue
Two variables $X$ and $Y$ are **conditionally independent** given $Z$, written $X \perp Y \mid Z$, iff:
$$P(X, Y \mid Z) = P(X \mid Z)\,P(Y \mid Z) \quad \Longleftrightarrow \quad P(X \mid Y, Z) = P(X \mid Z).$$
Instead of modeling every variable's interaction with every other variable, we only model **direct causal/probabilistic dependencies**.

### 3. Bayesian Networks (Belief Networks)
A **Bayesian Network (BN)** is a compact, graphical representation of a joint probability distribution consisting of:
1. A **Directed Acyclic Graph (DAG)** $G = (V, E)$ where each node $X_i \in V$ is a random variable and directed edges represent direct dependencies ("parents").
2. A **Conditional Probability Table (CPT)** for each node $X_i$: $P(X_i \mid \text{Parents}(X_i))$.

#### The Local Markov Property & Chain Rule of Bayesian Networks
By definition, in a Bayesian Network, **every node is conditionally independent of its non-descendants given its parents**:
$$X_i \perp \text{NonDescendants}(X_i) \mid \text{Parents}(X_i).$$
Applying the probability chain rule in a topological ordering $(X_1, \dots, X_n)$ (where parents always precede children) yields the **BN Factorization**:
$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^{n} P\big(X_i \mid \text{Parents}(X_i)\big).$$
If each node has at most $k$ parents (with binary variables), the total number of independent parameters drops from $O(2^n)$ to **$O(n \cdot 2^k)$** (linear in $n$!).

---

## C. Complete Conceptual Coverage

### Part I: Conditional Independence & d-Separation
Given a Bayesian Network DAG, how do we determine whether $X \perp Y \mid E$ (where $E$ is a set of observed evidence variables) holds for *all* CPTs consistent with the DAG? We use **d-separation** (directional separation).

#### The Three Canonical 3-Node Structures (Active vs. Blocked Trails)
Consider an undirected path (trail) between $X$ and $Y$ passing through $Z$:

1. **Causal Chain** ($X \to Z \to Y$ or $X \leftarrow Z \leftarrow Y$):
   - If $Z$ is **unobserved** ($Z \notin E$): Trail is **ACTIVE** ($X$ and $Y$ can influence each other).
   - If $Z$ is **observed** ($Z \in E$): Trail is **BLOCKED** ($X \perp Y \mid Z$).

2. **Common Cause / Fork** ($X \leftarrow Z \to Y$):
   - If $Z$ is **unobserved** ($Z \notin E$): Trail is **ACTIVE** (common cause induces correlation).
   - If $Z$ is **observed** ($Z \in E$): Trail is **BLOCKED** ($X \perp Y \mid Z$).

3. **Common Effect / Collider / V-Structure** ($X \to Z \leftarrow Y$):
   - **OPPOSITE behavior!**
   - If $Z$ **and all descendants of $Z$ are UNOBSERVED**: Trail is **BLOCKED** ($X \perp Y$). (Two independent causes are marginally independent).
   - If $Z$ **or ANY descendant of $Z$ is OBSERVED**: Trail is **ACTIVE**! This phenomenon is called **Explaining Away** (observing a common effect couples its causes: if the lawn is wet and it didn't rain, the sprinkler becomes *more* likely).

#### General d-Separation Rule
$X$ and $Y$ are **d-separated** by evidence set $E$ (written $\text{d-sep}(X, Y \mid E)$) iff **EVERY** undirected path between $X$ and $Y$ is **blocked** by $E$.
- A path is **blocked** if it contains *at least one* triple $(A - Z - B)$ that is blocked:
  - Non-collider ($A \to Z \to B$, $A \leftarrow Z \leftarrow B$, or $A \leftarrow Z \to B$) with $Z \in E$; **OR**
  - Collider ($A \to Z \leftarrow B$) with $Z \notin E$ **and** no descendant of $Z$ is in $E$.
- If **even one** path is active (unblocked), $X$ and $Y$ are **not** d-separated (they can be dependent).

#### Markov Blanket
The **Markov Blanket** $\text{MB}(X)$ of a node $X$ is the minimal set of nodes that d-separates $X$ from **all other nodes** in the network:
$$\text{MB}(X) = \text{Parents}(X) \;\cup\; \text{Children}(X) \;\cup\; \text{Parents}\big(\text{Children}(X)\big) \setminus \{X\}$$
(i.e., **Parents + Children + Co-parents of Children**).
> [!IMPORTANT]
> **Why Co-parents?** Because a child $C$ with $X \to C \leftarrow Y$ is a collider! Conditioning on $C$ opens the trail between $X$ and its co-parent $Y$, so $Y$ must be included in $\text{MB}(X)$ to block it again.

---

### Part II: Exact Inference via Variable Elimination (VE)

#### Why Enumeration is Slow
To compute $P(Q \mid E = e) = \alpha \sum_{h} P(Q, h, E = e)$ by naive enumeration, we sum over all assignments of hidden variables $H$, recomputing inner products repeatedly ($O(2^{|H|})$).

#### Variable Elimination (VE)
VE avoids repeated work using **dynamic programming** (pushing sums inward over products):
- A **Factor** $f(X_1, \dots, X_k)$ is a multidimensional table mapping each assignment of its scope variables to a non-negative real number (not necessarily normalized to sum to 1).

**Three Core Factor Operations**:
1. **Restrict (Reduce)**: Fix evidence variable $E = e$ in factor $f(E, \dots)$ by keeping only rows where $E = e$, removing $E$ from the factor's scope.
2. **Pointwise Product ($\times$)**: Combine two factors $f_1(A, B)$ and $f_2(B, C)$ into $f_3(A, B, C) = f_1(A, B) \cdot f_2(B, C)$ for every matching assignment of shared variable(s) $B$.
3. **Sum-Out (Marginalize, $\sum$)**: Eliminate a variable $X$ from factor $f(X, Y)$ to get $f'(Y) = \sum_{x} f(X=x, Y)$.

**VE Algorithm**:
1. Convert every CPT $P(X_i \mid \text{Parents}(X_i))$ into an initial factor, and **restrict** all factors using evidence $E = e$.
2. Choose an **elimination ordering** for the hidden variables $H_1, H_2, \dots, H_m$ (Tip: any **barren** leaf node—not in $Q$ or $E$ and with no descendants in $Q$ or $E$—sums to 1 and can be dropped immediately!).
3. For each hidden variable $H_j$:
   - Collect all factors whose scope contains $H_j$.
   - Multiply them together via **pointwise product** into a single factor.
   - **Sum out** $H_j$ to produce a new, smaller factor (and put it back into the factor pool).
4. Multiply all remaining factors (which only involve $Q$) and **normalize** so the entries sum to $1$.

**Complexity**: Exponential in the **induced treewidth** (the size of the largest factor created during elimination). Choosing a good elimination ordering (e.g., min-degree / min-fill heuristic) drastically reduces factor sizes, though finding the optimal ordering is NP-hard, and exact inference in general BNs is **`#P`-hard**.

---

### Part III: Approximate Inference via Sampling (Monte Carlo)
When exact inference is intractable, we draw $N$ random samples from the network to approximate $P(Q \mid E = e)$.

#### 1. Prior Sampling (Forward Sampling)
- Sample each variable $X_1, \dots, X_n$ in **topological order** from $P(X_i \mid \text{parents}(X_i) = \text{already sampled values})$.
- Generates unweighted samples from the true joint $P(X_1, \dots, X_n)$.
- **Limitation**: Cannot directly condition on evidence $E = e$.

#### 2. Rejection Sampling
- Generate $N$ prior samples.
- **Reject (discard)** any sample where $E \neq e$.
- Estimate: $\hat{P}(Q = q \mid E = e) = \frac{\text{count}(Q = q, E = e)}{\text{count}(E = e)}$.
- **Pros**: Unbiased and consistent ($N \to \infty$ gives exact posterior).
- **Cons**: **Catastrophically slow when $P(E = e)$ is small** (e.g., if $P(e) = 0.001$, 99.9% of samples are thrown away!).

#### 3. Likelihood Weighting (LW)
- **Fix** all evidence variables $E_j \in E$ to their observed values $e_j$ (never reject!).
- Initialize weight $w = 1$.
- Iterate through variables in **topological order**:
  - If $X_i \notin E$ (non-evidence): sample $x_i \sim P(X_i \mid \text{parents}(X_i))$.
  - If $X_i \in E$ (evidence): do *not* sample; set $X_i = e_i$ and update weight:
    $$w \leftarrow w \times P(X_i = e_i \mid \text{parents}(X_i)).$$
- Estimate:
  $$\hat{P}(Q = q \mid E = e) = \frac{\sum_{i:\, Q^{(i)} = q} w^{(i)}}{\sum_{i=1}^N w^{(i)}}.$$
- **Pros**: Uses **every** sample (0% rejection). Consistent as $N \to \infty$.
- **Cons**: Performance degrades if evidence is near the **leaves** (downstream of many variables), because non-evidence ancestors are sampled ignoring the evidence, causing most weights $w^{(i)}$ to be near zero (high variance / low effective sample size).

#### 4. Gibbs Sampling (Markov Chain Monte Carlo / MCMC)
- **Initialization**: Fix $E = e$, and initialize all non-evidence variables $Z = (Z_1, \dots, Z_k)$ randomly.
- **Iteration**: Repeatedly pick a non-evidence variable $Z_i$ (cyclically or randomly) and **resample** its value conditioned on the current values of all other variables—which simplifies to its **Markov Blanket**!
  $$z_i^{\text{new}} \sim P\big(Z_i \mid \text{MB}(Z_i)\big) = \alpha\, P\big(Z_i \mid \text{Parents}(Z_i)\big) \prod_{C \in \text{Children}(Z_i)} P\big(C \mid \text{Parents}(C)\big).$$
- **Burn-in & Estimation**: Discard initial *burn-in* samples until the Markov chain converges to its stationary distribution $P(Z \mid E = e)$, then count frequencies of $Q = q$.
- **Pros**: Handles evidence at **both roots and leaves** seamlessly!
- **Cons**: Samples are **correlated** (not i.i.d.), and mixing can be slow if CPTs are near-deterministic (0/1).

---

## D. Mathematical Treatment

### 1. Proof: Markov Blanket Conditional Independence
We want to prove $P(X \mid \text{All other nodes}) = P(X \mid \text{MB}(X))$.
By definition of conditional probability and the BN factorization:
$$P(X \mid X_{-X}) = \frac{P(X, X_{-X})}{\sum_{x'} P(X=x', X_{-X})} = \frac{\prod_{i=1}^n P(X_i \mid \text{Pa}(X_i))}{\sum_{x'} \prod_{i=1}^n P(X_i \mid \text{Pa}(X_i))\big|_{X=x'}}.$$
Any factor $P(X_i \mid \text{Pa}(X_i))$ that does **not** contain $X$ (neither as $X_i$ nor in $\text{Pa}(X_i)$) is constant with respect to $x'$ and **cancels out** from numerator and denominator!
The only factors that remain are:
1. $P(X \mid \text{Pa}(X))$, and
2. $P(C \mid \text{Pa}(C))$ for every child $C \in \text{Children}(X)$.
These factors depend *only* on $X$, $\text{Pa}(X)$, $\text{Children}(X)$, and $\text{Pa}(\text{Children}(X)) \setminus \{X\} = \text{MB}(X)$. Thus:
$$P(X \mid X_{-X}) = \alpha\, P(X \mid \text{Pa}(X)) \prod_{C \in \text{Children}(X)} P(C \mid \text{Pa}(C)) = P(X \mid \text{MB}(X)). \quad \blacksquare$$
*(This exact formula is what Gibbs sampling uses at every step!)*

### 2. Proof: Likelihood Weighting is Consistent (Unbiased Weighting)
In Likelihood Weighting, non-evidence variables $Z$ are sampled given their parents (which may include fixed evidence $E = e$). Thus the sampling distribution of $Z$ is:
$$S_{\text{LW}}(z) = \prod_{Z_i \in Z} P\big(z_i \mid \text{Pa}(Z_i)\big),$$
and the assigned weight is:
$$w(z, e) = \prod_{E_j \in E} P\big(e_j \mid \text{Pa}(E_j)\big).$$
Multiplying them together recovers the exact true joint probability:
$$S_{\text{LW}}(z) \cdot w(z, e) = \prod_{Z_i \in Z} P(z_i \mid \text{Pa}(Z_i)) \prod_{E_j \in E} P(e_j \mid \text{Pa}(E_j)) = P(z, e).$$
Therefore, by the Law of Large Numbers, $\frac{1}{N}\sum_{i: Q^{(i)}=q} w^{(i)} \xrightarrow{N\to\infty} \mathbb{E}_{S_{\text{LW}}}[\mathbf{1}_{Q=q}\, w(Z,e)] = P(Q=q, e)$, and dividing by $\frac{1}{N}\sum_i w^{(i)} \to P(e)$ converges to $\frac{P(Q=q, e)}{P(e)} = P(Q=q \mid e)$. $\blacksquare$

### 3. Common Mistakes to Avoid
1. **Reversing the Collider Rule**: Thinking $A \to B \leftarrow C$ is blocked when $B$ is observed (WRONG: observing $B$ or its descendant **opens** the collider!).
2. **Forgetting Co-Parents in Markov Blanket**: Writing $\text{MB}(X) = \text{Pa}(X) \cup \text{Ch}(X)$ without $\text{Pa}(\text{Ch}(X))$.
3. **Using Marginal Prior $P(E)$ in Likelihood Weighting**: The weight multiplies $P(E_j = e_j \mid \text{Parents}(E_j))$, *not* $P(E_j = e_j)$.
4. **Forgetting to Normalize**: Variable Elimination and Likelihood Weighting produce *unnormalized* joint scores $P(Q, e)$; you must divide by $\sum_q P(Q=q, e)$ to get $P(Q \mid e)$.

---

## E. Worked Examples

### Example 1 (Beginner): Parameter Counting & Joint Probability
Consider a 4-node binary BN: $R \to S$, $R \to W$, $S \to W$, $W \to L$ (*Rain, Sprinkler, WetGrass, Slippery*).
- **Full JPD parameters**: $2^4 - 1 = \mathbf{15}$.
- **BN parameters**:
  - $P(R)$: $1$ parameter ($R$ has $0$ parents: $2^0 = 1$).
  - $P(S \mid R)$: $2$ parameters ($1$ parent: $2^1 = 2$).
  - $P(W \mid R, S)$: $4$ parameters ($2$ parents: $2^2 = 4$).
  - $P(L \mid W)$: $2$ parameters ($1$ parent: $2^1 = 2$).
  - **Total**: $1 + 2 + 4 + 2 = \mathbf{9}$ parameters.

---

### Example 2 (Intermediate): d-Separation & Markov Blanket
Using the same DAG ($R \to S$, $R \to W$, $S \to W$, $W \to L$):
1. **Is $R \perp S \mid \emptyset$?** No (direct edge $R \to S$).
2. **Is $S \perp L \mid W$?**
   - Trails from $S$ to $L$: (a) $S \to W \to L$ (chain, blocked by $W \in E$); (b) $S \leftarrow R \to W \to L$ (chain at $W$, blocked by $W \in E$).
   - **Yes, $S \perp L \mid W$!**
3. **Is $R \perp S \mid L$?**
   - Direct edge $R \to S$ is always active. (Also $R \to W \leftarrow S$ is a collider at $W$, and its descendant $L$ is observed, so that trail is *also* active!). **No.**
4. **What is $\text{MB}(S)$?**
   - Parents($S$) = $\{R\}$, Children($S$) = $\{W\}$, Co-parents of $W$ = $\{R\}$.
   - $\text{MB}(S) = \{R, W\}$.
5. **What is $\text{MB}(R)$?**
   - Parents($R$) = $\emptyset$, Children($R$) = $\{S, W\}$, Co-parents of $W$ = $\{S\}$.
   - $\text{MB}(R) = \{S, W\}$.

---

### Example 3 (GATE-Level): Exact Inference via Variable Elimination
Using the BN from Example 1 with CPTs:
- $P(R=T) = 0.2$
- $P(S=T \mid R=T) = 0.01$, $\; P(S=T \mid R=F) = 0.40$
- $P(W=T \mid R, S)$: $(T,T)\to 0.99$, $(T,F)\to 0.80$, $(F,T)\to 0.90$, $(F,F)\to 0.00$
- $P(L=T \mid W=T) = 0.70$, $\; P(L=T \mid W=F) = 0.05$

**Query**: Compute $P(R = T \mid W = T)$ using Variable Elimination.

**Step 1: Initial Factors (restricted to $W = T$)**:
- $f_R(R) = [0.2,\; 0.8]$ (for $R=T, F$)
- $f_S(R, S) = P(S \mid R)$
- $f_W(R, S) = P(W=T \mid R, S)$
- $f_L(W=T, L) = P(L \mid W=T)$

**Step 2: Eliminate $L$ (Barren Node)**:
- $\sum_l f_L(W=T, l) = 0.70 + 0.30 = 1$. Factor $f_L$ disappears!

**Step 3: Eliminate $S$**:
Multiply $f_3(R, S) = f_S(R, S) \times f_W(R, S)$:
- $(R=T, S=T): 0.01 \times 0.99 = 0.0099$
- $(R=T, S=F): 0.99 \times 0.80 = 0.7920$
- $(R=F, S=T): 0.40 \times 0.90 = 0.3600$
- $(R=F, S=F): 0.60 \times 0.00 = 0.0000$

Sum out $S$ to get $f_4(R)$:
- $f_4(R=T) = 0.0099 + 0.7920 = 0.8019$
- $f_4(R=F) = 0.3600 + 0.0000 = 0.3600$

**Step 4: Multiply Remaining Factors & Normalize**:
$f_5(R) = f_R(R) \times f_4(R)$:
- $f_5(R=T) = 0.2 \times 0.8019 = 0.16038$
- $f_5(R=F) = 0.8 \times 0.3600 = 0.28800$

Normalizing constant $Z = P(W=T) = 0.16038 + 0.28800 = 0.44838$:
$$P(R = T \mid W = T) = \frac{0.16038}{0.44838} \approx \mathbf{0.3577}.$$

---

### Example 4 (GATE-Level): Likelihood Weighting Trace
Consider the Sprinkler network $C \to S$, $C \to R$, $S \to W$, $R \to W$ (*Cloudy, Sprinkler, Rain, WetGrass*) with:
- $P(C=T)=0.5$
- $P(S=T \mid C=T)=0.1$, $P(S=T \mid C=F)=0.5$
- $P(W=T \mid S=T, R=T)=0.99$, $P(W=T \mid S=T, R=F)=0.90$

Evidence is **$S=T, W=T$**. Suppose Likelihood Weighting generates 4 samples for $(C, R)$:
1. $(C=F, R=F)$: $w_1 = P(S=T \mid C=F) \cdot P(W=T \mid S=T, R=F) = 0.5 \times 0.90 = \mathbf{0.450}$
2. $(C=T, R=T)$: $w_2 = P(S=T \mid C=T) \cdot P(W=T \mid S=T, R=T) = 0.1 \times 0.99 = \mathbf{0.099}$
3. $(C=F, R=T)$: $w_3 = P(S=T \mid C=F) \cdot P(W=T \mid S=T, R=T) = 0.5 \times 0.99 = \mathbf{0.495}$
4. $(C=F, R=F)$: $w_4 = 0.5 \times 0.90 = \mathbf{0.450}$

Estimate $\hat{P}(R=T \mid S=T, W=T)$:
$$\hat{P}(R=T \mid S=T, W=T) = \frac{w_2 + w_3}{w_1 + w_2 + w_3 + w_4} = \frac{0.099 + 0.495}{1.494} = \frac{0.594}{1.494} \approx \mathbf{0.3976}.$$

---

### Example 5 (Tricky): Gibbs Sampling Transition Probability
In Example 1's BN ($R \to S, R \to W, S \to W, W \to L$), suppose evidence is $R=T, L=T$, and current state of hidden variables is $S=F$. We want to resample $W$ in Gibbs sampling:
$$P(W \mid \text{MB}(W)) = P(W \mid R=T, S=F, L=T) \propto P(W \mid R=T, S=F) \cdot P(L=T \mid W).$$
- For $W = T$: $0.80 \times 0.70 = 0.5600$.
- For $W = F$: $0.20 \times 0.05 = 0.0100$.
- Normalizing: $P(W = T \mid R=T, S=F, L=T) = \frac{0.56}{0.56 + 0.01} = \frac{0.56}{0.57} \approx \mathbf{0.9825}$.

---

## F. GATE Problem-Solving

### Common Question Patterns in GATE DA
1. **d-Separation & Conditional Independence (1 or 2 marks)**: Given a 5–7 node DAG, identify which independence statements $X \perp Y \mid E$ hold (watch for colliders and observed descendants!).
2. **Parameter Counting (1 mark)**: Minimum number of independent probabilities needed to specify a BN vs. full JPD.
3. **Variable Elimination (2 marks)**: Compute an exact posterior $P(Q \mid E=e)$ or determine the **largest factor size** under a given elimination ordering.
4. **Sampling Methods (1–2 marks)**: Compute Likelihood Weighting sample weights $w^{(i)}$, or compare Rejection vs. LW vs. Gibbs on bias, consistency, and evidence sensitivity.

### Time-Saving Shortcuts
- **Barren Node Elimination**: Before doing *any* math in Variable Elimination, delete all leaf nodes that are neither query nor evidence (recursively). They always sum to 1!
- **d-Separation Shortcut**: Check the **shortest** trails first; if you find *one* active trail, immediately conclude **NOT d-separated** without checking the rest.

---

## G. Practice (ORIGINAL PRACTICE)

### Q1. [ORIGINAL PRACTICE — MSQ, 2 Marks]
Consider the Bayesian Network with edges $A \to C$, $B \to C$, $C \to D$, $C \to E$. Which of the following conditional independence statements are **TRUE**?
- (A) $A \perp B \mid \emptyset$
- (B) $A \perp B \mid D$
- (C) $D \perp E \mid C$
- (D) $A \perp D \mid C$

<details>
<summary>Solution</summary>

**Answer: (A), (C), (D)**
- **(A) TRUE**: The only trail $A \to C \leftarrow B$ has collider $C$, which is unobserved (along with its descendants $D, E$). Thus the trail is blocked.
- **(B) FALSE**: $D$ is a descendant of collider $C$. Observing $D$ **activates** the trail $A \to C \leftarrow B$ (explaining away!).
- **(C) TRUE**: $D \leftarrow C \to E$ is a fork; observing $C$ blocks it.
- **(D) TRUE**: $A \to C \to D$ is a causal chain; observing $C$ blocks it.

</details>

---

### Q2. [ORIGINAL PRACTICE — NAT, 1 Mark]
A Bayesian Network has 5 **ternary** (3-valued) random variables $X_1, X_2, X_3, X_4, X_5$ with edges $X_1 \to X_3$, $X_2 \to X_3$, $X_3 \to X_4$, $X_3 \to X_5$. How many **independent parameters** are required to specify this Bayesian Network?

<details>
<summary>Solution</summary>

**Answer: 34**
For ternary variables, each CPT row sums to 1, so each parent configuration requires $3 - 1 = 2$ independent parameters:
- $X_1$ (0 parents): $3^0 \times 2 = 2$
- $X_2$ (0 parents): $3^0 \times 2 = 2$
- $X_3$ (2 parents): $3^2 \times 2 = 18$
- $X_4$ (1 parent): $3^1 \times 2 = 6$
- $X_5$ (1 parent): $3^1 \times 2 = 6$
Total = $2 + 2 + 18 + 6 + 6 = \mathbf{34}$ (vs. $3^5 - 1 = 242$ for the full JPD!).

</details>

---

### Q3. [ORIGINAL PRACTICE — MCQ, 1 Mark]
In **Likelihood Weighting** for a Bayesian Network, which statement is **FALSE**?
- (A) Evidence variables are fixed to their observed values and are never sampled.
- (B) Non-evidence variables are sampled in topological order conditioned on their parents.
- (C) Each sample is weighted by the product of $P(E_j = e_j \mid \text{Parents}(E_j))$ over all evidence variables $E_j$.
- (D) Likelihood Weighting performs equally well regardless of whether evidence variables are at the roots or at the leaves of the DAG.

<details>
<summary>Solution & Distractor Analysis</summary>

**Answer: (D)**
- **(D) is FALSE**: When evidence is at the **leaves**, non-evidence ancestors are sampled without seeing the evidence, so many samples have tiny weights and variance is high.
- **(A), (B), (C)** are all true by definition of Likelihood Weighting.

</details>

---

### Q4. [ORIGINAL PRACTICE — NAT, 2 Marks]
Consider the 3-node BN $A \to B \to C$ with binary variables:
- $P(A=T) = 0.4$
- $P(B=T \mid A=T) = 0.8$, $\; P(B=T \mid A=F) = 0.1$
- $P(C=T \mid B=T) = 0.5$, $\; P(C=T \mid B=F) = 0.2$
Compute $P(A = T \mid C = T)$ (round to 2 decimal places).

<details>
<summary>Solution</summary>

**Answer: 0.56** (exact: $88/157 \approx 0.5605$)
Eliminate $B$:
- $f(A=T) = P(B=T|A=T)P(C=T|B=T) + P(B=F|A=T)P(C=T|B=F) = 0.8(0.5) + 0.2(0.2) = 0.44$.
- $f(A=F) = 0.1(0.5) + 0.9(0.2) = 0.05 + 0.18 = 0.23$.
Multiply by $P(A)$:
- $P(A=T, C=T) = 0.4 \times 0.44 = 0.176$.
- $P(A=F, C=T) = 0.6 \times 0.23 = 0.138$.
Normalize:
$$P(A=T \mid C=T) = \frac{0.176}{0.176 + 0.138} = \frac{0.176}{0.314} = \frac{88}{157} \approx \mathbf{0.5605}.$$

</details>

---

### Q5. [ORIGINAL PRACTICE — MCQ, 2 Marks]
In a Bayesian Network $X_1 \to X_3$, $X_2 \to X_3$, $X_3 \to X_4$, $X_5 \to X_4$, $X_4 \to X_6$, what is the **Markov Blanket** of $X_3$?
- (A) $\{X_1, X_2, X_4\}$
- (B) $\{X_1, X_2, X_4, X_5\}$
- (C) $\{X_1, X_2, X_4, X_6\}$
- (D) $\{X_1, X_2, X_4, X_5, X_6\}$

<details>
<summary>Solution</summary>

**Answer: (B)**
- Parents($X_3$) = $\{X_1, X_2\}$
- Children($X_3$) = $\{X_4\}$
- Co-parents of $X_4$ = $\{X_5\}$
Total: $\{X_1, X_2, X_4, X_5\}$. ($X_6$ is a grandchild, not in $\text{MB}(X_3)$).

</details>

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q26` | DA 2025 | MSQ (1M) | Exact vs Approximate Inference in Bayesian Networks | `C;D` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |

## I. Final Revision

### d-Separation Quick Reference
| Structure | Unobserved $Z$ | Observed $Z$ (or desc. of $Z$) |
|---|---|---|
| **Chain** ($A \to Z \to B$) | Active | **Blocked** |
| **Fork** ($A \leftarrow Z \to B$) | Active | **Blocked** |
| **Collider** ($A \to Z \leftarrow B$) | **Blocked** | **Active** (Explaining away!) |

### Sampling Methods Comparison
| Method | Handles Evidence? | Weight | Weakness |
|---|---|---|---|
| **Prior** | No | $1$ | Cannot condition on $E$ |
| **Rejection** | Yes (discards $E \neq e$) | $1$ | Fails when $P(e)$ is tiny |
| **Likelihood Weighting** | Yes (fixes $E = e$) | $\prod P(e_j \mid \text{Pa}(E_j))$ | High variance when $E$ is at leaves |
| **Gibbs (MCMC)** | Yes (fixes $E = e$) | $1$ (after burn-in) | Correlated samples; slow mixing if CPTs near $0/1$ |

### Key Formulas
- **BN Factorization**: $P(X_1, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$
- **Markov Blanket**: $\text{MB}(X) = \text{Pa}(X) \cup \text{Ch}(X) \cup \text{Pa}(\text{Ch}(X)) \setminus \{X\}$
- **Gibbs Update**: $P(Z_i \mid \text{MB}(Z_i)) \propto P(Z_i \mid \text{Pa}(Z_i)) \prod_{C \in \text{Ch}(Z_i)} P(C \mid \text{Pa}(C))$

---

## J. Mastery Test
**Instructions**: 5 questions | 10 Marks total | Time: 18 minutes | Negative marking: $-1/3$ for 1-mark MCQ, $-2/3$ for 2-mark MCQ, $0$ for MSQ/NAT.
**Mastery Criteria**: Score $\ge 8 / 10$ without notes.

1. **[1 Mark — MCQ]** In a Bayesian Network, a node $X$ is **always** conditionally independent of its non-descendants given:
   - (A) Its children
   - (B) Its parents
   - (C) Its ancestors
   - (D) The empty set

2. **[2 Marks — NAT]** A Bayesian Network has 6 binary variables $A, B, C, D, E, F$ with edges $A \to C, B \to C, C \to D, D \to E, D \to F$. How many independent parameters are needed to specify this BN?

3. **[2 Marks — MCQ]** Which sampling method requires computing $P(Z_i \mid \text{MB}(Z_i))$ at each step?
   - (A) Prior Sampling
   - (B) Rejection Sampling
   - (C) Likelihood Weighting
   - (D) Gibbs Sampling

4. **[2 Marks — NAT]** In Likelihood Weighting on $A \to B \to C$ with $P(A=T)=0.5$, $P(B=T|A=T)=0.8$, $P(B=T|A=F)=0.2$, $P(C=T|B=T)=0.9$, $P(C=T|B=F)=0.1$: if evidence is $A=T, C=T$ and we draw sample $B=F$, what is the **weight** $w$ of this sample?

5. **[3 Marks — MSQ]** Which of the following statements about Variable Elimination (VE) are TRUE?
   - (A) VE is an exact inference algorithm.
   - (B) Different elimination orderings always produce the same final posterior distribution $P(Q \mid E=e)$.
   - (C) Different elimination orderings always have the same time and space complexity.
   - (D) Leaf nodes that are neither query nor evidence variables can be eliminated immediately without affecting the result.

---

### Mastery Test Answer Key & Solutions
1. **Answer: (B)**. This is the defining **Local Markov Property** of a Bayesian Network.
2. **Answer: 12**.
   - $A$ (0 parents): $1$, $B$ (0 parents): $1$, $C$ (2 parents): $4$, $D$ (1 parent): $2$, $E$ (1 parent): $2$, $F$ (1 parent): $2$.
   - Total independent parameters $= 1 + 1 + 4 + 2 + 2 + 2 = \mathbf{12}$.
3. **Answer: (D)**. Gibbs sampling resamples one non-evidence variable at a time conditioned on its Markov Blanket.
4. **Answer: 0.05**.
   - Evidence variables are $A=T$ and $C=T$. Non-evidence variable $B$ was sampled as $F$.
   - $w = P(A=T) \times P(C=T \mid B=F) = 0.5 \times 0.1 = \mathbf{0.05}$.
5. **Answer: (A), (B), (D)**. (C) is false because elimination ordering strongly affects the largest intermediate factor size (induced treewidth).

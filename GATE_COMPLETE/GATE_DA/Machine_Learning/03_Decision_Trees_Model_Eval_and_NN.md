# Module 03: Decision Trees, Model Evaluation, Bias-Variance Trade-off, and Neural Networks

## Header Metadata
- **Syllabus IDs**: `DA-ML-005`, `DA-ML-006`, `DA-ML-007`
- **Paper(s)**: DA (Data Science and Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-015` (Bishop, *Pattern Recognition and Machine Learning*), `SRC-017` (IITM BS / NPTEL Probability & Statistics), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **6. Machine Learning — Supervised Learning:** decision trees, bias-variance trade-off, cross-validation methods such as leave-one-out (LOO) cross-validation, k-folds cross-validation, multi-layer perceptron, feed-forward neural network;

### Unique Syllabus IDs
- **`DA-ML-005`**: Decision Trees (ID3, Gini, Entropy, Information Gain, Pruning)
- **`DA-ML-006`**: Bias-Variance Trade-off, Cross-Validation (LOO, $k$-Fold) & Evaluation Metrics
- **`DA-ML-007`**: Multi-Layer Perceptron (MLP), Activations & Backpropagation

### Prerequisites
- `DA-PS-001` — Probability Foundations, Expectation, Variance
- `DA-CO-003` — Multivariable Calculus, Chain Rule, Gradients
- `DA-ML-001`, `DA-ML-002` — Linear and Logistic Regression (for loss functions, regularization, and gradient descent)

### Related CS/DA Topics
- **CS vs DA Distinction**: Exclusive to **GATE DA**. Decision Trees use tree data structures (familiar from CS), but here the focus is on statistical impurity criteria, greedy splitting, and generalization. Neural networks extend logistic regression via compositions of affine maps and non-linear activations.

---

## B. Fundamentals

### 1. Intuition Behind Decision Trees
Think of the game "20 Questions": you ask a sequence of yes/no questions (*"Is it alive?"*, *"Does it have four legs?"*) to narrow down possibilities as quickly as possible.
A **Decision Tree** partitions the feature space $\mathbb{R}^d$ into axis-aligned hyper-rectangles using greedy, recursive binary (or multi-way) splits:
- **Root Node**: Contains the entire training dataset.
- **Internal Nodes**: Test a single feature $x_j$ (e.g., $x_j \le t$ or $x_j = \text{category}$).
- **Branches**: Outcomes of the test.
- **Leaf Nodes**: Assign the final prediction (majority class for classification; mean target $\bar{y}$ for regression).

**Why greedy?** Finding the globally optimal decision tree of minimal depth/error is **NP-complete**. Instead, algorithms like ID3, C4.5, and CART greedily pick the single best split at each node that reduces **impurity** the most.

### 2. Intuition Behind Bias-Variance Trade-off & Cross-Validation
Why can't we evaluate a model on the same data it was trained on? Because a model can memorize training noise!
Imagine throwing darts at a bullseye:
- **Bias**: How far your *average* dart lands from the bullseye (systematic error from an overly simple model, e.g., fitting a straight line to a parabola $\implies$ **underfitting**).
- **Variance**: How spread out your darts are from each other across different training sets (sensitivity to training noise from an overly complex model, e.g., a degree-15 polynomial $\implies$ **overfitting**).

```
Total Error
  ▲
  │ \                         / Test Error
  │  \      Optimal          /
  │   \    Complexity       /
  │    \       |           /
  │     `──────*──────────'
  │   High Bias │ High Variance
  │  (Underfit) │ (Overfit)
  └─────────────┴──────────────► Model Complexity
```
To estimate test error reliably without touching the final test set, we use **Cross-Validation** (splitting training data into $k$ folds, training on $k-1$, validating on $1$).

### 3. Intuition Behind Multi-Layer Perceptrons (MLP)
A single **Perceptron** computes $\hat{y} = \mathbb{I}(w^T x + b \ge 0)$—a single linear hyperplane. As Minsky and Papert famously showed, a single perceptron **cannot solve XOR** because $(0,0), (1,1)$ vs $(0,1), (1,0)$ are not linearly separable!
How do we solve XOR and arbitrary non-linear functions?
1. Stack multiple linear layers: $h = g(W^{(1)} x + b^{(1)})$, $\hat{y} = \sigma(W^{(2)} h + b^{(2)})$.
2. **Crucial**: We MUST insert a **non-linear activation function** $g(\cdot)$ (like ReLU, Sigmoid, or Tanh) between layers! Without non-linearity, $W^{(2)}(W^{(1)} x) = (W^{(2)} W^{(1)}) x$ collapses back into a single linear layer!

---

## C. Complete Conceptual Coverage

### 1. Decision Trees (`DA-ML-005`)
#### Impurity Measures for a Node $S$ with Class Proportions $p_1, \dots, p_K$
1. **Entropy** (used by ID3 / C4.5):
   $$H(S) = -\sum_{k=1}^K p_k \log_2 p_k \quad (\text{with } 0 \log_2 0 := 0)$$
   - Range: $[0, \log_2 K]$. For binary ($K=2$), $H(S) \in [0, 1]$ ($0$ when pure, $1$ when $p = 0.5$).
2. **Gini Impurity** (used by CART):
   $$G(S) = 1 - \sum_{k=1}^K p_k^2$$
   - Range: $[0, 1 - \frac{1}{K}]$. For binary ($K=2$), $G(S) = 2p(1-p) \in [0, 0.5]$ ($0$ when pure, $0.5$ when $p = 0.5$).
   - **Interpretation**: Probability that a randomly chosen sample in $S$ would be misclassified if labeled randomly according to the class distribution in $S$.
3. **Misclassification Error**:
   $$E(S) = 1 - \max_k p_k$$
   - Range: $[0, 1 - \frac{1}{K}]$. Less sensitive to changes in node probabilities than Gini/Entropy, so rarely used for growing trees (sometimes used for pruning).

#### Splitting Criteria
- **Information Gain** (ID3): Reduction in entropy after splitting $S$ on attribute $A$ into subsets $\{S_v\}$:
  $$IG(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$$
  - **Bias of IG**: Information Gain is biased toward attributes with **many distinct values** (e.g., `Student_ID` creates pure leaves of size 1, giving maximum IG $= H(S)$!).
- **Gain Ratio** (C4.5): Fixes ID3's bias by normalizing by **Split Information**:
  $$\text{SplitInfo}(S, A) = -\sum_{v} \frac{|S_v|}{|S|} \log_2 \frac{|S_v|}{|S|}, \qquad \text{GainRatio}(S, A) = \frac{IG(S, A)}{\text{SplitInfo}(S, A)}$$
- **Gini Gain** (CART): $\Delta G = G(S) - \sum_v \frac{|S_v|}{|S|} G(S_v)$ (always binary splits).
- **Regression Trees** (CART): Instead of Gini/Entropy, minimize **weighted MSE (variance)** in child nodes:
  $$\text{Var}(S) = \frac{1}{|S|} \sum_{i \in S} (y_i - \bar{y}_S)^2$$
- **Continuous Attributes**: Sort unique values of $x_j$ ($v_1 < v_2 < \dots < v_m$) and test midpoints $\frac{v_r + v_{r+1}}{2}$ (specifically where the class label changes).
- **Overfitting & Pruning**:
  - **Pre-pruning (Early Stopping)**: Stop splitting if depth $\ge d_{\max}$, $|S| < n_{\min}$, or impurity reduction $< \epsilon$.
  - **Post-pruning (Cost-Complexity Pruning)**: Grow full tree $T_0$, then prune subtrees to minimize $R_\alpha(T) = R(T) + \alpha |T|$, where $|T|$ is the number of leaves and $\alpha \ge 0$.

### 2. Bias-Variance Trade-off, Cross-Validation & Evaluation (`DA-ML-006`)
#### Cross-Validation Methods
1. **Hold-out**: Single split (e.g., 80% train, 20% val). Fast, but high variance depending on the split.
2. **$k$-Fold Cross-Validation**: Partition dataset of size $n$ into $k$ equal folds. Train $k$ models (each on $k-1$ folds, validate on $1$), average the $k$ validation scores. Common: $k = 5$ or $k = 10$.
3. **Stratified $k$-Fold**: Preserves the exact class proportions in every fold (essential for imbalanced classification).
4. **Leave-One-Out Cross-Validation (LOOCV)**: Special case of $k$-fold with $k = n$.
   - **Pros**: Nearly unbiased estimate of test error (trains on $n-1$ samples). Deterministic (no random split variance).
   - **Cons**: Computationally expensive ($n$ model trainings); **high variance** in the error estimate because the $n$ training sets overlap by $n-2$ samples and are highly correlated!

#### Classification Evaluation Metrics
Given a binary **Confusion Matrix**:

| | Predicted Positive ($\hat{y}=1$) | Predicted Negative ($\hat{y}=0$) |
|---|---|---|
| **Actual Positive ($y=1$)** | **TP** (True Positive) | **FN** (False Negative / Type II Error) |
| **Actual Negative ($y=0$)** | **FP** (False Positive / Type I Error) | **TN** (True Negative) |

- **Accuracy**: $\frac{TP + TN}{TP + FP + FN + TN}$ (Misleading on imbalanced datasets! E.g., 99% accuracy when 99% of samples are negative).
- **Precision** (Positive Predictive Value): $\frac{TP}{TP + FP}$ (Out of predicted positives, how many are actually positive?)
- **Recall / Sensitivity / TPR**: $\frac{TP}{TP + FN}$ (Out of actual positives, how many did we catch?)
- **Specificity / TNR**: $\frac{TN}{TN + FP}$; **FPR**: $1 - \text{Specificity} = \frac{FP}{TN + FP}$.
- **$F_1$-Score** (Harmonic Mean of Precision and Recall):
  $$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2TP}{2TP + FP + FN}$$
  *(Harmonic mean punishes extreme imbalance between Precision and Recall, unlike arithmetic mean.)*
- **ROC Curve & AUC**: Plots **TPR** ($y$-axis) vs **FPR** ($x$-axis) across all classification thresholds $\tau \in [0, 1]$. **AUC $\in [0, 1]$**: $0.5$ = random guessing, $1.0$ = perfect ranking. Probability interpretation: AUC equals the probability that a randomly chosen positive example is ranked higher than a randomly chosen negative example.

### 3. Multi-Layer Perceptron (MLP) & Feed-Forward NN (`DA-ML-007`)
- **Architecture**: Input layer ($d$ units) $\to$ Hidden layers $l = 1, \dots, L-1$ ($n_l$ units) $\to$ Output layer $L$ ($n_L$ units).
- **Forward Pass** at layer $l$:
  $$z^{(l)} = W^{(l)} a^{(l-1)} + b^{(l)}, \qquad a^{(l)} = g^{(l)}(z^{(l)})$$
  where $a^{(0)} = x$, $W^{(l)} \in \mathbb{R}^{n_l \times n_{l-1}}$, $b^{(l)} \in \mathbb{R}^{n_l}$.
- **Parameter Count** for layer $l$: $n_l \cdot n_{l-1}$ weights $+ n_l$ biases $= n_l (n_{l-1} + 1)$.
- **Common Activation Functions & Derivatives**:

| Activation | Formula $g(z)$ | Range | Derivative $g'(z)$ | Key Property |
|---|---|---|---|---|
| **Sigmoid** | $\frac{1}{1+e^{-z}}$ | $(0, 1)$ | $g(z)(1 - g(z))$ | Max derivative $0.25$ at $z=0 \implies$ **vanishing gradient** |
| **Tanh** | $\frac{e^z - e^{-z}}{e^z + e^{-z}}$ | $(-1, 1)$ | $1 - g(z)^2$ | Zero-centered; max derivative $1$ at $z=0$; still saturates |
| **ReLU** | $\max(0, z)$ | $[0, \infty)$ | $\begin{cases} 1 & z > 0 \\ 0 & z < 0 \end{cases}$ | No saturation for $z>0$; **dying ReLU** if $z < 0$ always |
| **Leaky ReLU** | $\max(\alpha z, z)$ ($\alpha \approx 0.01$) | $(-\infty, \infty)$ | $\begin{cases} 1 & z > 0 \\ \alpha & z < 0 \end{cases}$ | Fixes dying ReLU |

- **Universal Approximation Theorem**: A feed-forward NN with a **single hidden layer** containing finitely many neurons and a non-linear activation (e.g., Sigmoid or ReLU) can approximate any continuous function on a compact subset of $\mathbb{R}^d$ to arbitrary precision.

---

## D. Mathematical Treatment

### 1. Derivation of the Bias-Variance Decomposition
Assume the true data-generating process is $y = f(x) + \epsilon$, where $\mathbb{E}[\epsilon] = 0$ and $\text{Var}(\epsilon) = \sigma^2$ (irreducible noise, independent of $\hat{f}$). Let $\hat{f}(x)$ be an estimator trained on a random dataset $\mathcal{D}$. Denote $\bar{f}(x) = \mathbb{E}_{\mathcal{D}}[\hat{f}(x)]$.

We compute the expected squared prediction error at a fixed test point $x$:
$$\mathbb{E}_{\mathcal{D}, \epsilon}\big[(y - \hat{f}(x))^2\big] = \mathbb{E}\big[(f(x) + \epsilon - \hat{f}(x))^2\big]$$
Add and subtract $\bar{f}(x)$ inside:
$$= \mathbb{E}\big[\big((f(x) - \bar{f}(x)) + (\bar{f}(x) - \hat{f}(x)) + \epsilon\big)^2\big]$$
Expand the square. All cross terms vanish because:
- $\mathbb{E}[\epsilon] = 0$ and $\epsilon$ is independent of $\hat{f}(x)$,
- $f(x) - \bar{f}(x)$ is deterministic, and $\mathbb{E}[\bar{f}(x) - \hat{f}(x)] = \bar{f}(x) - \bar{f}(x) = 0$.

Therefore:
$$\boxed{\mathbb{E}\big[(y - \hat{f}(x))^2\big] = \underbrace{\big(f(x) - \mathbb{E}[\hat{f}(x)]\big)^2}_{\text{Bias}[\hat{f}(x)]^2} + \underbrace{\mathbb{E}\big[(\hat{f}(x) - \mathbb{E}[\hat{f}(x)])^2\big]}_{\text{Var}[\hat{f}(x)]} + \underbrace{\sigma^2}_{\text{Irreducible Noise}}}$$
No model can achieve expected MSE below $\sigma^2$.

### 2. Derivation of Backpropagation (Chain Rule)
Consider an $L$-layer MLP with loss $\mathcal{L}(\hat{y}, y)$ where $\hat{y} = a^{(L)}$. Define the **error signal** at layer $l$ as:
$$\delta^{(l)} := \frac{\partial \mathcal{L}}{\partial z^{(l)}} \in \mathbb{R}^{n_l}$$

**Step 1 (Output Layer $L$)**:
By the chain rule, $\delta^{(L)} = \frac{\partial \mathcal{L}}{\partial a^{(L)}} \odot g'^{(L)}(z^{(L)})$ (where $\odot$ is element-wise Hadamard product).
- *Special nice case*: For **Sigmoid + Binary Cross-Entropy** (or **Softmax + Categorical Cross-Entropy**), $\delta^{(L)} = \hat{y} - y$.
- For **Linear output + MSE** $\mathcal{L} = \frac{1}{2}\|\hat{y} - y\|_2^2$, $\delta^{(L)} = \hat{y} - y$.

**Step 2 (Hidden Layer $l$ from $l+1$)**:
Since $z^{(l+1)} = W^{(l+1)} a^{(l)} + b^{(l+1)} = W^{(l+1)} g^{(l)}(z^{(l)}) + b^{(l+1)}$, applying the multivariable chain rule:
$$\delta_j^{(l)} = \frac{\partial \mathcal{L}}{\partial z_j^{(l)}} = \sum_{k=1}^{n_{l+1}} \frac{\partial \mathcal{L}}{\partial z_k^{(l+1)}} \frac{\partial z_k^{(l+1)}}{\partial a_j^{(l)}} \frac{\partial a_j^{(l)}}{\partial z_j^{(l)}} = \left(\sum_{k=1}^{n_{l+1}} W_{kj}^{(l+1)} \delta_k^{(l+1)}\right) g'^{(l)}(z_j^{(l)})$$
In vector form:
$$\boxed{\delta^{(l)} = \big((W^{(l+1)})^T \delta^{(l+1)}\big) \odot g'^{(l)}(z^{(l)})}$$

**Step 3 (Parameter Gradients at Layer $l$)**:
Since $z_j^{(l)} = \sum_i W_{ji}^{(l)} a_i^{(l-1)} + b_j^{(l)}$:
$$\boxed{\frac{\partial \mathcal{L}}{\partial W^{(l)}} = \delta^{(l)} (a^{(l-1)})^T, \qquad \frac{\partial \mathcal{L}}{\partial b^{(l)}} = \delta^{(l)}}$$

### 3. Common Mistakes
1. **Using $\ln$ instead of $\log_2$ in Entropy**: GATE DA uses $\log_2$ (bits) for Entropy and Information Gain unless stated otherwise.
2. **Arithmetic mean for $F_1$-score**: $F_1$ is the **harmonic** mean $\frac{2PR}{P+R}$, never $\frac{P+R}{2}$.
3. **Forgetting bias terms when counting MLP parameters**: Each layer has $n_l (n_{l-1} + 1)$ parameters, not $n_l n_{l-1}$.
4. **Confusing Bias with $\text{Bias}^2$**: In MSE decomposition, $\text{MSE} = \text{Bias}^2 + \text{Var} + \sigma^2$.

---

## E. Worked Examples

### Example 1 (Beginner): Entropy, Gini, and Information Gain
**Problem**: A root node $S$ has $8$ samples: $4$ Positive ($+$) and $4$ Negative ($-$). Attribute $A$ splits $S$ into $S_{\text{left}}$ ($3+, 1-$) and $S_{\text{right}}$ ($1+, 3-$). Compute Information Gain (Entropy) and Gini Gain.

**Solution**:
1. **Entropy & Information Gain**:
   - $H(S) = -\left(\frac{4}{8}\log_2\frac{4}{8} + \frac{4}{8}\log_2\frac{4}{8}\right) = 1.0$.
   - $H(S_{\text{left}}) = -\left(\frac{3}{4}\log_2\frac{3}{4} + \frac{1}{4}\log_2\frac{1}{4}\right) \approx 0.8113$.
   - $H(S_{\text{right}}) = H(S_{\text{left}}) \approx 0.8113$.
   - $IG(S, A) = 1.0 - \left(\frac{4}{8}(0.8113) + \frac{4}{8}(0.8113)\right) = 1.0 - 0.8113 = \mathbf{0.1887}$.
2. **Gini Impurity & Gini Gain**:
   - $G(S) = 1 - (0.5^2 + 0.5^2) = 0.5$.
   - $G(S_{\text{left}}) = 1 - \left((3/4)^2 + (1/4)^2\right) = 1 - \frac{10}{16} = 0.375$.
   - $G(S_{\text{right}}) = 0.375$.
   - $\Delta G = 0.5 - \left(0.5(0.375) + 0.5(0.375)\right) = 0.5 - 0.375 = \mathbf{0.125}$.

---

### Example 2 (Intermediate): Confusion Matrix Metrics
**Problem**: A binary classifier tested on 100 patients yields $TP = 40$, $FP = 10$, $FN = 20$, $TN = 30$. Compute Accuracy, Precision, Recall, Specificity, and $F_1$-score.

**Solution**:
- $\text{Accuracy} = \frac{40 + 30}{100} = 0.70$.
- $\text{Precision} = \frac{40}{40 + 10} = \frac{40}{50} = 0.80$.
- $\text{Recall} = \frac{40}{40 + 20} = \frac{40}{60} = \frac{2}{3} \approx 0.6667$.
- $\text{Specificity} = \frac{30}{30 + 10} = \frac{30}{40} = 0.75$.
- $F_1 = \frac{2 \times 0.80 \times (2/3)}{0.80 + 2/3} = \frac{2 \times 40}{2(40) + 10 + 20} = \frac{80}{110} \approx \mathbf{0.7273}$.

---

### Example 3 (GATE-Level / Code Trace): MLP Forward & Backpropagation
**Problem**: Consider a 2–2–1 MLP with ReLU hidden layer and Sigmoid output, trained with Binary Cross-Entropy $\mathcal{L} = -y\ln\hat{y} - (1-y)\ln(1-\hat{y})$.
Given $x = \begin{bmatrix}1 \\ 2\end{bmatrix}$, $y = 1$,
$$W^{(1)} = \begin{bmatrix} 1 & -1 \\ 0 & 1 \end{bmatrix},\ b^{(1)} = \begin{bmatrix} 0 \\ -1 \end{bmatrix},\ W^{(2)} = \begin{bmatrix} 2 & 1 \end{bmatrix},\ b^{(2)} = -1$$
Compute $\hat{y}$, $\mathcal{L}$, and all parameter gradients $\frac{\partial \mathcal{L}}{\partial W^{(2)}}, \frac{\partial \mathcal{L}}{\partial b^{(2)}}, \frac{\partial \mathcal{L}}{\partial W^{(1)}}, \frac{\partial \mathcal{L}}{\partial b^{(1)}}$.

**Solution (Line-by-Line Trace)**:
1. **Forward Pass**:
   - $z^{(1)} = W^{(1)} x + b^{(1)} = \begin{bmatrix} 1(1) + (-1)(2) + 0 \\ 0(1) + 1(2) - 1 \end{bmatrix} = \begin{bmatrix} -1 \\ 1 \end{bmatrix}$.
   - $a^{(1)} = \text{ReLU}(z^{(1)}) = \begin{bmatrix} \max(0, -1) \\ \max(0, 1) \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$.
   - $z^{(2)} = W^{(2)} a^{(1)} + b^{(2)} = 2(0) + 1(1) - 1 = 0$.
   - $\hat{y} = \sigma(0) = 0.5$.
   - $\mathcal{L} = -\ln(0.5) = \ln(2) \approx 0.6931$.
2. **Backward Pass**:
   - Output error signal: $\delta^{(2)} = \hat{y} - y = 0.5 - 1 = -0.5$.
   - Output gradients:
     $$\frac{\partial \mathcal{L}}{\partial W^{(2)}} = \delta^{(2)} (a^{(1)})^T = (-0.5) \begin{bmatrix} 0 & 1 \end{bmatrix} = \begin{bmatrix} 0 & -0.5 \end{bmatrix}, \qquad \frac{\partial \mathcal{L}}{\partial b^{(2)}} = -0.5$$
   - Backpropagate to hidden layer:
     $$(W^{(2)})^T \delta^{(2)} = \begin{bmatrix} 2 \\ 1 \end{bmatrix} (-0.5) = \begin{bmatrix} -1.0 \\ -0.5 \end{bmatrix}$$
   - Multiply by $\text{ReLU}'(z^{(1)}) = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$ (since $z_1^{(1)} = -1 < 0$ and $z_2^{(1)} = 1 > 0$):
     $$\delta^{(1)} = \begin{bmatrix} -1.0 \times 0 \\ -0.5 \times 1 \end{bmatrix} = \begin{bmatrix} 0 \\ -0.5 \end{bmatrix}$$
   - Hidden layer gradients:
     $$\frac{\partial \mathcal{L}}{\partial W^{(1)}} = \delta^{(1)} x^T = \begin{bmatrix} 0 \\ -0.5 \end{bmatrix} \begin{bmatrix} 1 & 2 \end{bmatrix} = \begin{bmatrix} 0 & 0 \\ -0.5 & -1.0 \end{bmatrix}, \qquad \frac{\partial \mathcal{L}}{\partial b^{(1)}} = \begin{bmatrix} 0 \\ -0.5 \end{bmatrix}$$
   *(Notice how the dead neuron $z_1^{(1)} = -1$ receives zero gradient!)*

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **Decision Trees**: Compute Entropy, Gini, or Information Gain for a small 6–10 row table; find best split threshold for a continuous feature.
2. **Evaluation Metrics**: Compute $F_1$, Precision, Recall from a confusion matrix, or find expected MSE from Bias & Variance.
3. **Cross-Validation**: Number of model fits in $k$-fold / LOOCV; comparing bias and variance of LOOCV vs 5-fold CV.
4. **Neural Networks**: Parameter counting (weights + biases), forward pass output, or one backprop gradient calculation.

### Valid Shortcuts & Elimination Strategies
- **$F_1$ shortcut**: You don't need Precision and Recall separately! Use $F_1 = \frac{2TP}{2TP + FP + FN}$ directly from the confusion matrix.
- **Entropy quick values**: Memorize $H(0.5, 0.5) = 1$, $H(0.75, 0.25) \approx 0.811$, $H(0.8, 0.2) \approx 0.722$, $H(1, 0) = 0$.
- **Gini quick binary formula**: For binary classes with proportion $p$, $G = 2p(1-p)$!

### Common Traps
- **Trap 1**: In $k$-fold CV on $n$ samples, each model is trained on $\frac{k-1}{k}n$ samples, NOT $n$ samples.
- **Trap 2**: Thinking LOOCV has *low* variance. LOOCV has *low bias* but **high variance** (because the $n$ training sets are nearly identical).
- **Trap 3**: Forgetting biases when counting MLP parameters.

---

## G. Practice (ORIGINAL PRACTICE)

> All questions below are **ORIGINAL PRACTICE** problems designed for GATE DA preparation.

### Q1 (NAT — Parameter Counting)
A fully-connected feed-forward neural network has $10$ input features, a first hidden layer with $20$ neurons, a second hidden layer with $15$ neurons, and an output layer with $3$ neurons. Every neuron in the hidden and output layers has a bias term. What is the total number of learnable parameters in this network?

**Solution**:
- Layer 1: $(10 \times 20) + 20 = 220$.
- Layer 2: $(20 \times 15) + 15 = 315$.
- Output: $(15 \times 3) + 3 = 48$.
- Total $= 220 + 315 + 48 = \mathbf{583}$.

---

### Q2 (NAT — Bias-Variance Decomposition)
At a test point $x_0$, an estimator $\hat{f}(x_0)$ has $\text{Bias}[\hat{f}(x_0)] = 3$ and $\text{Var}[\hat{f}(x_0)] = 4$. If the irreducible noise variance is $\sigma^2 = 2$, what is the expected squared prediction error $\mathbb{E}[(y - \hat{f}(x_0))^2]$?

**Solution**:
- $\text{Expected MSE} = \text{Bias}^2 + \text{Var} + \sigma^2 = 3^2 + 4 + 2 = 9 + 4 + 2 = \mathbf{15}$.

---

### Q3 (MSQ — Multiple Select)
Which of the following statements about Decision Trees and Cross-Validation are **TRUE**?
- (A) Information Gain is biased toward attributes with a large number of distinct values.
- (B) For binary classification, the maximum possible Gini impurity is $0.5$.
- (C) Leave-One-Out Cross-Validation (LOOCV) requires training the model $n$ times for a dataset of size $n$.
- (D) A deep, unpruned decision tree typically has high bias and low variance.

**Solution**: **Correct Answers: (A), (B), (C)**.
- **(A), (B), (C) are TRUE**.
- **(D) is FALSE**: A deep, unpruned decision tree fits training data closely, so it has **low bias and high variance** (overfitting).

---

### Q4 (MCQ — Evaluation Metrics)
A fraud detection model is evaluated on $1000$ transactions ($10$ fraudulent, $990$ legitimate). A trivial baseline model predicts "legitimate" (Negative) for **every** transaction. What are its Accuracy and Recall (for the fraud class)?
- (A) Accuracy $= 99\%$, Recall $= 99\%$
- (B) Accuracy $= 99\%$, Recall $= 0\%$
- (C) Accuracy $= 1\%$, Recall $= 0\%$
- (D) Accuracy $= 99\%$, Recall $= 100\%$

**Solution**: **Correct Answer: (B)**.
- $TP = 0, FP = 0, FN = 10, TN = 990$.
- $\text{Accuracy} = \frac{990}{1000} = 99\%$, $\text{Recall} = \frac{0}{0 + 10} = 0\%$. (Distractors A and D confuse accuracy with recall).

---

### Q5 (MCQ — Neural Network Activations)
Why does stacking $L$ linear layers without non-linear activation functions fail to increase the representational power of a neural network?
- (A) Gradient descent cannot compute derivatives of linear functions.
- (B) A composition of linear transformations is always equivalent to a single linear transformation.
- (C) Linear layers always cause exploding gradients.
- (D) Backpropagation requires sigmoid outputs.

**Solution**: **Correct Answer: (B)**.
- $W^{(L)} \cdots W^{(1)} x = W_{\text{eff}} x$, which is still linear. (A), (C), and (D) are false.

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q42` | DA 2025 | MCQ (2M) | Feed-Forward Neural Network Forward Pass with ReLU | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q48` | DA 2025 | MSQ (2M) | ReLU Activation Continuity & Differentiability | `A;C` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q12` | DA 2026 | MCQ (1M) | Leave-One-Out Cross-Validation (LOOCV) Model Count | `C` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q37` | DA 2026 | MCQ (2M) | Purpose of L2 Regularizer in Ridge Regression | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q47` | DA 2026 | MSQ (2M) | Classification Evaluation Metrics (Confusion Matrix) | `A;B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q56` | DA 2026 | NAT (2M) | MLP Parameter Count Calculation | `135 to 135` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula Sheet
- **Entropy**: $H(S) = -\sum p_k \log_2 p_k$; **Gini**: $G(S) = 1 - \sum p_k^2$.
- **Information Gain**: $IG(S, A) = H(S) - \sum_v \frac{|S_v|}{|S|} H(S_v)$.
- **Bias-Variance**: $\mathbb{E}[(y - \hat{f}(x))^2] = \text{Bias}^2 + \text{Var} + \sigma^2$.
- **Metrics**: $\text{Prec} = \frac{TP}{TP+FP}$, $\text{Rec} = \frac{TP}{TP+FN}$, $F_1 = \frac{2TP}{2TP+FP+FN}$.
- **Backprop**: $\delta^{(l)} = ((W^{(l+1)})^T \delta^{(l+1)}) \odot g'^{(l)}(z^{(l)})$; $\nabla_{W^{(l)}}\mathcal{L} = \delta^{(l)} (a^{(l-1)})^T$.

### Quick Recall Questions
1. **How does Gain Ratio fix Information Gain's bias?**
   *Answer*: It divides $IG(S, A)$ by $\text{SplitInfo}(S, A)$, penalizing attributes that split data into many tiny subsets.
2. **When is $F_1$-score preferred over Accuracy?**
   *Answer*: When classes are imbalanced and false positives / false negatives matter more than true negatives.
3. **Why does Sigmoid cause vanishing gradients in deep networks?**
   *Answer*: $\sigma'(z) \le 0.25$ everywhere (and $\approx 0$ for $|z| > 4$), so multiplying many $\sigma'(z)$ factors across layers shrinks gradients exponentially toward zero.

---

## J. Mastery Test (Timed: 15 Minutes | 10 Marks)

**Q1 (1M, MCQ)**: A node contains $6$ Positive and $0$ Negative examples. What is its Gini impurity?
- (A) $0$ &nbsp; (B) $0.25$ &nbsp; (C) $0.5$ &nbsp; (D) $1.0$

**Q2 (1M, NAT)**: A dataset has $n = 50$ samples. How many models are trained in $10$-fold cross-validation?

**Q3 (2M, MSQ)**: Which of the following are **TRUE** about ReLU $g(z) = \max(0, z)$?
- (A) $g'(z) = 1$ for all $z > 0$.
- (B) It does not suffer from saturation for $z > 0$.
- (C) It is differentiable at $z = 0$ in the classical sense.
- (D) Neurons stuck at $z < 0$ for all inputs receive zero gradient.

**Q4 (2M, NAT)**: A classifier has $TP = 30, FP = 10, FN = 10, TN = 50$. Compute its $F_1$-score (to 2 decimal places).

**Q5 (2M, MCQ)**: As the regularization strength $\lambda$ in Ridge Regression increases from $0$ to $\infty$, what happens to Bias and Variance?
- (A) Bias decreases, Variance decreases
- (B) Bias increases, Variance decreases
- (C) Bias decreases, Variance increases
- (D) Bias increases, Variance increases

**Q6 (2M, NAT)**: A single neuron with Sigmoid activation has $w = [1, 1]^T, b = -2$. For $x = [1, 1]^T$ and $y = 0$, compute $\frac{\partial \mathcal{L}}{\partial b}$ under Binary Cross-Entropy loss.

### Answer Key & Solutions
1. **(A)** $G = 1 - (1^2 + 0^2) = 0$.
2. **10** ($k$-fold CV trains $k$ models).
3. **(A), (B), (D)**: ReLU has a corner at $z = 0$ (not classically differentiable there).
4. **0.75**: $F_1 = \frac{2(30)}{2(30) + 10 + 10} = \frac{60}{80} = \mathbf{0.75}$.
5. **(B)** Higher $\lambda$ simplifies the model $\implies$ higher bias, lower variance.
6. **0.5**: $z = 1 + 1 - 2 = 0 \implies \hat{y} = \sigma(0) = 0.5$. $\frac{\partial \mathcal{L}}{\partial b} = \hat{y} - y = 0.5 - 0 = \mathbf{0.5}$.

**Mastery Criteria**: Score $\ge 8/10$ without notes to mark `DA-ML-005`, `DA-ML-006`, and `DA-ML-007` mastered.

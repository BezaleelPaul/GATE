# Module 01: Linear Regression, Ridge Regression, and Logistic Regression

## Header Metadata
- **Syllabus IDs**: `DA-ML-001`, `DA-ML-002`
- **Paper(s)**: DA (Data Science and Artificial Intelligence)
- **Sources**: `SRC-002` (GATE 2027 DA Official Syllabus), `SRC-015` (Bishop, *Pattern Recognition and Machine Learning*), `SRC-004` (MIT 18.06 Linear Algebra), `SRC-017` (IITM BS / NPTEL Probability & Statistics), `SRC-018` (GATE Overflow / Official IIT GATE Archive)

---

## A. Syllabus Mapping

### Official Syllabus Wording (Verbatim)
> **6. Machine Learning — Supervised Learning:** regression and classification problems, simple linear regression, multiple linear regression, ridge regression, logistic regression.

### Unique Syllabus IDs
- **`DA-ML-001`**: Linear Regression (Simple, Multiple, OLS) & Ridge Regression ($L_2$)
- **`DA-ML-002`**: Logistic Regression, Odds, Cross-Entropy & MLE

### Prerequisites
- `DA-LA-003` — Matrix Algebra, Systems of Linear Equations, Rank, Invertibility
- `DA-CO-003` — Multivariable Calculus, Gradients, Hessians, Unconstrained Optimization
- `DA-PS-002` — Conditional Probability, Expectation, Variance, Maximum Likelihood Estimation (MLE)
- `DA-ML-001` is a direct prerequisite for `DA-ML-002` (Logistic Regression builds on linear predictors $w^T x + b$).

### Related CS/DA Topics
- **CS vs DA Distinction**: Machine Learning is **not** part of the GATE CS syllabus; it is exclusive to **GATE DA**. However, the underlying linear algebra (normal equations, projections onto column space) and optimization (convexity, gradient descent) overlap heavily with `DA-LA-003`, `DA-LA-004`, and `DA-CO-003`.

---

## B. Fundamentals

### 1. What is Supervised Learning?
Imagine you have a dataset of $n$ labeled examples:
$$\mathcal{D} = \{(x^{(1)}, y^{(1)}), (x^{(2)}, y^{(2)}), \dots, (x^{(n)}, y^{(n)})\}$$
where:
- $x^{(i)} \in \mathbb{R}^d$ is a **feature vector** (or **input / independent variables / predictors**), containing $d$ numerical attributes (e.g., area of a house, number of bedrooms, distance to metro).
- $y^{(i)}$ is the **target** (or **label / response / dependent variable**).

The goal of **supervised learning** is to learn a mapping $f: \mathbb{R}^d \to \mathcal{Y}$ from the labeled training set $\mathcal{D}$ so that $f$ predicts $y$ accurately on **unseen** inputs $x_{\text{new}}$.

Depending on the nature of the target space $\mathcal{Y}$, supervised learning splits into two fundamental problem types:

| Problem Type | Target Space $\mathcal{Y}$ | Goal | Examples |
|---|---|---|---|
| **Regression** | Continuous ($\mathcal{Y} \subseteq \mathbb{R}$) | Predict a real-valued quantity | House price, temperature, stock return |
| **Classification** | Discrete ($\mathcal{Y} = \{0, 1\}$ or $\{1, \dots, K\}$) | Assign input to a category | Spam vs non-spam, tumor benign vs malignant, digit $0$–$9$ |

### 2. Why Linear Models Exist (and Why They Matter)
Suppose you want to predict house price $y$ from area $x_1$. The simplest non-constant relationship is a straight line:
$$\hat{y} = \beta_0 + \beta_1 x_1$$
- **Interpretability**: $\beta_1$ tells you the exact change in $\hat{y}$ per unit increase in $x_1$.
- **Convexity**: The standard loss functions for Linear, Ridge, and Logistic Regression are **convex**, meaning any local minimum is a **global minimum**.
- **Building Block**: Deep neural networks, SVMs, and generalized linear models all compute linear combinations $w^T x + b$ at their core.

### 3. Intuition Behind Ordinary Least Squares (OLS)
Given $n$ points $(x^{(i)}, y^{(i)})$ in a 2D plane, no single straight line passes through all of them (unless they are perfectly collinear). For any candidate line $\hat{y} = \beta_0 + \beta_1 x$, each point has a vertical **residual** (prediction error):
$$e_i = y^{(i)} - \hat{y}^{(i)} = y^{(i)} - (\beta_0 + \beta_1 x^{(i)})$$
Why do we minimize the **sum of squared residuals** $\sum_{i=1}^n e_i^2$ rather than $\sum_{i=1}^n e_i$ or $\sum_{i=1}^n |e_i|$?
1. Positive and negative errors $\sum e_i$ would cancel out!
2. Squaring penalizes large errors more heavily and makes the objective **smooth and differentiable** everywhere (unlike $|e_i|$, which has a sharp corner at $0$).
3. Geometrically, minimizing $\sum e_i^2 = \|y - X\beta\|_2^2$ finds the **orthogonal projection** of the target vector $y$ onto the column space of the feature matrix $X$.

### 4. Intuition Behind Ridge Regression
What happens when features are **collinear** (e.g., $x_2 \approx 2x_1$) or when $d > n$ (more features than samples)?
In OLS, $(X^T X)$ becomes singular or nearly singular (ill-conditioned). Tiny noise in $y$ causes $\hat{\beta}$ to explode to huge positive and negative weights that cancel each other out on training data, leading to catastrophic **overfitting** on test data.
**Ridge Regression** adds a penalty $\lambda \sum_{j=1}^d \beta_j^2$ to the loss, forcing weights to stay small and shrinking variance at the cost of a small bias.

### 5. Intuition Behind Logistic Regression
Despite its name, **Logistic Regression is a classification algorithm**, not a regression algorithm!
Why can't we just use linear regression $\hat{y} = w^T x + b$ for binary classification $y \in \{0, 1\}$?
1. A linear function outputs values in $(-\infty, +\infty)$, whereas probabilities must lie in $[0, 1]$.
2. A single extreme outlier far on the positive side pulls the regression line so flat that the decision threshold shifts and misclassifies valid points near the boundary.

Instead, we pass the linear score (called the **logit**) $z = w^T x + b$ through the **sigmoid (logistic) function**:
$$\sigma(z) = \frac{1}{1 + e^{-z}} \in (0, 1)$$
This smoothly squashes any real number into a valid probability $P(y = 1 \mid x)$.

```
Linear score z = w^T x + b  ∈ (-∞, +∞)
        │
        ▼  [Sigmoid σ(z) = 1 / (1 + e^(-z))]
Probability p̂ = P(y=1 | x)  ∈ (0, 1)
        │
        ▼  [Threshold at 0.5  <=>  z = 0]
Predicted class ŷ ∈ {0, 1}
```

---

## C. Complete Conceptual Coverage

### 1. Simple and Multiple Linear Regression
- **Simple Linear Regression (SLR)**: One predictor $x \in \mathbb{R}$, model $\hat{y} = \beta_0 + \beta_1 x$.
  - $\beta_0$: **intercept** (bias term).
  - $\beta_1$: **slope**.
- **Multiple Linear Regression (MLR)**: $d$ predictors $x = [x_1, \dots, x_d]^T \in \mathbb{R}^d$. By prepending a $1$ to each feature vector, $x_{\text{aug}} = [1, x_1, \dots, x_d]^T \in \mathbb{R}^{d+1}$, we stack all $n$ rows into the **design matrix** $X \in \mathbb{R}^{n \times (d+1)}$:
  $$X = \begin{bmatrix} 1 & x_1^{(1)} & \cdots & x_d^{(1)} \\ 1 & x_1^{(2)} & \cdots & x_d^{(2)} \\ \vdots & \vdots & \ddots & \vdots \\ 1 & x_1^{(n)} & \cdots & x_d^{(n)} \end{bmatrix}, \quad y = \begin{bmatrix} y^{(1)} \\ y^{(2)} \\ \vdots \\ y^{(n)} \end{bmatrix}, \quad \beta = \begin{bmatrix} \beta_0 \\ \beta_1 \\ \vdots \\ \beta_d \end{bmatrix}$$
  The model is written compactly as $\hat{y} = X\beta$.

#### Assumptions of Classical Linear Regression (Gauss-Markov)
1. **Linearity**: $y = X\beta + \epsilon$ (linear in parameters $\beta$; note that polynomial regression $y = \beta_0 + \beta_1 x + \beta_2 x^2$ is STILL linear regression because it is linear in $\beta$!).
2. **Zero-mean noise**: $\mathbb{E}[\epsilon_i \mid X] = 0$.
3. **Homoscedasticity & Uncorrelated errors**: $\text{Var}(\epsilon_i \mid X) = \sigma^2$ (constant) and $\text{Cov}(\epsilon_i, \epsilon_j \mid X) = 0$ for $i \neq j$.
4. **Full column rank**: $\text{rank}(X) = d + 1 \le n$ (no exact multicollinearity).

Under these assumptions, the **Gauss-Markov Theorem** states that the OLS estimator $\hat{\beta}_{\text{OLS}}$ is the **BLUE** (**B**est **L**inear **U**nbiased **E**stimator): among all linear unbiased estimators, it has the minimum variance.

#### Variance Decomposition & $R^2$ (Coefficient of Determination)
Let $\bar{y} = \frac{1}{n} \sum_{i=1}^n y^{(i)}$ be the sample mean of $y$. Provided the model includes an intercept $\beta_0$:
$$\underbrace{\sum_{i=1}^n (y^{(i)} - \bar{y})^2}_{\text{TSS (Total Sum of Squares)}} = \underbrace{\sum_{i=1}^n (\hat{y}^{(i)} - \bar{y})^2}_{\text{ESS (Explained Sum of Squares)}} + \underbrace{\sum_{i=1}^n (y^{(i)} - \hat{y}^{(i)})^2}_{\text{RSS (Residual Sum of Squares)}}$$
Then:
$$R^2 = \frac{\text{ESS}}{\text{TSS}} = 1 - \frac{\text{RSS}}{\text{TSS}} \in [0, 1]$$
- **Edge Case**: If the model has **no intercept**, $\text{TSS} = \text{ESS} + \text{RSS}$ need not hold, and $R^2 = 1 - \text{RSS}/\text{TSS}$ can even be **negative**!
- **Limitation of $R^2$**: Adding *any* new feature (even pure random noise) never increases RSS, so $R^2$ never decreases. That is why **Adjusted $R^2$** penalizes extra features:
  $$R_{\text{adj}}^2 = 1 - \frac{\text{RSS}/(n - d - 1)}{\text{TSS}/(n - 1)}$$

### 2. Ridge Regression ($L_2$ Regularization)
- **Objective**:
  $$J_{\text{ridge}}(\beta) = \|y - X\beta\|_2^2 + \lambda \|\beta_{1:d}\|_2^2$$
  where $\lambda \ge 0$ is the **regularization hyperparameter**.
- **Crucial Practical Rule**:
  1. **Do NOT penalize the intercept $\beta_0$**. Penalizing $\beta_0$ would make predictions depend on the arbitrary origin of $y$ (e.g., Celsius vs Kelvin). In practice, we either center $y$ and $X$ first, or set the $(0,0)$ entry of the penalty matrix to $0$.
  2. **Standardize features before Ridge**: If $x_1$ is in meters and $x_2$ is in millimeters, $\beta_2$ will naturally be $1000\times$ smaller than $\beta_1$, so an unscaled $L_2$ penalty $\lambda(\beta_1^2 + \beta_2^2)$ penalizes $x_1$ unfairly!
- **Key Properties**:
  - $\lambda = 0 \implies$ OLS.
  - $\lambda \to \infty \implies \hat{\beta}_{1:d} \to \mathbf{0}$ (underfitting, high bias, zero variance).
  - Shrinks coefficients smoothly toward zero, **never** setting them to *exact* zero (unlike Lasso / $L_1$, which performs feature selection).
  - **Invertibility guarantee**: Even when $X^T X$ is singular ($\text{rank}(X) < d$), $X^T X + \lambda I$ is **strictly positive definite** and therefore **always invertible** for any $\lambda > 0$.

### 3. Logistic Regression
- **Model**: $P(y = 1 \mid x; w, b) = \sigma(w^T x + b) = \frac{1}{1 + e^{-(w^T x + b)}}$, and $P(y = 0 \mid x; w, b) = 1 - \sigma(w^T x + b) = \sigma(-(w^T x + b))$.
- **Odds and Log-Odds (Logit)**:
  $$\text{Odds}(y=1 \mid x) = \frac{P(y=1 \mid x)}{P(y=0 \mid x)} = \frac{\sigma(z)}{1 - \sigma(z)} = e^z$$
  $$\text{logit}(p) = \ln\left(\frac{p}{1-p}\right) = w^T x + b$$
  Thus, logistic regression models the **log-odds** as a linear function of $x$.
- **Decision Boundary**: Predicting $\hat{y} = 1$ when $P(y=1 \mid x) \ge 0.5$ is equivalent to $w^T x + b \ge 0$. The boundary $\{x : w^T x + b = 0\}$ is a **hyperplane** in $\mathbb{R}^d$ (linear classifier).
- **No Closed-Form Solution**: Unlike OLS/Ridge, the MLE equation $\nabla_w \ell(w) = 0$ is transcendental (non-linear in $w$). We solve it iteratively using **Gradient Descent**, **Newton-Raphson (IRLS)**, or **L-BFGS**.
- **Separable Data Edge Case**: If the training data is **linearly separable** and there is no regularization, $\|w\| \to \infty$ as the MLE tries to push $\sigma(w^T x + b) \to 1$ and $0$ with infinite confidence! Adding $L_2$ regularization $\frac{\lambda}{2}\|w\|_2^2$ prevents weight divergence.
- **Multiclass Extension (Softmax Regression)**: For $K$ classes, class $k$ has score $z_k = w_k^T x + b_k$, and
  $$P(y = k \mid x) = \frac{e^{z_k}}{\sum_{j=1}^K e^{z_j}}$$
  trained with **Categorical Cross-Entropy**: $-\sum_{k=1}^K \mathbb{I}(y = k) \ln P(y = k \mid x)$.

---

## D. Mathematical Treatment

### 1. Derivation of Simple Linear Regression (OLS)
We want to minimize the Residual Sum of Squares:
$$J(\beta_0, \beta_1) = \sum_{i=1}^n (y_i - \beta_0 - \beta_1 x_i)^2$$
Take partial derivatives and set to zero:
1. With respect to $\beta_0$:
   $$\frac{\partial J}{\partial \beta_0} = -2 \sum_{i=1}^n (y_i - \beta_0 - \beta_1 x_i) = 0 \implies \sum_{i=1}^n y_i - n\beta_0 - \beta_1 \sum_{i=1}^n x_i = 0$$
   Dividing by $n$:
   $$\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$$
2. With respect to $\beta_1$, substituting $\beta_0 = \bar{y} - \beta_1 \bar{x}$:
   $$\frac{\partial J}{\partial \beta_1} = -2 \sum_{i=1}^n x_i (y_i - \bar{y} - \beta_1 (x_i - \bar{x})) = 0$$
   Since $\sum_{i=1}^n \bar{x}(y_i - \bar{y} - \beta_1(x_i - \bar{x})) = 0$, we can replace $x_i$ outside the parenthesis with $(x_i - \bar{x})$:
   $$\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y}) - \hat{\beta}_1 \sum_{i=1}^n (x_i - \bar{x})^2 = 0$$
   $$\boxed{\hat{\beta}_1 = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2} = \frac{\text{Cov}(X, Y)}{\text{Var}(X)} = r_{xy} \frac{s_y}{s_x}}$$
   where $r_{xy}$ is the Pearson correlation coefficient. Note that the fitted line **always passes through the centroid $(\bar{x}, \bar{y})$**.

### 2. Derivation of Multiple Linear Regression Normal Equations
We minimize:
$$J(\beta) = \|y - X\beta\|_2^2 = (y - X\beta)^T (y - X\beta) = y^T y - 2\beta^T X^T y + \beta^T X^T X \beta$$
(since $y^T X \beta$ is a scalar, it equals its transpose $\beta^T X^T y$).

Taking the gradient with respect to $\beta$ (using $\nabla_\beta (\beta^T a) = a$ and $\nabla_\beta (\beta^T A \beta) = 2A\beta$ for symmetric $A = X^T X$):
$$\nabla_\beta J(\beta) = -2 X^T y + 2 X^T X \beta = 0$$
$$\boxed{(X^T X)\hat{\beta} = X^T y} \quad \text{(Normal Equations)}$$
If $X$ has full column rank, $X^T X$ is symmetric positive definite (hence invertible), giving the unique global minimum (since the Hessian $\nabla^2_\beta J(\beta) = 2 X^T X \succ 0$):
$$\boxed{\hat{\beta}_{\text{OLS}} = (X^T X)^{-1} X^T y}$$
The predicted vector is $\hat{y} = X\hat{\beta} = \underbrace{X(X^T X)^{-1} X^T}_{H} y$, where $H$ is the **hat matrix** (orthogonal projection matrix onto $\text{Col}(X)$, satisfying $H^T = H$ and $H^2 = H$). Notice that $X^T (y - X\hat{\beta}) = X^T e = \mathbf{0}$, meaning the residual vector $e = y - \hat{y}$ is **orthogonal** to every column of $X$.

### 3. Derivation of Ridge Regression Closed-Form
For centered data (or penalizing all $\beta$ for algebraic clarity):
$$J_{\text{ridge}}(\beta) = (y - X\beta)^T (y - X\beta) + \lambda \beta^T \beta$$
Expand and take the gradient:
$$\nabla_\beta J_{\text{ridge}}(\beta) = -2 X^T y + 2 X^T X \beta + 2 \lambda \beta = 0$$
$$(X^T X + \lambda I)\hat{\beta}_{\text{ridge}} = X^T y$$
**Proof of Invertibility for $\lambda > 0$**: For any nonzero vector $v \in \mathbb{R}^d$,
$$v^T (X^T X + \lambda I) v = \|Xv\|_2^2 + \lambda \|v\|_2^2 \ge \lambda \|v\|_2^2 > 0$$
Hence $X^T X + \lambda I$ is strictly positive definite, all its eigenvalues are $\sigma_i^2 + \lambda \ge \lambda > 0$, and it is always invertible:
$$\boxed{\hat{\beta}_{\text{ridge}} = (X^T X + \lambda I)^{-1} X^T y}$$

### 4. Derivation of Logistic Regression Loss and Gradient
First, compute the derivative of the sigmoid $\sigma(z) = (1 + e^{-z})^{-1}$:
$$\sigma'(z) = \frac{e^{-z}}{(1 + e^{-z})^2} = \frac{1}{1 + e^{-z}} \cdot \frac{e^{-z}}{1 + e^{-z}} = \sigma(z)(1 - \sigma(z))$$
For a single observation $(x^{(i)}, y^{(i)})$ with $y^{(i)} \in \{0, 1\}$ and $\hat{p}^{(i)} = \sigma(w^T x^{(i)})$ (absorbing $b$ into $w$ via $x_0 = 1$), the Bernoulli probability is:
$$P(y^{(i)} \mid x^{(i)}; w) = (\hat{p}^{(i)})^{y^{(i)}} (1 - \hat{p}^{(i)})^{1 - y^{(i)}}$$
Assuming i.i.d. samples, the **log-likelihood** is:
$$\ell(w) = \sum_{i=1}^n \left[ y^{(i)} \ln \hat{p}^{(i)} + (1 - y^{(i)}) \ln(1 - \hat{p}^{(i)}) \right]$$
Maximizing $\ell(w)$ is equivalent to minimizing the **Negative Log-Likelihood (Binary Cross-Entropy / Log-Loss)**:
$$J(w) = -\frac{1}{n} \ell(w) = -\frac{1}{n} \sum_{i=1}^n \left[ y^{(i)} \ln \hat{p}^{(i)} + (1 - y^{(i)}) \ln(1 - \hat{p}^{(i)}) \right]$$
Now differentiate $J_i(w) = -\left[ y^{(i)} \ln \hat{p}^{(i)} + (1 - y^{(i)}) \ln(1 - \hat{p}^{(i)}) \right]$ with respect to $w$ using the chain rule ($z^{(i)} = w^T x^{(i)}$, $\frac{\partial \hat{p}^{(i)}}{\partial z^{(i)}} = \hat{p}^{(i)}(1 - \hat{p}^{(i)})$, $\frac{\partial z^{(i)}}{\partial w} = x^{(i)}$):
$$\frac{\partial J_i}{\partial \hat{p}^{(i)}} = -\frac{y^{(i)}}{\hat{p}^{(i)}} + \frac{1 - y^{(i)}}{1 - \hat{p}^{(i)}} = \frac{\hat{p}^{(i)} - y^{(i)}}{\hat{p}^{(i)}(1 - \hat{p}^{(i)})}$$
Multiplying by $\frac{\partial \hat{p}^{(i)}}{\partial z^{(i)}} = \hat{p}^{(i)}(1 - \hat{p}^{(i)})$, the denominator **cancels cleanly**:
$$\frac{\partial J_i}{\partial z^{(i)}} = \hat{p}^{(i)} - y^{(i)}$$
Therefore:
$$\nabla_w J(w) = \frac{1}{n} \sum_{i=1}^n (\hat{p}^{(i)} - y^{(i)}) x^{(i)} = \boxed{\frac{1}{n} X^T (\hat{p} - y)}$$
Notice the remarkable form: it looks *identical* to the OLS gradient $\frac{1}{n} X^T (X\beta - y)$, except $\hat{p} = \sigma(Xw)$ replaces $X\beta$!

**Convexity**: The Hessian of $J(w)$ is:
$$H(w) = \frac{1}{n} X^T R X, \quad \text{where } R = \text{diag}\big(\hat{p}^{(i)}(1 - \hat{p}^{(i)})\big)$$
Since $\hat{p}^{(i)} \in (0, 1)$, $R_{ii} > 0$, so $v^T H(w) v = \frac{1}{n} \|R^{1/2} X v\|_2^2 \ge 0$ for all $v$. Thus $J(w)$ is **convex**!

### 5. Common Mistakes
1. **Confusing $R^2$ with correlation**: In SLR, $R^2 = r_{xy}^2$; in MLR, $R^2$ is the square of the correlation between $y$ and $\hat{y}$, **not** any single feature.
2. **Penalizing $\beta_0$ in Ridge**: Always exclude the intercept from the $L_2$ penalty.
3. **Thinking Logistic Regression minimizes MSE**: Using MSE with sigmoid $\frac{1}{n}\sum (\sigma(w^T x_i) - y_i)^2$ produces a **non-convex** loss with flat plateaus where gradients vanish! Cross-entropy cancels $\sigma'(z)$ and yields a convex loss.
4. **Sign error in Logistic Regression gradient**: Gradient of loss is $(\hat{p} - y)x$; gradient of log-likelihood is $(y - \hat{p})x$. For gradient **descent** on loss, update $w \leftarrow w - \eta \nabla J(w)$.

---

## E. Worked Examples

### Example 1 (Beginner): Simple Linear Regression & $R^2$
**Problem**: Fit a simple linear regression line $\hat{y} = \beta_0 + \beta_1 x$ to the 5 points:
$$(1, 2),\ (2, 3),\ (3, 5),\ (4, 4),\ (5, 6)$$
Compute $\hat{\beta}_1$, $\hat{\beta}_0$, RSS, TSS, and $R^2$.

**Solution**:
1. Means: $\bar{x} = \frac{1+2+3+4+5}{5} = 3$, $\bar{y} = \frac{2+3+5+4+6}{5} = 4$.
2. Deviations:
   - $x_i - \bar{x} = [-2, -1, 0, 1, 2] \implies \sum (x_i - \bar{x})^2 = 4 + 1 + 0 + 1 + 4 = 10$.
   - $y_i - \bar{y} = [-2, -1, 1, 0, 2] \implies \text{TSS} = \sum (y_i - \bar{y})^2 = 4 + 1 + 1 + 0 + 4 = 10$.
   - $\sum (x_i - \bar{x})(y_i - \bar{y}) = (-2)(-2) + (-1)(-1) + (0)(1) + (1)(0) + (2)(2) = 4 + 1 + 0 + 0 + 4 = 9$.
3. Parameters:
   $$\hat{\beta}_1 = \frac{9}{10} = 0.9, \qquad \hat{\beta}_0 = 4 - 0.9(3) = 1.3$$
   So $\hat{y} = 1.3 + 0.9x$.
4. Predictions & Residuals:
   - $\hat{y} = [2.2, 3.1, 4.0, 4.9, 5.8]$
   - $e = y - \hat{y} = [-0.2, -0.1, 1.0, -0.9, 0.2]$ (note $\sum e_i = 0$)
   - $\text{RSS} = 0.04 + 0.01 + 1.00 + 0.81 + 0.04 = 1.90$.
5. $R^2 = 1 - \frac{1.90}{10.0} = 0.81$.

---

### Example 2 (Intermediate): Multiple Linear Regression via Normal Equations
**Problem**: Fit $y = \beta_0 + \beta_1 x_1 + \beta_2 x_2$ to:
$(x_1, x_2, y) \in \{(1, 0, 3),\ (0, 1, 4),\ (1, 1, 6),\ (2, 1, 8)\}$.

**Solution**:
Design matrix $X$ (with column of 1s) and $y$:
$$X = \begin{bmatrix} 1 & 1 & 0 \\ 1 & 0 & 1 \\ 1 & 1 & 1 \\ 1 & 2 & 1 \end{bmatrix}, \quad y = \begin{bmatrix} 3 \\ 4 \\ 6 \\ 8 \end{bmatrix}$$
Compute $X^T X$ and $X^T y$:
$$X^T X = \begin{bmatrix} 4 & 4 & 3 \\ 4 & 6 & 3 \\ 3 & 3 & 3 \end{bmatrix}, \quad X^T y = \begin{bmatrix} 21 \\ 25 \\ 18 \end{bmatrix}$$
Solve $(X^T X)\hat{\beta} = X^T y$:
- Subtract Row 1 from Row 2: $2\beta_1 = 4 \implies \beta_1 = 2$.
- Subtract $\frac{3}{4}$ Row 1 from Row 3? Even easier: $3(\text{Row }3)$ vs $\text{Row }1$:
  Row 1: $4\beta_0 + 4(2) + 3\beta_2 = 21 \implies 4\beta_0 + 3\beta_2 = 13$.
  Row 3: $3\beta_0 + 3(2) + 3\beta_2 = 18 \implies 3\beta_0 + 3\beta_2 = 12$.
  Subtracting: $\beta_0 = 1$, and $3(1) + 3\beta_2 = 12 \implies \beta_2 = 3$.
- Thus $\hat{\beta} = [1, 2, 3]^T$, i.e., $\hat{y} = 1 + 2x_1 + 3x_2$ (exact fit, $\text{RSS} = 0$).

---

### Example 3 (GATE-Level): Ridge Regression with Singular $X^T X$
**Problem**: Consider a dataset with two identical features (no intercept):
$$X = \begin{bmatrix} 1 & 1 \\ 2 & 2 \\ 3 & 3 \end{bmatrix}, \quad y = \begin{bmatrix} 2 \\ 4 \\ 6 \end{bmatrix}$$
Show that OLS has infinitely many solutions, and find the unique Ridge Regression solution for $\lambda = 2$.

**Solution**:
1. Compute $X^T X = \begin{bmatrix} 14 & 14 \\ 14 & 14 \end{bmatrix}$ and $X^T y = \begin{bmatrix} 28 \\ 28 \end{bmatrix}$.
   Since $\det(X^T X) = 196 - 196 = 0$, $X^T X$ is singular. Any $(\beta_1, \beta_2)$ satisfying $\beta_1 + \beta_2 = 2$ solves OLS!
2. With Ridge ($\lambda = 2$):
   $$X^T X + \lambda I = \begin{bmatrix} 16 & 14 \\ 14 & 16 \end{bmatrix}$$
   Determinant: $16^2 - 14^2 = (16-14)(16+14) = 2 \times 30 = 60 \neq 0$.
   By symmetry ($\beta_1 = \beta_2$), $30 \beta_1 = 28 \implies \hat{\beta}_{\text{ridge}} = \begin{bmatrix} 14/15 \\ 14/15 \end{bmatrix} \approx \begin{bmatrix} 0.9333 \\ 0.9333 \end{bmatrix}$.
   Notice how Ridge splits the weight equally between correlated features!

---

### Example 4 (Tricky / Code Trace): Logistic Regression Gradient Descent Step
**Problem**: Given $w = [0, 0]^T$, $b = 0$, learning rate $\eta = 1.0$, and 2 training points:
$x^{(1)} = [1, 0]^T, y^{(1)} = 1$ and $x^{(2)} = [0, 1]^T, y^{(2)} = 0$.
Trace one step of batch gradient descent on the average binary cross-entropy loss.

**Solution**:
1. Linear scores: $z^{(1)} = 0$, $z^{(2)} = 0$.
2. Probabilities: $\hat{p}^{(1)} = \sigma(0) = 0.5$, $\hat{p}^{(2)} = \sigma(0) = 0.5$.
3. Errors $(\hat{p}^{(i)} - y^{(i)})$:
   - $e^{(1)} = 0.5 - 1 = -0.5$
   - $e^{(2)} = 0.5 - 0 = +0.5$
4. Average gradients:
   $$\nabla_w J = \frac{1}{2}\left( (-0.5)\begin{bmatrix}1\\0\end{bmatrix} + (0.5)\begin{bmatrix}0\\1\end{bmatrix} \right) = \begin{bmatrix} -0.25 \\ 0.25 \end{bmatrix}$$
   $$\frac{\partial J}{\partial b} = \frac{1}{2}(-0.5 + 0.5) = 0$$
5. Parameter update ($w \leftarrow w - \eta \nabla_w J$):
   $$w_{\text{new}} = \begin{bmatrix} 0 \\ 0 \end{bmatrix} - 1.0 \begin{bmatrix} -0.25 \\ 0.25 \end{bmatrix} = \begin{bmatrix} 0.25 \\ -0.25 \end{bmatrix}, \quad b_{\text{new}} = 0$$

---

## F. GATE Problem-Solving

### How Questions Are Framed in GATE DA
1. **Closed-form OLS / Ridge calculations**: Given small matrices or summary statistics ($\bar{x}, \bar{y}, \text{Var}(X), \text{Cov}(X, Y)$), compute $\hat{\beta}_0, \hat{\beta}_1, R^2$, or $\hat{\beta}_{\text{ridge}}$.
2. **Conceptual / MSQ on Regularization & Collinearity**: Effect of $\lambda$ on bias, variance, eigenvalues of $X^T X + \lambda I$, and feature scaling.
3. **Logistic Regression**: Computing $P(y=1 \mid x)$, odds, log-odds, cross-entropy loss, or one gradient descent update.
4. **Geometric / Linear Algebra connections**: Residual orthogonality ($X^T e = 0$), projection matrix $H$, why $\sum e_i = 0$ when intercept is present.

### Valid Shortcuts & Elimination Strategies
- **Centroid shortcut**: Any OLS line with an intercept passes through $(\bar{x}, \bar{y})$. Immediately eliminate options that don't satisfy $\bar{y} = \hat{\beta}_0 + \hat{\beta}_1 \bar{x}$.
- **Orthogonal features shortcut**: If $X^T X = c I$ (orthogonal columns of norm $\sqrt{c}$), then $\hat{\beta}_{\text{ridge}, j} = \frac{c}{c + \lambda} \hat{\beta}_{\text{OLS}, j}$! Every coefficient scales by the exact factor $\frac{c}{c + \lambda}$.
- **Sigmoid symmetry**: $\sigma(-z) = 1 - \sigma(z)$ and $\sigma(0) = 0.5$. For $z \approx 0$, $\sigma(z) \approx 0.5 + 0.25z$.

### Common Traps
- **Trap 1**: Including $\beta_0$ in the Ridge penalty when the problem explicitly says "regularize only slope parameters" (or vice versa—read carefully!).
- **Trap 2**: Confusing $\frac{1}{n} \sum$ vs $\sum$ (average vs total loss) in a gradient descent NAT question. Always check whether the loss has $\frac{1}{n}$ or $\frac{1}{2n}$ in front.
- **Trap 3**: Assuming $R^2$ always increases or is always $\ge 0$. Without an intercept, $R^2$ can be negative!

---

## G. Practice (ORIGINAL PRACTICE)

> All questions below are **ORIGINAL PRACTICE** problems designed for GATE DA preparation.

### Q1 (MCQ — Conceptual)
Which of the following statements about Ordinary Least Squares (OLS) linear regression $\hat{y} = \beta_0 + \beta_1 x_1 + \dots + \beta_d x_d$ (with an intercept $\beta_0$) is **FALSE**?
- (A) The sum of residuals $\sum_{i=1}^n (y_i - \hat{y}_i)$ is always zero.
- (B) The fitted hyperplane always passes through the point $(\bar{x}_1, \dots, \bar{x}_d, \bar{y})$.
- (C) Adding a new feature $x_{d+1}$ can never decrease the $R^2$ on the training set.
- (D) The residuals are always uncorrelated with the true target vector $y$.

**Solution**: **Correct Answer: (D)**.
- **(A) is TRUE**: Because the first column of $X$ is $\mathbf{1}$, $X^T e = \mathbf{0} \implies \mathbf{1}^T e = \sum e_i = 0$.
- **(B) is TRUE**: $\sum e_i = 0 \implies \frac{1}{n}\sum y_i = \frac{1}{n}\sum (\hat{\beta}_0 + \sum_j \hat{\beta}_j x_{ij}) \implies \bar{y} = \hat{\beta}_0 + \sum_j \hat{\beta}_j \bar{x}_j$.
- **(C) is TRUE**: Setting $\hat{\beta}_{d+1} = 0$ is always feasible, so minimum RSS cannot increase, hence $R^2 = 1 - \text{RSS}/\text{TSS}$ cannot decrease.
- **(D) is FALSE** (and is a classic distractor!): Residuals $e$ are orthogonal to $\hat{y}$ and to every column of $X$ ($X^T e = 0$), **NOT** orthogonal to $y$! In fact, $y^T e = (\hat{y} + e)^T e = \|e\|_2^2 > 0$ unless the fit is exact.

---

### Q2 (NAT — Numerical)
In a simple linear regression problem, $\bar{x} = 3$, $\bar{y} = 10$, $\text{Var}(X) = 4$, and $\text{Cov}(X, Y) = 6$. What is the predicted value $\hat{y}$ at $x = 5$? (Answer up to 1 decimal place.)

**Solution**:
- $\hat{\beta}_1 = \frac{\text{Cov}(X, Y)}{\text{Var}(X)} = \frac{6}{4} = 1.5$.
- $\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x} = 10 - 1.5(3) = 5.5$.
- At $x = 5$: $\hat{y} = 5.5 + 1.5(5) = 5.5 + 7.5 = \mathbf{13.0}$.

---

### Q3 (MSQ — Multiple Select)
Let $X \in \mathbb{R}^{n \times d}$ be a design matrix (without intercept) where $d > n$. Consider Ridge Regression minimizing $\|y - X\beta\|_2^2 + \lambda \|\beta\|_2^2$ with $\lambda > 0$. Which of the following statements are **TRUE**?
- (A) $X^T X$ is singular.
- (B) $X^T X + \lambda I_d$ is invertible.
- (C) As $\lambda$ increases, the bias of $\hat{\beta}_{\text{ridge}}$ increases and its variance decreases.
- (D) Ridge regression automatically sets irrelevant feature weights to exact zero.

**Solution**: **Correct Answers: (A), (B), (C)**.
- **(A) is TRUE**: $\text{rank}(X^T X) = \text{rank}(X) \le n < d$, so $X^T X \in \mathbb{R}^{d \times d}$ cannot have full rank $d$.
- **(B) is TRUE**: All eigenvalues of $X^T X + \lambda I_d$ are $\ge \lambda > 0$.
- **(C) is TRUE**: Stronger shrinkage pulls $\hat{\beta}$ toward $\mathbf{0}$ (higher bias, lower variance).
- **(D) is FALSE** (distractor confusing Ridge with Lasso): $L_2$ regularization shrinks weights asymptotically toward zero, whereas $L_1$ (Lasso) produces exact zeros due to its diamond-shaped constraint corners.

---

### Q4 (NAT — Numerical)
Suppose $X^T X = 4 I_2$ and $X^T y = \begin{bmatrix} 8 \\ -4 \end{bmatrix}$. Using Ridge Regression with $\lambda = 4$ (minimizing $\|y - X\beta\|_2^2 + \lambda \|\beta\|_2^2$), what is $\|\hat{\beta}_{\text{ridge}}\|_2^2$? (Answer up to 2 decimal places.)

**Solution**:
- $X^T X + \lambda I_2 = 4 I_2 + 4 I_2 = 8 I_2$.
- $\hat{\beta}_{\text{ridge}} = (8 I_2)^{-1} \begin{bmatrix} 8 \\ -4 \end{bmatrix} = \begin{bmatrix} 1 \\ -0.5 \end{bmatrix}$.
- $\|\hat{\beta}_{\text{ridge}}\|_2^2 = 1^2 + (-0.5)^2 = 1 + 0.25 = \mathbf{1.25}$.

---

### Q5 (MCQ — Logistic Regression)
In a binary logistic regression model, the predicted probability for an input $x$ is $P(y = 1 \mid x) = 0.8$. What is the log-odds $\ln\left(\frac{P(y=1\mid x)}{P(y=0\mid x)}\right)$?
- (A) $0.8$
- (B) $\ln(4) \approx 1.3863$
- (C) $-\ln(4) \approx -1.3863$
- (D) $4.0$

**Solution**: **Correct Answer: (B)**.
- $P(y=0 \mid x) = 1 - 0.8 = 0.2$.
- $\text{Odds} = \frac{0.8}{0.2} = 4$ (Distractor D).
- $\text{Log-odds} = \ln(4) \approx 1.3863$. (Distractor C reverses the ratio; Distractor A confuses probability with log-odds).

---

## H. Previous-Year Questions (PYQs)

The following **verified official PYQs** from `PYQ_DATABASE/PYQ_MASTER_INDEX.csv` map directly to this module:

| PYQ ID | Paper & Year | Type (Marks) | Primary Concept | Official Answer | Source File |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DA-2025-Q22` | DA 2025 | MCQ (1M) | Linear Classifier & Margin Geometry | `A` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2025-Q34` | DA 2025 | NAT (1M) | Ordinary Least Squares (1D Linear Regression) | `0.285 to 0.287` | `PYQ_DATABASE/DA/GATE_DA_2025.md` |
| `DA-2026-Q23` | DA 2026 | MSQ (1M) | Matching ML Tasks to Algorithms | `B` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q29` | DA 2026 | NAT (1M) | Stochastic Gradient Descent Parameter Update | `8.90 to 9.10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q37` | DA 2026 | MCQ (2M) | Purpose of L2 Regularizer in Ridge Regression | `D` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |
| `DA-2026-Q55` | DA 2026 | NAT (2M) | Linear Ridge Regression Objective with MAE | `6.90 to 7.10` | `PYQ_DATABASE/DA/GATE_DA_2026.md` |

## I. Final Revision

### Formula Sheet
- **SLR**: $\hat{\beta}_1 = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2} = \frac{\text{Cov}(X,Y)}{\text{Var}(X)}$, $\hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x}$.
- **MLR (OLS)**: $\hat{\beta}_{\text{OLS}} = (X^T X)^{-1} X^T y$; Hat matrix $H = X(X^T X)^{-1} X^T$; $X^T e = 0$.
- **$R^2$**: $1 - \frac{\text{RSS}}{\text{TSS}} = \frac{\text{ESS}}{\text{TSS}}$ (with intercept).
- **Ridge**: $\hat{\beta}_{\text{ridge}} = (X^T X + \lambda I)^{-1} X^T y$ ($\lambda > 0 \implies$ always invertible).
- **Sigmoid**: $\sigma(z) = \frac{1}{1 + e^{-z}}$, $\sigma'(z) = \sigma(z)(1 - \sigma(z))$, $\sigma(-z) = 1 - \sigma(z)$.
- **Logistic Loss (BCE)**: $J(w) = -\frac{1}{n}\sum [y_i \ln \hat{p}_i + (1 - y_i)\ln(1 - \hat{p}_i)]$; Gradient: $\nabla_w J = \frac{1}{n} X^T (\hat{p} - y)$.

### Quick Recall Questions
1. **Why is $X^T X + \lambda I$ always invertible for $\lambda > 0$?**
   *Answer*: $X^T X$ is positive semi-definite ($\lambda_{\min} \ge 0$), so adding $\lambda I$ shifts all eigenvalues up by $\lambda$, making the minimum eigenvalue $\ge \lambda > 0$ (strictly positive definite).
2. **What is the decision boundary of binary logistic regression?**
   *Answer*: The hyperplane $w^T x + b = 0$ (where $\sigma(z) = 0.5$).
3. **Why shouldn't we use MSE loss with a sigmoid output?**
   *Answer*: It makes the loss function non-convex with flat regions where gradients vanish, whereas binary cross-entropy is convex.

---

## J. Mastery Test (Timed: 15 Minutes | 10 Marks)

> **Instructions**: Attempt without notes. Questions 1–2 carry 1 mark each; Questions 3–6 carry 2 marks each. Negative marking: $-1/3$ for 1-mark MCQs, $-2/3$ for 2-mark MCQs, $0$ for NAT/MSQ.

**Q1 (1M, MCQ)**: In simple linear regression with an intercept, if every $x_i$ is multiplied by $2$ and every $y_i$ is left unchanged, what happens to the OLS slope $\hat{\beta}_1$?
- (A) Doubles &nbsp; (B) Halves &nbsp; (C) Quadruples &nbsp; (D) Remains unchanged

**Q2 (1M, NAT)**: A logistic regression model has $w = [1, -2]^T$ and $b = 0.5$. For $x = [2, 1]^T$, compute $P(y = 1 \mid x)$ rounded to 3 decimal places.

**Q3 (2M, MSQ)**: Which of the following are true for binary logistic regression trained with $L_2$ regularization on linearly separable data?
- (A) Without $L_2$ regularization, $\|w\|_2 \to \infty$ as training progresses.
- (B) With $\lambda > 0$, the regularized loss is strictly convex.
- (C) The decision boundary is non-linear in $x$.
- (D) $\nabla_w J(w)$ at the optimum is zero.

**Q4 (2M, NAT)**: Given $n = 4$ data points with $\text{TSS} = 20$ and $\text{RSS} = 5$ in a multiple linear regression model with an intercept and $d = 1$ feature, compute $R^2$ (to 2 decimal places).

**Q5 (2M, MCQ)**: If $X^T X$ has eigenvalues $\{0, 4, 9\}$, what is the smallest eigenvalue of $X^T X + 3I$?
- (A) $0$ &nbsp; (B) $3$ &nbsp; (C) $7$ &nbsp; (D) $12$

**Q6 (2M, NAT)**: In OLS with an intercept, $\bar{x} = 4$, $\bar{y} = 10$, and $\hat{\beta}_0 = 2$. What is $\hat{\beta}_1$?

### Answer Key & Solutions
1. **(B)** $\text{Cov}(2X, Y) = 2\text{Cov}(X, Y)$, $\text{Var}(2X) = 4\text{Var}(X)$, so $\hat{\beta}_1^{\text{new}} = \frac{2}{4}\hat{\beta}_1 = \frac{1}{2}\hat{\beta}_1$.
2. **0.622**: $z = 1(2) + (-2)(1) + 0.5 = 0.5$. $\sigma(0.5) = \frac{1}{1 + e^{-0.5}} \approx \frac{1}{1 + 0.60653} \approx \mathbf{0.622}$.
3. **(A), (B), (D)**: (C) is false because the decision boundary $w^T x + b = 0$ is linear in $x$.
4. **0.75**: $R^2 = 1 - \frac{5}{20} = \mathbf{0.75}$.
5. **(B)**: Eigenvalues of $A + 3I$ are $\lambda_i + 3$, so $\{3, 7, 12\}$; smallest is $3$.
6. **2**: $\bar{y} = \hat{\beta}_0 + \hat{\beta}_1 \bar{x} \implies 10 = 2 + 4\hat{\beta}_1 \implies \hat{\beta}_1 = \mathbf{2}$.

**Mastery Criteria**: Score $\ge 8/10$ without notes to mark `DA-ML-001` and `DA-ML-002` mastered.

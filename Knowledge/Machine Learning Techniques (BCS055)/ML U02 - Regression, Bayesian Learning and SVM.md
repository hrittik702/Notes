---
type: unit
course: Machine Learning Techniques
course_code: BCS055
unit: 2
priority: Critical
status: active
tags:
  - machine-learning
  - bcs055
  - unit-2
aliases:
  - ML Unit II
  - BCS055 Unit II
---

# Unit II — Regression, Bayesian Learning and SVM

**Preparation priority: Critical (25% suggested study share).** Start your BCS055 preparation here. Every major concept in Unit II — **Linear/Logistic Regression**, **Bayes' Theorem & Naïve Bayes**, **BBN**, **EM**, and **SVM** — appears heavily in AKTU exams as both derivations/theory and manual numericals.

> [!info] Syllabus scope (AKTU BCS055, printed p. 14)
> **Regression:** Linear Regression and Logistic Regression. **Bayesian Learning:** Bayes theorem, Concept learning, Bayes Optimal Classifier, Naïve Bayes classifier, Bayesian belief networks, EM algorithm. **Support Vector Machine:** Introduction, Types of support vector kernel (Linear, Polynomial, Gaussian), Hyperplane (Decision surface), Properties of SVM, and Issues in SVM.

---

## Just-in-Time Math Prerequisites

Review these compact tools before starting Parts A–L:

- **Dot product & norm:** For vectors $\mathbf{w} = [w_1, \dots, w_d]^T$ and $\mathbf{x} = [x_1, \dots, x_d]^T$, $\mathbf{w}^T\mathbf{x} = \sum_{j=1}^d w_j x_j$, and the Euclidean norm is $\|\mathbf{w}\| = \sqrt{\sum_{j=1}^d w_j^2}$.
- **Mean, variance, covariance:** $\bar{x} = \frac{1}{n}\sum x_i$; $\text{Var}(x) = \frac{1}{n}\sum(x_i - \bar{x})^2$ (sample variance divides by $n-1$); $\text{Cov}(x, y) = \frac{1}{n}\sum(x_i - \bar{x})(y_i - \bar{y})$. Correlation $r = \frac{\text{Cov}(x,y)}{\sigma_x \sigma_y} \in [-1, 1]$ measures linear association — **not causation**.
- **Probability basics:** Conditional probability $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ (for $P(B) > 0$). Product rule: $P(A \cap B) = P(A \mid B)P(B)$. Events $A, B$ are independent iff $P(A \cap B) = P(A)P(B)$. Law of total probability: if $\{B_k\}$ partition the sample space, $P(A) = \sum_k P(A \mid B_k)P(B_k)$.
- **Calculus:** A minimum of a smooth convex function occurs where all partial derivatives vanish ($\nabla L = \mathbf{0}$). Chain rule: $\frac{d}{dx} f(g(x)) = f'(g(x))g'(x)$.

---

## Part A — Linear Regression

### 1. Problem, motivation & intuition

Given continuous numeric pairs $\{(x_i, y_i)\}_{i=1}^n$, **regression** predicts a continuous target $y$ from input features $x$. *(Note: regression is **not** restricted to linear models — polynomial regression, SVR, and neural networks also perform regression.)*

- **Simple Linear Regression (1 feature):**
  $$\hat{y} = wx + b$$
  where $w$ is the **slope** (change in $\hat{y}$ per unit increase in $x$) and $b$ is the **intercept** (predicted value when $x = 0$).
- **Multiple Linear Regression ($d$ features):**
  $$\hat{y} = w_1 x_1 + w_2 x_2 + \dots + w_d x_d + b = \mathbf{w}^T\mathbf{x} + b$$
  Adding features lets the model capture multiple factors simultaneously, but irrelevant or correlated features increase variance (overfitting) and multicollinearity.

The vertical gap between observation and line is the **residual** $e_i = y_i - \hat{y}_i$. Squaring errors penalizes large mistakes more heavily, avoids positive/negative cancellation, and gives a smooth convex objective:

$$\text{SSE} = \sum_{i=1}^n (y_i - \hat{y}_i)^2, \qquad \text{MSE} = \frac{1}{n}\text{SSE}, \qquad \text{RMSE} = \sqrt{\text{MSE}}$$

### 2. Ordinary Least Squares (OLS) derivation

Minimize $J(w, b) = \sum_{i=1}^n (y_i - wx_i - b)^2$:

1. Set $\frac{\partial J}{\partial b} = 0$:
   $$-2\sum_{i=1}^n (y_i - wx_i - b) = 0 \implies nb = \sum y_i - w\sum x_i \implies \boxed{b = \bar{y} - w\bar{x}}$$
2. Set $\frac{\partial J}{\partial w} = 0$:
   $$-2\sum_{i=1}^n x_i(y_i - wx_i - b) = 0 \implies w\sum x_i^2 + b\sum x_i = \sum x_i y_i$$
3. Substitute $b = \frac{\sum y_i - w\sum x_i}{n}$ and simplify:
   $$\boxed{w = \frac{n\sum x_i y_i - (\sum x_i)(\sum y_i)}{n\sum x_i^2 - (\sum x_i)^2} = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}}$$

**Matrix form (Normal Equation) for multiple linear regression:** Append a column of 1s to form design matrix $\mathbf{X} \in \mathbb{R}^{n \times (d+1)}$ and parameter vector $\boldsymbol{\theta} = [\mathbf{w}^T, b]^T$. Minimizing $\|\mathbf{y} - \mathbf{X}\boldsymbol{\theta}\|^2$ gives $\mathbf{X}^T\mathbf{X}\boldsymbol{\theta} = \mathbf{X}^T\mathbf{y}$, hence:
$$\boldsymbol{\theta} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}$$

> [!warning] Invertibility caveat
> $(\mathbf{X}^T\mathbf{X})^{-1}$ exists **only** when $\mathbf{X}$ has full column rank (linearly independent features and $n \ge d + 1$). With collinear features or $d \ge n$, $\mathbf{X}^T\mathbf{X}$ is singular — use Ridge regularization $(\mathbf{X}^T\mathbf{X} + \lambda \mathbf{I})^{-1}\mathbf{X}^T\mathbf{y}$, pseudoinverse, or gradient descent.

### 3. Worked numerical example (5 points)

Dataset (study hours $x$ vs. exam score $y$): $(1,3), (2,5), (3,6), (4,9), (5,12)$ ($n = 5$).

| $i$ | $x_i$ | $y_i$ | $x_i^2$ | $x_i y_i$ | $\hat{y}_i = 2.2x_i + 0.4$ | Residual $e_i = y_i - \hat{y}_i$ | $e_i^2$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 3 | 1 | 3 | 2.6 | +0.4 | 0.16 |
| 2 | 2 | 5 | 4 | 10 | 4.8 | +0.2 | 0.04 |
| 3 | 3 | 6 | 9 | 18 | 7.0 | −1.0 | 1.00 |
| 4 | 4 | 9 | 16 | 36 | 9.2 | −0.2 | 0.04 |
| 5 | 5 | 12 | 25 | 60 | 11.4 | +0.6 | 0.36 |
| **Sum** | **15** | **35** | **55** | **127** | — | **0.0** | **1.60** |

- $w = \frac{5(127) - (15)(35)}{5(55) - 15^2} = \frac{635 - 525}{275 - 225} = \frac{110}{50} = \mathbf{2.2}$.
- $b = \frac{35 - 2.2(15)}{5} = \frac{2}{5} = \mathbf{0.4}$.
- Equation: $\hat{y} = 2.2x + 0.4$. Prediction at $x = 6$: $\hat{y} = 2.2(6) + 0.4 = \mathbf{13.6}$.
- Errors: $\text{SSE} = 1.60$, $\text{MSE} = 1.60/5 = \mathbf{0.32}$, $\text{RMSE} = \sqrt{0.32} = \mathbf{0.5657}$.

![Simple Linear Regression OLS Best-Fit & MSE Curve](../../Resources/Attachments/BCS055/ml-u02-linear-reg.svg)

### 4. Verified PYQ numerical — 2024–25, Q4(b) (7 marks)

Fit a linear regression model to $(1, 1.5), (2, 3.0), (3, 4.5), (4, 6.0)$ and predict $y$ for $x = 5$.

- $n = 4$, $\sum x = 10$, $\sum y = 15.0$, $\sum x^2 = 30$, $\sum xy = 1.5 + 6.0 + 13.5 + 24.0 = 45.0$.
- $w = \frac{4(45) - (10)(15)}{4(30) - 10^2} = \frac{180 - 150}{120 - 100} = \frac{30}{20} = \mathbf{1.5}$.
- $b = \frac{15 - 1.5(10)}{4} = \mathbf{0.0}$.
- Model: $\hat{y} = 1.5x$. At $x = 5$: $\hat{y} = \mathbf{7.5}$ (exact zero-residual fit).

### 5. Assumptions & limitations

| Purpose | Assumption / Limitation | What Happens If Violated |
| --- | --- | --- |
| **Estimation & Prediction** | **Linearity** between features and target | Systematic bias (underfitting); curved residual pattern |
| **Estimation & Prediction** | **No perfect multicollinearity** | Unstable weights, singular $\mathbf{X}^T\mathbf{X}$ |
| **Estimation & Prediction** | **Outlier sensitivity** (squared error) | Single outlier tilts slope dramatically |
| **Statistical Inference** *(p-values, CIs)* | **Independence of errors** | Misleading standard errors & test statistics (common in time series) |
| **Statistical Inference** | **Homoscedasticity** (constant error variance) | Inefficient estimates & wrong confidence intervals |
| **Statistical Inference** | **Normality of errors** | Small-sample t/F tests become inaccurate *(not strictly required for OLS prediction itself)* |

**Verified PYQs:** 2024–25 Q2(b) — 7m (*Simple vs. Multiple Linear Regression*); 2024–25 Q4(b) — 7m *(numerical)*; 2025–26 Q2(b) — 7m *(conceptual: Linear Regression & its assumptions)*; 2023–24 KCS055 Q2(b) — 10m *(MLE & LSE hypothesis)*.

---

## Part B — Logistic Regression

### 1. Why linear regression fails for classification

If $y \in \{0, 1\}$, an ordinary linear line outputs values below $0$ or above $1$, cannot be interpreted as a probability, and shifts wildly when a single far-away positive point is added.

**Logistic Regression** is a **classification** algorithm (despite its name) that passes the linear score $z = \mathbf{w}^T\mathbf{x} + b$ through the **sigmoid function**:

$$p = P(y = 1 \mid \mathbf{x}) = \sigma(z) = \frac{1}{1 + e^{-z}} \in (0, 1)$$

- **Odds:** $\frac{p}{1 - p}$.
- **Log-odds (logit):** $\ln\!\left(\frac{p}{1 - p}\right) = \mathbf{w}^T\mathbf{x} + b$ (linear in the features!).
- **Decision boundary:** Predict $\hat{y} = 1$ if $p \ge \tau$ (default threshold $\tau = 0.5 \iff z \ge 0$, a linear hyperplane). The threshold $\tau$ need **not** be $0.5$: lower $\tau$ (e.g., $0.35$) increases **recall** (useful in cancer screening); raise $\tau$ to increase **precision** (useful in spam blocking).

### 2. Sigmoid derivative, BCE loss & gradient

$$\sigma'(z) = \sigma(z)(1 - \sigma(z))$$

Maximizing Bernoulli likelihood $\prod p_i^{y_i}(1-p_i)^{1-y_i}$ is equivalent to minimizing **Binary Cross-Entropy (BCE) / Log Loss**:

$$L(y, p) = -\big[y \ln(p) + (1 - y)\ln(1 - p)\big]$$

Using the chain rule $\frac{\partial L}{\partial z} = \frac{\partial L}{\partial p}\cdot \sigma'(z) = \left(-\frac{y}{p} + \frac{1-y}{1-p}\right) p(1-p)$ simplifies cleanly to:

$$\boxed{\frac{\partial L}{\partial z} = p - y, \qquad \frac{\partial L}{\partial \mathbf{w}} = (p - y)\mathbf{x}, \qquad \frac{\partial L}{\partial b} = p - y}$$

### 3. Numerical example & threshold shift

Given $\mathbf{x} = [2, 1]^T$, $\mathbf{w} = [0.8, 0.5]^T$, $b = -1.5$:
1. $z = 0.8(2) + 0.5(1) - 1.5 = \mathbf{0.6}$.
2. $p = \sigma(0.6) = \frac{1}{1 + e^{-0.6}} = \mathbf{0.645656}$.
3. Odds $= \frac{0.645656}{0.354344} = 1.8221$, $\ln(\text{odds}) = 0.6$ (matches $z$!).
4. At threshold $\tau = 0.5$: predict **class 1**.
5. If true label $y = 1$: $L = -\ln(0.645656) = \mathbf{0.4375}$. If true label $y = 0$: $L = -\ln(0.354344) = \mathbf{1.0375}$.

**Threshold shift example:** If another sample yields $p = 0.42$: at $\tau = 0.50 \to$ **class 0**; at $\tau = 0.35 \to$ **class 1**.

![Logistic Sigmoid & Binary Cross-Entropy](../../Resources/Attachments/BCS055/ml-u02-sigmoid.svg)

| Feature | Linear Regression | Logistic Regression |
| --- | --- | --- |
| Task type | Continuous regression | Binary/multiclass classification |
| Output range | $(-\infty, +\infty)$ | $(0, 1)$ probability |
| Link function | Identity $z$ | Sigmoid $\sigma(z)$ |
| Typical loss | MSE (convex) | Binary Cross-Entropy (convex) |
| Closed-form solution? | Yes (normal equation) | No (use gradient descent / Newton's method) |

**Verified PYQs:** 2024–25 Q1(c) — 2m (*role of sigmoid*); 2025–26 Q1(c) — 2m (*two applications of Logistic Regression*: e.g., disease risk prediction, spam/fraud detection, credit default scoring).

---

## Part C — Bayesian Learning Foundations

From the definition of conditional probability, $P(H \mid D)P(D) = P(H \cap D) = P(D \mid H)P(H)$, which gives **Bayes' Theorem**:

$$\boxed{P(H \mid D) = \frac{P(D \mid H)\, P(H)}{P(D)}}$$

- **$P(H)$ — Prior:** Belief in hypothesis $H$ before seeing data $D$.
- **$P(D \mid H)$ — Likelihood:** How probable data $D$ is if $H$ were true.
- **$P(D)$ — Evidence (marginal likelihood):** Normalizing constant ensuring posteriors sum to 1.
- **$P(H \mid D)$ — Posterior:** Updated belief after observing $D$.

### Intuition: why high likelihood ≠ high posterior (base-rate example)

A rare disease affects $P(D) = 1\%$ of people. A test detects it with sensitivity $P(+ \mid D) = 95\%$, and false-positive rate $P(+ \mid \neg D) = 5\%$. If you test positive, what is $P(D \mid +)$?

```mermaid
flowchart LR
    accTitle: Probability tree for rare disease Bayes theorem example
    accDescr: Root splits into Disease (0.01) and No Disease (0.99). Disease branches to Positive (0.95) and Negative (0.05). No Disease branches to Positive (0.05) and Negative (0.95).
    R((Start)) -->|0.01| D["Disease (D)"]
    R -->|0.99| ND["No Disease (~D)"]
    D -->|0.95| DP["+ (Joint = 0.0095)"]
    D -->|0.05| DN["- (Joint = 0.0005)"]
    ND -->|0.05| NDP["+ (Joint = 0.0495)"]
    ND -->|0.95| NDN["- (Joint = 0.9405)"]
```

- $P(+) = 0.0095 + 0.0495 = \mathbf{0.0590}$.
- $P(D \mid +) = \frac{0.0095}{0.0590} = \mathbf{0.1610}$ (**16.10%**, *not* 95%!). Because the disease is rare, false positives from the healthy 99% outnumber true positives.

---

## Part D — Concept Learning *(compact syllabus coverage)*

In Tom Mitchell's **Concept Learning**, we infer a Boolean target function $c: \mathcal{X} \to \{0, 1\}$ over attribute-described **instances** $\mathbf{x} \in \mathcal{X}$ by searching a **hypothesis space** $\mathcal{H}$ for hypotheses **consistent** with all positive and negative training examples.

- **General-to-specific ordering:** $h_j$ is *more general than or equal to* $h_k$ ($h_j \ge_g h_k$) if every instance classified positive by $h_k$ is also classified positive by $h_j$.
- **Version space ($VS_{\mathcal{H}, D}$):** Subset of all hypotheses in $\mathcal{H}$ consistent with training data $D$, bounded by the **most specific boundary $S$** and **most general boundary $G$**.
- **Inductive bias:** Assumptions a learner uses to generalize beyond seen data. *(Without inductive bias, no unseen instance can be classified better than guessing.)*

```mermaid
flowchart TB
    accTitle: Hypothesis generality ordering and version space
    accDescr: The most general hypothesis accepts everything at the top, the most specific rejects everything at the bottom, and the Version Space sits between the general boundary G and specific boundary S.
    ALL["Most General: ⟨?, ?, ?, ?⟩ (accepts all)"] --> G["General Boundary G"]
    G --> VS["Version Space VS(H, D)<br/>(all hypotheses consistent with D)"]
    VS --> S["Specific Boundary S"]
    S --> NONE["Most Specific: ⟨∅, ∅, ∅, ∅⟩ (rejects all)"]
```

- **Brief attribute example (EnjoySport):** Positive `(Sunny, Warm, High, Strong) -> Yes` initializes $S$ (Find-S) to `⟨Sunny, Warm, High, Strong⟩`. A second positive `(Sunny, Warm, Normal, Strong) -> Yes` generalizes only the differing attribute: `⟨Sunny, Warm, ?, Strong⟩`.
- **Supporting algorithms:** *Find-S* tracks only $S$ (ignores negatives); *Candidate Elimination* updates both $S$ and $G$ using positives and negatives to bracket the entire version space.
- **Bayesian view:** Rather than keeping only consistent hypotheses equally, Bayes' theorem assigns a **posterior probability $P(h \mid D)$** to every hypothesis in $\mathcal{H}$.

**Verified PYQ:** 2023–24 KCS055 Q3(b) — 10m (*Explain the Concept Learning task with an example*).

---

## Part E — Maximum Likelihood (MLE) vs. Maximum A Posteriori (MAP)

- **Maximum Likelihood Estimation (MLE):** Picks the hypothesis/parameter maximizing data likelihood alone (ignores prior):
  $$\theta_{\text{MLE}} = \arg\max_\theta P(D \mid \theta)$$
- **Maximum A Posteriori (MAP):** Picks the single hypothesis maximizing posterior probability (incorporates prior belief $P(\theta)$):
  $$h_{\text{MAP}} = \arg\max_{h \in \mathcal{H}} P(D \mid h)\, P(h)$$
  When the prior is uniform across all hypotheses, $h_{\text{MAP}} = h_{\text{MLE}}$.

**Coin-toss numerical example:** Toss a coin 10 times and observe **7 heads, 3 tails**.
- **MLE:** $\hat{\theta}_{\text{MLE}} = \frac{7}{7 + 3} = \mathbf{0.7000}$.
- **MAP with $\text{Beta}(\alpha=3, \beta=3)$ prior** (symmetric belief favoring a fair coin, equivalent to 2 pseudo-heads + 2 pseudo-tails):
  $$\hat{\theta}_{\text{MAP}} = \frac{k_H + \alpha - 1}{k_H + k_T + \alpha + \beta - 2} = \frac{7 + 2}{10 + 4} = \frac{9}{14} = \mathbf{0.6429}$$
  Notice how the prior gently pulls the extreme sample estimate toward $0.5$.

---

## Part F — Bayes Optimal Classifier

Rather than betting everything on the single best hypothesis $h_{\text{MAP}}$, the **Bayes Optimal Classifier (BOC)** weights the prediction of **every** hypothesis $h_i \in \mathcal{H}$ by its posterior probability:

$$y_{\text{BOC}} = \arg\max_{v \in V} \sum_{h_i \in \mathcal{H}} P(v \mid h_i)\, P(h_i \mid D)$$

**Numerical example:** Suppose $\mathcal{H} = \{h_1, h_2, h_3\}$ with posteriors $P(h_1 \mid D) = 0.4$, $P(h_2 \mid D) = 0.3$, $P(h_3 \mid D) = 0.3$. For a new instance $x$, they predict `h1 → +`, `h2 → -`, `h3 → -`:
- **MAP choice:** Pick $h_1$ (highest single posterior $0.4$) $\implies$ predicts **`+`**.
- **Bayes Optimal choice:**
  - $P(+ \mid x, D) = 0.4$
  - $P(- \mid x, D) = 0.3 + 0.3 = \mathbf{0.6} \implies$ predicts **`-`**!

Under 0–1 loss and the true hypothesis prior, no other classifier using the same hypothesis space and data can achieve lower expected error.

| Method | What It Does | Key Difference |
| --- | --- | --- |
| **MAP Hypothesis** | Picks the single most probable hypothesis $h_{\text{MAP}}$ | Ignores probability mass spread across agreeing weaker hypotheses |
| **Bayes Optimal Classifier** | Weighted vote across *all* hypotheses in $\mathcal{H}$ | Theoretically optimal, usually computationally intractable for large $\mathcal{H}$ |
| **Naïve Bayes Classifier** | Practical classifier assuming features are conditionally independent given class $C$ | **Not** the same as Bayes Optimal; uses a strong simplifying independence assumption |

---

## Part G — Naïve Bayes Classifier

Given feature vector $\mathbf{x} = (x_1, \dots, x_d)$ and class $C \in \mathcal{C}$, Bayes' theorem gives $P(C \mid \mathbf{x}) \propto P(C) \prod_{j=1}^d P(x_j \mid C)$ under the **conditional independence assumption** (*given the class label $C$, features are assumed independent of one another* — this does **not** claim features are marginally independent in general!). Because the evidence $P(\mathbf{x})$ is identical across all classes, it can be dropped when comparing class scores (and divided out afterward to normalize).

```mermaid
flowchart TB
    accTitle: Naive Bayes conditional independence structure
    accDescr: Class variable C has directed edges to each feature X1, X2, X3, X4 with no edges between features, encoding conditional independence given C.
    C["Class C (Play Tennis)"] --> X1["Outlook"]
    C --> X2["Temperature"]
    C --> X3["Humidity"]
    C --> X4["Wind"]
```

### 1. Variants by feature type

- **Gaussian Naïve Bayes:** Continuous features modeled by class-conditional Gaussian $\mathcal{N}(\mu_{jc}, \sigma_{jc}^2)$.
- **Multinomial Naïve Bayes:** Discrete counts (e.g., word frequencies in document classification / spam filtering).
- **Bernoulli Naïve Bayes:** Binary presence/absence indicators (e.g., word appears in email: 0 or 1).

### 2. Zero-frequency problem & Laplace smoothing

If a feature value never occurs with class $C$ in training data, its raw estimate $P(x_j \mid C) = 0$ wipes out the entire product score! **Laplace (add-$\alpha$) smoothing** fixes this:

$$\hat{P}(x_j = v \mid C) = \frac{\text{count}(x_j = v, C) + \alpha}{\text{count}(C) + \alpha \cdot K_j}$$
where $K_j$ is the number of distinct values of feature $j$ (commonly $\alpha = 1$).

### 3. Verified PYQ numerical — 2024–25, Q4(a) (7 marks): Play Tennis

Verbatim 8-row dataset from the **2024–25 BCS055 paper**. Query: **$\mathbf{x} = \{\text{Outlook=Sunny, Temp=Cool, Humidity=High, Wind=Strong}\}$**.

| Day | Outlook | Temperature | Humidity | Wind | Play Tennis? |
| ---: | --- | --- | --- | --- | --- |
| 1 | Sunny | Hot | High | Weak | No |
| 2 | Overcast | Hot | High | Weak | Yes |
| 3 | Rainy | Cool | Normal | Weak | No |
| 4 | Overcast | Cool | Normal | Strong | Yes |
| 5 | Rainy | Mild | Normal | Weak | Yes |
| 6 | Sunny | Mild | Normal | Strong | No |
| 7 | Overcast | Mild | High | Strong | Yes |
| 8 | Overcast | Hot | Normal | Weak | No |

**Class priors:** $P(\text{Yes}) = 4/8 = 0.5$, $P(\text{No}) = 4/8 = 0.5$.
Domain sizes: `Outlook` $K=3$, `Temp` $K=3$, `Humidity` $K=2$, `Wind` $K=2$.

**Step 1 — Raw Naïve Bayes ($\alpha = 0$, showing zero-frequency collapse):**
- **Yes (4 rows: Days 2, 4, 5, 7):** `Sunny` = **0/4**, `Cool` = 1/4, `High` = 2/4, `Strong` = 2/4
  $$\text{score}(\text{Yes}) = 0.5 \times \mathbf{0} \times 0.25 \times 0.5 \times 0.5 = \mathbf{0.00000000}$$
- **No (4 rows: Days 1, 3, 6, 8):** `Sunny` = 2/4, `Cool` = 1/4, `High` = 1/4, `Strong` = 1/4
  $$\text{score}(\text{No}) = 0.5 \times 0.5 \times 0.25 \times 0.25 \times 0.25 = \mathbf{0.00390625}$$
- **Raw Prediction:** **No** (normalized 100% vs. 0% — dangerously overconfident because of one unseen feature value).

**Step 2 — With Laplace smoothing ($\alpha = 1$):**
- **Yes:** $P(\text{Sunny}|\text{Yes}) = \frac{0+1}{4+3} = \frac{1}{7}$, $P(\text{Cool}|\text{Yes}) = \frac{1+1}{4+3} = \frac{2}{7}$, $P(\text{High}|\text{Yes}) = \frac{2+1}{4+2} = \frac{3}{6} = 0.5$, $P(\text{Strong}|\text{Yes}) = \frac{2+1}{4+2} = \frac{3}{6} = 0.5$.
  $$\text{score}(\text{Yes}) = 0.5 \times \frac{1}{7} \times \frac{2}{7} \times 0.5 \times 0.5 = \mathbf{0.00510204}$$
- **No:** $P(\text{Sunny}|\text{No}) = \frac{2+1}{4+3} = \frac{3}{7}$, $P(\text{Cool}|\text{No}) = \frac{1+1}{4+3} = \frac{2}{7}$, $P(\text{High}|\text{No}) = \frac{1+1}{4+2} = \frac{2}{6} = \frac{1}{3}$, $P(\text{Strong}|\text{No}) = \frac{1+1}{4+2} = \frac{2}{6} = \frac{1}{3}$.
  $$\text{score}(\text{No}) = 0.5 \times \frac{3}{7} \times \frac{2}{7} \times \frac{1}{3} \times \frac{1}{3} = \mathbf{0.00680272}$$
- **Normalized posteriors:** Sum $= 0.01190476$, so $P(\text{Yes} \mid \mathbf{x}) = \mathbf{42.86\%}$ and $P(\text{No} \mid \mathbf{x}) = \mathbf{57.14\%}$.
- **Final Prediction:** **No** (well-calibrated instead of 0%!). *(In Unit III, ID3 decision tree on this exact same 8-row dataset also predicts **No**.)*

**Verified PYQs:** 2024–25 Q4(a) — 7m; 2025–26 Q2(c) — 7m (*Naïve Bayes with example*); 2023–24 KCS055 Q4(b) — 10m (*Naïve Bayes vs. BBN*).

---

## Part H — Bayesian Belief Networks (BBN)

A **Bayesian Belief Network** is a **Directed Acyclic Graph (DAG)** representing the joint probability distribution of a set of random variables — **not** an artificial neural network. Each node stores a **Conditional Probability Table (CPT)** specifying $P(X_i \mid \text{Parents}(X_i))$.

The joint distribution **factorizes** cleanly:
$$P(X_1, \dots, X_n) = \prod_{i=1}^n P\big(X_i \mid \text{Parents}(X_i)\big)$$

```mermaid
flowchart TB
    accTitle: Bayesian Belief Network Rain Sprinkler Wet Grass
    accDescr: Independent parent nodes Rain and Sprinkler both point into Wet Grass, illustrating conditional dependency in a directed acyclic graph.
    R["Rain (R)<br/>P(R=T) = 0.20"] --> W["Wet Grass (W)<br/>CPT conditioned on (R, S)"]
    S["Sprinkler (S)<br/>P(S=T) = 0.10"] --> W
```

**CPTs:** $P(R) = 0.2$, $P(S) = 0.1$ (modeled here as independent root causes).

| $R$ | $S$ | $P(W = T \mid R, S)$ |
| --- | --- | ---: |
| T | T | 0.99 |
| T | F | 0.80 |
| F | T | 0.90 |
| F | F | 0.00 |

- **Joint probability $P(R=T, S=T, W=T)$:** $0.2 \times 0.1 \times 0.99 = \mathbf{0.0198}$.
- **Marginal $P(W=T)$** (sum over all 4 $(R, S)$ combos):
  $$(0.2)(0.1)(0.99) + (0.2)(0.9)(0.80) + (0.8)(0.1)(0.90) + (0.8)(0.9)(0.00) = 0.0198 + 0.1440 + 0.0720 + 0 = \mathbf{0.2358}$$
- **Inference — given grass is wet, probability it rained:**
  $$P(R=T \mid W=T) = \frac{0.0198 + 0.1440}{0.2358} = \mathbf{0.6947} \ (69.47\%)$$
- **Inference — probability sprinkler ran:** $P(S=T \mid W=T) = \frac{0.0198 + 0.0720}{0.2358} = \mathbf{0.3893}$ ($38.93\%$).

**Naïve Bayes vs. BBN:** Naïve Bayes forces a fixed star graph (class → every feature, zero inter-feature edges). BBN allows arbitrary acyclic dependencies between variables, so it captures richer domain structure at the cost of larger CPTs and harder inference/learning.

---

## Part I — Expectation-Maximization (EM) Algorithm

When data contains **latent (unobserved) variables** (e.g., which Gaussian cluster generated each point), direct MLE cannot be solved in closed form. **EM** alternates two steps to monotonically increase log-likelihood:

```mermaid
flowchart LR
    accTitle: Expectation-Maximization iterative loop
    accDescr: Initialize parameters theta, run E-step to compute posterior responsibilities of latent variables, run M-step to update parameters by weighted MLE, and repeat until convergence.
    I["Initialize θ⁰<br/>(μ, σ², π)"] --> E["E-Step<br/>Compute responsibilities<br/>rᵢₖ = P(zᵢ=k | xᵢ, θ)"]
    E --> M["M-Step<br/>Update θ by maximizing<br/>expected log-likelihood"]
    M --> C{"Converged?"}
    C -->|No| E
    C -->|Yes| Out["Return θ* (local optimum)"]
```

### Worked 1D 2-Gaussian EM — 1 complete iteration

Data: $x = \{1, 2, 5, 6\}$. Initial parameters: $\mu_1 = 1.5, \mu_2 = 5.5, \sigma_1 = \sigma_2 = 1.0, \pi_1 = \pi_2 = 0.5$.
Using $\mathcal{N}(x \mid \mu, \sigma) = \frac{1}{\sqrt{2\pi}\sigma}\exp\!\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$:

**E-Step:** $r_{ik} = \frac{\pi_k \mathcal{N}(x_i \mid \mu_k, \sigma_k)}{\sum_{j=1}^2 \pi_j \mathcal{N}(x_i \mid \mu_j, \sigma_j)}$:
- $x=1$: $r_{i1} = 0.999955$, $r_{i2} = 0.000045$
- $x=2$: $r_{i1} = 0.997527$, $r_{i2} = 0.002473$
- $x=5$: $r_{i1} = 0.002473$, $r_{i2} = 0.997527$
- $x=6$: $r_{i1} = 0.000045$, $r_{i2} = 0.999955$

**M-Step:** Effective counts $N_1 = \sum r_{i1} = 2.0000$, $N_2 = \sum r_{i2} = 2.0000$:
- $\mu_1' = \frac{\sum r_{i1} x_i}{N_1} = \mathbf{1.5038}$, $\mu_2' = \mathbf{5.4962}$.
- $\sigma_1'^2 = \frac{\sum r_{i1}(x_i - \mu_1')^2}{N_1} = \mathbf{0.2653}$, $\sigma_2'^2 = \mathbf{0.2653}$.
- $\pi_1' = \frac{N_1}{4} = \mathbf{0.5000}$, $\pi_2' = \mathbf{0.5000}$.

> [!warning] No global-optimum guarantee
> EM is sensitive to initialization and only guarantees convergence to a **local maximum** (or saddle point) of the log-likelihood. In practice, run multiple random restarts and keep the solution with the highest log-likelihood.

---

## Part J — Support Vector Machine (SVM)

### 1. Geometric intuition & margin derivation

For linearly separable data with labels $y_i \in \{-1, +1\}$, infinitely many lines separate the two classes. **SVM** picks the unique **maximum-margin hyperplane** $\mathbf{w}^T\mathbf{x} + b = 0$ that maximizes the safety corridor (margin) to the nearest training points — the **support vectors**.

Because scaling $(\mathbf{w}, b)$ by any positive constant leaves the plane unchanged, we impose the **canonical scaling convention**: the closest points satisfy $|\mathbf{w}^T\mathbf{x}_i + b| = 1$. Thus the two support hyperplanes are $\mathbf{w}^T\mathbf{x} + b = +1$ and $\mathbf{w}^T\mathbf{x} + b = -1$.

The perpendicular distance between them (the **total margin width**) is:
$$\text{Margin width} = \frac{|(+1) - (-1)|}{\|\mathbf{w}\|} = \boxed{\frac{2}{\|\mathbf{w}\|}}$$
*(Only valid under the canonical scaling $|\mathbf{w}^T\mathbf{x}_s + b| = 1$!)*

- **Functional margin:** $y_i(\mathbf{w}^T\mathbf{x}_i + b)$.
- **Geometric margin:** $\frac{y_i(\mathbf{w}^T\mathbf{x}_i + b)}{\|\mathbf{w}\|}$.

### 2. Hard-margin vs. Soft-margin SVM

- **Hard-margin SVM** *(requires perfect linear separability)*:
  $$\min_{\mathbf{w}, b} \frac{1}{2}\|\mathbf{w}\|^2 \quad \text{subject to } y_i(\mathbf{w}^T\mathbf{x}_i + b) \ge 1 \ \forall i$$
- **Soft-margin SVM** *(real noisy/overlapping data)*: introduces non-negative **slack variables** $\xi_i \ge 0$ and regularization parameter $C > 0$:
  $$\min_{\mathbf{w}, b, \boldsymbol{\xi}} \frac{1}{2}\|\mathbf{w}\|^2 + C\sum_{i=1}^n \xi_i \quad \text{subject to } y_i(\mathbf{w}^T\mathbf{x}_i + b) \ge 1 - \xi_i, \ \xi_i \ge 0$$
  - **Large $C$:** Heavy penalty for violations → narrower margin, risks **overfitting**.
  - **Small $C$:** More tolerant of margin violations → wider margin, stronger regularization, risks **underfitting** if too small.

### 3. Worked 2D numerical example

Hyperplane $x_1 + x_2 - 3 = 0$, so $\mathbf{w} = [1, 1]^T$, $b = -3$, $\|\mathbf{w}\| = \sqrt{2} \approx 1.4142$.
- Positive points: `(2,2)` gives $+1$ *(support vector, dist $= 0.7071$)*; `(3,2)` gives $+2$ *(dist $= 1.4142$)*.
- Negative points: `(1,1)` gives $-1$ *(support vector, dist $= 0.7071$)*; `(0,1)` gives $-2$ *(dist $= 1.4142$)*.
- **Margin width:** $2 / \sqrt{2} = \sqrt{2} \approx \mathbf{1.4142}$.
- **Classify new point `(2.5, 1.5)`:** $2.5 + 1.5 - 3 = +1.0 > 0 \implies$ **Class +1**.

![SVM Maximum Margin & RBF Nonlinear Boundary](../../Resources/Attachments/BCS055/ml-u02-svm-margin.svg)

---

## Part K — SVM Kernels & the Kernel Trick

When classes cannot be separated by a straight line (e.g., concentric circles), we conceptually map inputs $\mathbf{x} \mapsto \phi(\mathbf{x})$ into a higher-dimensional space where a linear hyperplane exists. Because SVM's dual formulation only needs **inner products** $\phi(\mathbf{x})^T\phi(\mathbf{z})$, the **kernel trick** computes $K(\mathbf{x}, \mathbf{z}) = \phi(\mathbf{x})^T\phi(\mathbf{z})$ **directly without explicitly constructing the high-dimensional feature vectors**.

| Kernel | Formula | Key Parameters | Numerical for $\mathbf{x}=(1,2), \mathbf{z}=(3,1)$ |
| --- | --- | --- | --- |
| **Linear** | $K(\mathbf{x}, \mathbf{z}) = \mathbf{x}^T\mathbf{z}$ | None ($C$ only) | $1(3) + 2(1) = \mathbf{5.0}$ |
| **Polynomial** | $K(\mathbf{x}, \mathbf{z}) = (\mathbf{x}^T\mathbf{z} + c)^d$ | Degree $d$, offset $c$ | $(5 + 1)^2 = \mathbf{36.0}$ *(for $c=1, d=2$)* |
| **Gaussian (RBF)** | $K(\mathbf{x}, \mathbf{z}) = \exp(-\gamma \|\mathbf{x} - \mathbf{z}\|^2)$ | Width $\gamma = \frac{1}{2\sigma^2} > 0$ | $\|\mathbf{x}-\mathbf{z}\|^2 = 5$; $\exp(-0.5 \times 5) = \mathbf{0.0821}$ *(for $\gamma=0.5$)* |

- **Effect of $\gamma$ in RBF:** Large $\gamma$ = narrow, local similarity bell → jagged, high-variance boundary (overfitting risk). Small $\gamma$ = wide, smooth influence → gentler, lower-variance boundary (underfitting risk).

---

## Part L — SVM Properties, Issues & Comparison

- **Strengths:** Strong generalization via margin maximization; effective in high dimensions (e.g., text, genomics); sparse model (depends only on support vectors); convex global optimum.
- **Issues / Limitations:** **Requires feature scaling** (unscaled features distort distances & margins); sensitive to kernel and $(C, \gamma)$ tuning; high training cost on very large datasets (roughly $O(n^2)$–$O(n^3)$ for standard kernel solvers); outputs signed scores rather than calibrated probabilities directly; sensitive to class imbalance; harder to interpret with nonlinear kernels.

| Aspect | Logistic Regression | SVM |
| --- | --- | --- |
| Objective | Maximize log-likelihood (BCE loss) | Maximize margin (hinge loss + L2) |
| Boundary driven by | All training points | Support vectors only |
| Outputs | Well-calibrated probabilities | Signed distances (calibration needs extra step) |
| Nonlinear handling | Manual feature engineering | Built-in kernels (Poly, RBF) |

**Verified PYQs:** 2024–25 Q1(d) — 2m (*decision surface*); 2025–26 Q1(e) — 2m (*define SVM*); 2025–26 Q2(d) — 7m (*properties and issues of SVM*); 2023–24 KCS055 Q1(c) — 2m & Q4(a) — 10m (*hyperplane & kernels*).

---

### Runnable Python Verification (NumPy)

```python
import math
import numpy as np

# 1. Linear regression (OLS + normal equation cross-check)
x = np.array([1, 2, 3, 4, 5], dtype=float)
y = np.array([3, 5, 6, 9, 12], dtype=float)
X = np.column_stack([x, np.ones_like(x)])
w, b = np.linalg.inv(X.T @ X) @ X.T @ y
print(f"OLS: w={w:.4f}, b={b:.4f}, pred(6)={w*6+b:.4f}, MSE={np.mean((y-(w*x+b))**2):.4f}")

# 2. Logistic regression score & BCE
z = 0.8 * 2.0 + 0.5 * 1.0 - 1.5
p = 1.0 / (1.0 + math.exp(-z))
print(f"LogReg: z={z:.4f}, p={p:.6f}, BCE(y=1)={-math.log(p):.6f}")

# 3. 2024-25 Q4(a) Play Tennis Naive Bayes (alpha=0 and alpha=1)
rows = [
    ("Sunny", "Hot", "High", "Weak", "No"),
    ("Overcast", "Hot", "High", "Weak", "Yes"),
    ("Rainy", "Cool", "Normal", "Weak", "No"),
    ("Overcast", "Cool", "Normal", "Strong", "Yes"),
    ("Rainy", "Mild", "Normal", "Weak", "Yes"),
    ("Sunny", "Mild", "Normal", "Strong", "No"),
    ("Overcast", "Mild", "High", "Strong", "Yes"),
    ("Overcast", "Hot", "Normal", "Weak", "No"),
]
domains = [3, 3, 2, 2]
query = ("Sunny", "Cool", "High", "Strong")
for alpha in [0, 1]:
    sc = {}
    for cls in ["Yes", "No"]:
        sub = [r for r in rows if r[4] == cls]
        val = len(sub) / len(rows)
        for j, qv in enumerate(query):
            cnt = sum(1 for r in sub if r[j] == qv)
            val *= (cnt + alpha) / (len(sub) + alpha * domains[j])
        sc[cls] = val
    print(f"NB (alpha={alpha}): Yes={sc['Yes']:.8f}, No={sc['No']:.8f}")

# 4. SVM margin & kernels
w_s = np.array([1.0, 1.0])
xk, zk = np.array([1.0, 2.0]), np.array([3.0, 1.0])
print(f"SVM margin={2/np.linalg.norm(w_s):.4f} | K_lin={xk@zk}, K_poly={(xk@zk+1)**2}, K_rbf={math.exp(-0.5*np.sum((xk-zk)**2)):.6f}")
```

---

## End-of-Unit Revision & Exam Preparation

### 1. Quick revision summary
- **OLS** minimizes SSE in closed form; **Logistic Regression** maps $z$ through sigmoid to classify via BCE.
- **Bayes' theorem** combines prior and likelihood into posterior; **MAP** picks one hypothesis, **BOC** averages all hypotheses, **Naïve Bayes** assumes conditional independence given class.
- **Laplace smoothing** stops unseen feature values from zeroing out the entire posterior product.
- **BBN** is a DAG factorizing joint distributions with CPTs; **EM** alternates E-step (responsibilities) and M-step (weighted MLE) for latent variables.
- **SVM** maximizes margin $2/\|\mathbf{w}\|$ (canonical scaling); **kernels** compute inner products in transformed spaces implicitly.

### 2. Formula reference table

| Concept | Formula |
| --- | --- |
| Simple OLS slope & intercept | $w = \frac{n\sum xy - \sum x \sum y}{n\sum x^2 - (\sum x)^2}$, $b = \bar{y} - w\bar{x}$ |
| Normal equation | $\boldsymbol{\theta} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y}$ |
| Sigmoid & derivative | $\sigma(z) = \frac{1}{1+e^{-z}}$, $\sigma'(z) = \sigma(z)(1-\sigma(z))$ |
| BCE loss & gradient | $L = -[y\ln p + (1-y)\ln(1-p)]$, $\frac{\partial L}{\partial z} = p - y$ |
| Bayes' theorem | $P(H \mid D) = \frac{P(D \mid H)P(H)}{P(D)}$ |
| Laplace-smoothed NB | $\hat{P}(x_j = v \mid C) = \frac{\text{count}(v, C) + \alpha}{\text{count}(C) + \alpha K_j}$ |
| SVM margin (canonical) | $2 / \|\mathbf{w}\|$ |
| RBF kernel | $\exp(-\gamma \|\mathbf{x} - \mathbf{z}\|^2)$ |

### 3. Important comparisons
- Linear vs. Logistic Regression (Part B.3).
- MAP vs. Bayes Optimal Classifier vs. Naïve Bayes (Part F table).
- Naïve Bayes vs. Bayesian Belief Network (Part H).
- SVM vs. Logistic Regression (Part L table).

### 4. Short-answer questions (2 marks)
1. **[Verified PYQ: 2024–25, Q1(c)]** Explain the role of the sigmoid function in logistic regression.
2. **[Verified PYQ: 2025–26, Q1(c)]** State any two applications of Logistic Regression.
3. **[Verified PYQ: 2024–25, Q1(d)]** What is the significance of the decision surface in SVM?
4. **[Verified PYQ: 2025–26, Q1(e)]** Define Support Vector Machine (SVM).
5. **[Practice]** Why is Laplace smoothing required in Naïve Bayes?

### 5. Long-answer questions (7 marks)
1. **[Verified PYQ: 2025–26, Q2(b)]** Describe Linear Regression and its assumptions.
2. **[Verified PYQ: 2024–25, Q2(b)]** Explore the difference between Simple and Multiple Linear Regression.
3. **[Verified PYQ: 2025–26, Q2(c)]** Explain the Naïve Bayes classifier with a suitable example.
4. **[Verified PYQ: 2025–26, Q2(d)]** Discuss the properties and issues of Support Vector Machines.
5. **[Practice]** Explain the Expectation-Maximization (EM) algorithm with its E-step, M-step, and convergence limitation.

### 6. Numerical practice (Levels 1–3)

- **Level 1:** Fit simple OLS to $(1, 2), (2, 4), (3, 5), (4, 7)$ and predict $y$ at $x = 5$.
- **Level 2:** For $\mathbf{x} = (2, 0)$ and $\mathbf{z} = (0, 2)$, compute Linear, Polynomial ($c=1, d=2$), and Gaussian RBF ($\gamma = 0.25$) kernel values.
- **Level 3:** A test for a defect affecting $P(D)=0.02$ has $P(+ \mid D)=0.90$ and $P(+ \mid \neg D)=0.10$. Find $P(D \mid +)$.

> [!tip]- Check your answers
> - **Level 1:** $\sum x = 10, \sum y = 18, \sum x^2 = 30, \sum xy = 53 \implies w = \frac{4(53)-180}{4(30)-100} = \frac{32}{20} = 1.6$; $b = \frac{18-16}{4} = 0.5$. At $x=5$: $\hat{y} = 8.5$.
> - **Level 2:** $\mathbf{x}^T\mathbf{z} = 0 \implies$ Linear $= 0$; Poly $= (0+1)^2 = 1$; $\|\mathbf{x}-\mathbf{z}\|^2 = 8 \implies$ RBF $= e^{-0.25 \times 8} = e^{-2} \approx 0.1353$.
> - **Level 3:** $P(+) = (0.02)(0.90) + (0.98)(0.10) = 0.018 + 0.098 = 0.116$. $P(D \mid +) = 0.018 / 0.116 \approx 0.1552$ (15.52%).

### 7. Common misconceptions
- *"Logistic Regression is a regression algorithm."* → False; it is a **classification** algorithm predicting class probabilities.
- *"Naïve Bayes assumes features are completely independent."* → False; it assumes **conditional independence given the class label**.
- *"Bayes Optimal Classifier and Naïve Bayes are the same."* → False; BOC averages over all hypotheses weighted by posterior; Naïve Bayes is a specific feature-independence model.
- *"The kernel trick explicitly computes all high-dimensional features."* → False; it computes the inner product directly in input space.
- *"EM always finds the global maximum likelihood."* → False; it converges only to a local optimum depending on initialization.

### 8. Active recall prompts
1. Derive $w$ and $b$ for simple OLS starting from $J(w,b) = \sum (y_i - wx_i - b)^2$.
2. Show why $\frac{\partial}{\partial z}\text{BCE}(y, \sigma(z)) = p - y$.
3. Explain why `Outlook=Sunny | Play=Yes` broke raw Naïve Bayes in 2024–25 Q4(a).
4. Explain geometrically why maximizing $2/\|\mathbf{w}\|$ equals minimizing $\frac{1}{2}\|\mathbf{w}\|^2$.

### 9. Self-assessment checklist
- [ ] I can derive OLS slope/intercept and solve a 4–5 point regression numerical accurately.
- [ ] I can compute sigmoid probability, BCE loss, and threshold-shifted predictions.
- [ ] I can apply Bayes' theorem (base-rate trap) and solve Play Tennis Naïve Bayes with and without Laplace smoothing.
- [ ] I can factorize a BBN joint distribution and run one EM E-step/M-step.
- [ ] I can derive SVM margin width, explain $C$ and $\gamma$, and evaluate Linear/Poly/RBF kernels.

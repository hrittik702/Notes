---
type: unit
course: Machine Learning Techniques
course_code: BCS055
unit: 3
priority: Critical
status: active
tags:
  - machine-learning
  - bcs055
  - unit-3
aliases:
  - ML Unit III
  - BCS055 Unit III
---

# Unit III — Decision Trees and Instance-Based Learning

**Preparation priority: Critical (25% suggested study share).** This unit pairs two intuitive, non-parametric paradigms: **Decision Trees (ID3, Entropy, Information Gain, Pruning)** and **Instance-Based Learning (k-NN, LWR, RBF Networks, Case-Based Learning)**. Expect both a numerical **Entropy / Information Gain / ID3** question and conceptual questions on **inductive bias**, **overfitting**, **k-NN**, and **LWR**.

> [!info] Syllabus scope (AKTU BCS055, printed p. 14)
> **Decision Tree Learning:** Decision tree learning algorithm, Inductive bias, Inductive inference with decision trees, Entropy and information theory, Information gain, ID-3 Algorithm, Issues in Decision tree learning. **Instance-Based Learning:** k-Nearest Neighbour Learning, Locally Weighted Regression, Radial basis function networks, Case-based learning.

---

## Part A — Decision Tree Fundamentals

A **decision tree** represents a learned function as a hierarchy of attribute tests:
- **Internal node:** Tests a single attribute (e.g., `Outlook?`).
- **Branch:** One outcome/value of that test (e.g., `Sunny`, `Overcast`, `Rainy`).
- **Leaf node:** Final predicted class label (or continuous value for regression trees).

**When decision trees are especially suitable:**
- Instances are represented as attribute–value pairs.
- Target function has discrete output values (classification).
- Human-readable **if–then rules** are required (e.g., medical triage, loan approval).
- Data may contain missing values or mixed categorical/numerical features.
- Disjunctive (OR-of-ANDs) concepts are needed.

**Core greedy top-down idea:** Start with all training examples at the root. Pick the *single most informative attribute* to split the data into purer subsets. Recurse on each subset until a stopping rule holds (pure node, no attributes left, or pruning threshold).

**Verified PYQs:** 2023–24 KCS055 Q1(f) — 2m (*problems suitable for decision trees*); Q5(a) — 10m (*working of decision trees*).

---

## Part B — Inductive Bias & Inductive Inference

Any learner that generalizes beyond seen examples must rely on an **inductive bias** — assumptions favoring certain hypotheses over others.

- **ID3's approximate inductive bias:** *Shorter trees are preferred over longer trees*, and *trees placing attributes with highest Information Gain near the root are preferred* (a heuristic expression of **Occam's razor** — prefer the simplest hypothesis fitting the data).
- **Preference bias vs. Restriction bias:**
  - **Restriction bias** (*e.g., Candidate Elimination*): Limits the **hypothesis space $\mathcal{H}$** itself (only conjunctions allowed), then searches completely inside it.
  - **Preference bias** (*e.g., ID3*): Uses a **complete** hypothesis space (decision trees can represent *any* finite discrete Boolean function), then uses a **search strategy** (greedy IG) that prefers certain trees over others.

| Aspect | ID3 Decision Trees | Candidate Elimination (Unit II) |
| --- | --- | --- |
| Hypothesis space | Complete (all discrete functions) | Incomplete (conjunctions only) |
| Bias type | **Preference (search) bias** | **Restriction (language) bias** |
| Robustness to noise | Higher (can prune) | Very fragile (single noisy example empties version space) |
| Backtracking | None (greedy; never reconsiders a split) | Maintains full consistent boundary $(S, G)$ |

**Inductive inference:** Moving from specific observed training examples to general rules (each root-to-leaf path is a conjunctive rule `IF (Outlook=Sunny) THEN Play=No`). Because ID3 uses greedy local choices without backtracking, it is **not guaranteed** to find the globally smallest consistent tree.

**Verified PYQ:** 2025–26, Q3(b) — 7 marks (*Discuss inductive bias and inductive inference in decision trees.*).

---

## Part C — Entropy and Information Theory

In information theory, observing a rare event (probability $p$) carries **self-information** $I(p) = -\log_2 p$ bits. **Entropy** $H(S)$ is the *expected* information (or impurity / disorder) needed to specify the class label of a random sample drawn from set $S$:

$$\boxed{H(S) = -\sum_{c=1}^{C} p_c \log_2 p_c}$$
with the convention $0 \log_2 0 = 0$.

- **$H(S) = 0$:** Completely **pure** node (all samples belong to one class).
- **$H(S) = 1$** *(binary classification)*: Maximum **impurity** (50% / 50% split).
- For $C$ classes, maximum entropy is $\log_2 C$ (uniform distribution).

*(Remember: **Entropy ≠ Information Gain**. Entropy measures impurity of a single set; Information Gain measures how much a split **reduces** expected entropy.)*

![Binary Impurity Measures: Entropy vs. Gini vs. Classification Error](../../Resources/Attachments/BCS055/ml-u03-entropy.svg)

**Verified PYQ:** 2025–26, Q1(d) — 2 marks (*What is Entropy in Decision Tree Learning?*).

---

## Part D — Information Gain

Splitting dataset $S$ on attribute $A$ creates disjoint subsets $S_v = \{s \in S \mid A(s) = v\}$. **Information Gain** is the entropy before splitting minus the weighted average entropy after splitting:

$$\boxed{\text{IG}(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)}$$

The attribute with the **highest IG** gives the cleanest immediate separation of classes.

### Verified PYQ numerical — 2024–25, Q5(b) (7 marks)

Dataset with 6 samples:

| Sample | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | 1 | 2 | 1 | 2 | 1 | 2 |
| **B** | 2 | 3 | 3 | 2 | 2 | 3 |
| **Target (T)** | Yes | No | Yes | No | Yes | No |

1. **Entropy before split:** 3 `Yes`, 3 `No`:
   $$H(S) = -\frac{3}{6}\log_2\frac{3}{6} - \frac{3}{6}\log_2\frac{3}{6} = \mathbf{1.0000 \text{ bit}}$$
2. **Split on Attribute A:**
   - $A = 1$: Samples `{1, 3, 5}` → `(3 Yes, 0 No)` → $H(S_{A=1}) = \mathbf{0.0000}$.
   - $A = 2$: Samples `{2, 4, 6}` → `(0 Yes, 3 No)` → $H(S_{A=2}) = \mathbf{0.0000}$.
   - Weighted entropy after split: $\frac{3}{6}(0) + \frac{3}{6}(0) = \mathbf{0.0000}$.
   - $\text{IG}(S, A) = 1.0000 - 0.0000 = \mathbf{1.0000 \text{ bit}}$.
3. **Split on Attribute B:**
   - $B = 2$: Samples `{1, 4, 5}` → `(2 Yes, 1 No)` → $H(S_{B=2}) = -\frac{2}{3}\log_2\frac{2}{3} - \frac{1}{3}\log_2\frac{1}{3} = \mathbf{0.9183}$.
   - $B = 3$: Samples `{2, 3, 6}` → `(1 Yes, 2 No)` → $H(S_{B=3}) = \mathbf{0.9183}$.
   - Weighted entropy after split: $\frac{3}{6}(0.9183) + \frac{3}{6}(0.9183) = \mathbf{0.9183}$.
   - $\text{IG}(S, B) = 1.0000 - 0.9183 = \mathbf{0.0817 \text{ bit}}$.
4. **Conclusion:** **Attribute A** gives the highest Information Gain ($1.0000 > 0.0817$) and splits the dataset perfectly in a single step!

---

## Part E — The ID3 Algorithm

### 1. Algorithm steps (pseudocode)

```text
ID3(Examples, TargetAttr, Attributes):
  1. Create a root node.
  2. If all Examples share the same class c: return leaf labeled c.
  3. If Attributes is empty: return leaf with most common class in Examples.
  4. Otherwise:
       a. Compute IG(Examples, A) for every A in Attributes.
       b. Pick A* = argmax IG(Examples, A).
       c. Label root node with test attribute A*.
       d. For each possible value v of A*:
            - Let Examples_v = subset of Examples with A* = v.
            - If Examples_v is empty: attach leaf with majority class of Examples.
            - Else: attach subtree ID3(Examples_v, TargetAttr, Attributes \ {A*}).
  5. Return root.
```

### 2. Complete worked ID3 trace on the 8-row Play Tennis dataset

We reuse the **exact same 8-row dataset from Unit II (2024–25 Q4a)** so you can compare ID3 and Naïve Bayes head-to-head:
4 `Yes` (Days 2, 4, 5, 7), 4 `No` (Days 1, 3, 6, 8) $\implies H(S) = \mathbf{1.0000}$.

**Root node ($n = 8$, $H = 1.0000$):**
- **Outlook:** `Overcast` (4: 3Y, 1N; $H=0.8113$), `Rainy` (2: 1Y, 1N; $H=1.0$), `Sunny` (2: 0Y, 2N; $H=0.0$).
  $$\text{IG}(S, \text{Outlook}) = 1.0 - \left[\frac{4}{8}(0.8113) + \frac{2}{8}(1.0) + \frac{2}{8}(0.0)\right] = \mathbf{0.3444}$$
- **Temp:** $\text{IG} = \mathbf{0.0613}$
- **Humidity:** $\text{IG} = \mathbf{0.0488}$
- **Wind:** $\text{IG} = \mathbf{0.0488}$
- **Winner at Root: `Outlook`**.

**Branch 1 — `Outlook = Sunny` (Days 1, 6):** 0Y, 2N → **Pure LEAF: `No`**.

**Branch 2 — `Outlook = Rainy` (Days 3, 5):** 1Y (Mild), 1N (Cool) → $H = 1.0$.
- `Temp` splits cleanly ($\text{IG} = 1.0$); `Humidity` and `Wind` give `IG = 0.0`.
- `Temp = Cool` → **LEAF: `No`**; `Temp = Mild` → **LEAF: `Yes`**.

**Branch 3 — `Outlook = Overcast` (Days 2, 4, 7, 8):** 3Y, 1N → $H = 0.8113$.
- `Temp`, `Humidity`, and `Wind` all tie at $\text{IG} = 0.3113$! Breaking ties alphabetically selects **`Temp`**:
  - `Temp = Cool` (Day 4: Y) → **LEAF: `Yes`**.
  - `Temp = Mild` (Day 7: Y) → **LEAF: `Yes`**.
  - `Temp = Hot` (Days 2: High/Y, 8: Normal/N; $H = 1.0$) → split on `Humidity` ($\text{IG} = 1.0$):
    - `Humidity = High` → **LEAF: `Yes`**.
    - `Humidity = Normal` → **LEAF: `No`**.

```mermaid
flowchart TB
    accTitle: Complete ID3 decision tree for 8-row Play Tennis dataset
    accDescr: Root splits on Outlook. Sunny leads directly to leaf No. Rainy splits on Temp into Cool leaf No and Mild leaf Yes. Overcast splits on Temp into Cool leaf Yes, Mild leaf Yes, and Hot which splits on Humidity into High leaf Yes and Normal leaf No.
    R["Outlook?"] -->|Sunny| L1(["No (n=2)"])
    R -->|Rainy| T1["Temp?"]
    R -->|Overcast| T2["Temp?"]
    T1 -->|Cool| L2(["No (n=1)"])
    T1 -->|Mild| L3(["Yes (n=1)"])
    T2 -->|Cool| L4(["Yes (n=1)"])
    T2 -->|Mild| L5(["Yes (n=1)"])
    T2 -->|Hot| H1["Humidity?"]
    H1 -->|High| L6(["Yes (n=1)"])
    H1 -->|Normal| L7(["No (n=1)"])
```

**Test query `{Outlook=Sunny, Temp=Cool, Humidity=High, Wind=Strong}`:**
Follows `Outlook = Sunny` immediately → **Predicts `No`** *(agreeing with Unit II Naïve Bayes!)*.

**Verified PYQs:** 2024–25 Q2(c) — 7m (*illustrate ID3 steps*); 2025–26 Q3(a) — 7m (*explain ID3 algorithm*).

---

## Part F — Issues in Decision Tree Learning & Extensions

| Issue | Problem | Standard Solution |
| --- | --- | --- |
| **Overfitting** | Deep tree memorizes noise & tiny subsets (high train accuracy, poor test accuracy) | **Pre-pruning** (stop early via max depth / min samples / min gain) and **Post-pruning** (grow full tree, prune subtrees reducing validation error, e.g., reduced-error pruning) |
| **Multi-valued attribute bias** | IG unfairly favors attributes with many unique values (e.g., `Day_ID`, `Roll_No`) producing pure 1-row leaves | Use **Gain Ratio (C4.5)** which penalizes high-branching splits by `SplitInfo` |
| **Continuous attributes** | ID3 expects discrete categories | Sort values and test binary thresholds $A \le \theta$ at midpoints between class changes |
| **Missing attribute values** | Cannot route sample down one branch | Impute mode/median, send sample fractionally down branches, or use surrogate splits |
| **Unequal feature/error costs** | Some tests are expensive or false negatives costlier | Cost-sensitive splitting & weighted error penalties |

### Information Gain vs. Gain Ratio vs. Gini Index

- **Gain Ratio (used by C4.5):**
  $$\text{SplitInfo}(S, A) = -\sum_v \frac{|S_v|}{|S|}\log_2 \frac{|S_v|}{|S|}, \qquad \text{GainRatio}(S, A) = \frac{\text{IG}(S, A)}{\text{SplitInfo}(S, A)}$$
  On the 8-row Play Tennis root: `Outlook` has $\text{IG}=0.3444, \text{SplitInfo}=1.5000 \implies \text{GR}=\mathbf{0.2296}$ (still #1); `Temp` has $\text{IG}=0.0613, \text{SplitInfo}=1.5613 \implies \text{GR}=0.0392$.
- **Gini Impurity (used by CART):**
  $$\text{Gini}(S) = 1 - \sum_{c=1}^C p_c^2$$
  No logarithm needed (faster to compute); produces strictly **binary** splits.

> [!note] Library note (conceptual)
> Standard Python libraries such as `scikit-learn`'s `DecisionTreeClassifier` implement an optimized version of **CART** (binary splits, Gini or Entropy), **not** classic multi-way ID3. *(No `scikit-learn` code is executed in these notes.)*

| Feature | ID3 | C4.5 | CART |
| --- | --- | --- | --- |
| Split criterion | Information Gain | Gain Ratio | Gini Impurity (or Entropy / MSE) |
| Branching | Multi-way | Multi-way (binary for continuous) | **Binary only** |
| Continuous features | Not native | Yes | Yes |
| Missing values | Not native | Yes (fractional) | Yes (surrogates / missing handling) |
| Pruning | None built-in | Error-based pruning | Cost-complexity pruning |
| Task type | Classification | Classification | Classification & Regression |

**Verified PYQs:** 2024–25 Q1(e) — 2m (*overfitting in DT & avoidance*); 2023–24 KCS055 Q1(b) — 2m (*over/underfitting in DT*) & Q2(c) — 10m (*compare IG, Gain Ratio, Gini Index*).

---

## Part G — Lazy vs. Eager Learning

| Aspect | Eager Learning *(e.g., Linear/Log Reg, DT, SVM, MLP)* | Lazy Learning *(e.g., k-NN, LWR, CBR)* |
| --- | --- | --- |
| **When it builds model** | During training, *before* seeing test queries | Delays generalization until a test query arrives |
| **Training time** | Higher (fits global parameters/rules) | Negligible / $O(1)$ (mostly stores data) |
| **Prediction time** | Fast (evaluates compact model) | Slow ($O(n \cdot d)$ brute-force search over stored data) |
| **Memory** | Stores compact parameters | Must store the training dataset |
| **Decision function** | Single global approximation | Different **local** approximation per query |

**Verified PYQ:** 2023–24 KCS055 Q1(h) — 2m (*Lazy vs. Eager learning*).

---

## Part H — k-Nearest Neighbour (k-NN) Learning

**Core idea:** Store all training examples. Given a new query $\mathbf{x}_q$, find the $k$ closest stored points using a distance metric, then:
- **Classification:** Majority vote among the $k$ neighbours (optionally distance-weighted $w_i = 1/d_i^2$).
- **Regression:** Average (or weighted average) of their target values $y_i$.

**Common distance metrics:**
- **Euclidean ($L_2$):** $d(\mathbf{x}, \mathbf{z}) = \sqrt{\sum_j (x_j - z_j)^2}$
- **Manhattan ($L_1$):** $d(\mathbf{x}, \mathbf{z}) = \sum_j |x_j - z_j|$
- **Minkowski ($L_p$):** $\left(\sum_j |x_j - z_j|^p\right)^{1/p}$

### Worked 2D numerical example

Training points: `(1,2): A, y=10`, `(2,3): A, y=14`, `(3,1): B, y=22`, `(6,5): B, y=30`, `(7,7): B, y=36`.
Query: **$\mathbf{x}_q = (2.5, 2.0)$**, **$k = 3$**.

| Point | Class | $y$ | Euclidean Distance to $(2.5, 2.0)$ | In Top $k=3$? |
| --- | :---: | ---: | ---: | :---: |
| `(2, 3)` | A | 14 | $\sqrt{0.5^2 + 1^2} = \mathbf{1.1180}$ | Yes (#1) |
| `(3, 1)` | B | 22 | $\sqrt{0.5^2 + (-1)^2} = \mathbf{1.1180}$ | Yes (#2) |
| `(1, 2)` | A | 10 | $\sqrt{1.5^2 + 0^2} = \mathbf{1.5000}$ | Yes (#3) |
| `(6, 5)` | B | 30 | $\sqrt{3.5^2 + 3^2} = 4.6098$ | No |
| `(7, 7)` | B | 36 | $\sqrt{4.5^2 + 5^2} = 6.7268$ | No |

- **k-NN Classification ($k=3$):** Votes are `{A, B, A}` → **Class A** (2 vs. 1).
- **k-NN Regression ($k=3$):** $\hat{y} = \frac{14 + 22 + 10}{3} = \mathbf{15.3333}$.

**Choosing $k$:** Small $k$ (e.g., $k=1$) → noisy, high-variance boundaries (**overfitting**). Large $k$ → overly smooth boundaries (**underfitting**). For binary classification, pick **odd $k$** to reduce ties.

**Limitations:** **Feature scaling is mandatory** (a feature in `[0, 10000]` swamps one in `[0, 1]`); slow prediction on large datasets; high memory usage; **curse of dimensionality** (in high $d$, distances between points become nearly uniform); sensitive to irrelevant features and class imbalance.

![k-NN Classification & Locally Weighted Regression](../../Resources/Attachments/BCS055/ml-u03-knn-lwr.svg)

**Verified PYQs:** 2025–26 Q2(e) — 7m (*k-NN algorithm and its limitations*); 2023–24 KCS055 Q5(b) — 10m (*k-NN classification example*).

---

## Part I — Locally Weighted Regression (LWR)

Instead of fitting one global straight line to the entire dataset (like Unit II OLS), **Locally Weighted Regression** fits a *separate weighted linear regression centered around each query point $\mathbf{x}_q$*, giving nearby points high weight and distant points near-zero weight.

Minimize the weighted squared error:
$$J(\boldsymbol{\theta}) = \sum_{i=1}^n w_i(\mathbf{x}_q)\big(y_i - \boldsymbol{\theta}^T\mathbf{x}_i\big)^2$$
with Gaussian kernel weights:
$$w_i(\mathbf{x}_q) = \exp\!\left(-\frac{\|\mathbf{x}_i - \mathbf{x}_q\|^2}{2\tau^2}\right)$$
where **bandwidth $\tau > 0$** controls locality (small $\tau$ = tight local fit / high variance; large $\tau$ = approaches global OLS / high bias). Closed-form solution:
$$\boldsymbol{\theta} = (\mathbf{X}^T \mathbf{W} \mathbf{X})^{-1}\mathbf{X}^T \mathbf{W} \mathbf{y}, \qquad \mathbf{W} = \text{diag}(w_1, \dots, w_n)$$

**Worked numerical ($\mathbf{x}_q = 2.5, \tau = 1.5$):**
Data: `(1, 1.0), (2, 2.1), (3, 2.8), (4, 3.2), (5, 5.5)`.
- Weights: $w = [0.6065,\ 0.9460,\ 0.9460,\ 0.6065,\ 0.2494]$ (notice `(5, 5.5)` is down-weighted to 0.25!).
- Weighted OLS parameters: $\theta_1 = \mathbf{0.8981}$ (slope), $\theta_0 = \mathbf{0.1381}$ (intercept).
- Prediction at $x_q = 2.5$: $\hat{y} = 0.8981(2.5) + 0.1381 = \mathbf{2.3833}$ (see right plot above).

**Practical applications:** Smooth nonlinear sensor calibration, robotic kinematics/dynamics modeling, local terrain elevation interpolation.

**Verified PYQ:** 2024–25, Q5(a) — 7 marks (*Describe LWR, how it differs from traditional regression, and its practical applications.*).

---

## Part J — Radial Basis Function (RBF) Networks

An **RBF network** is a **3-layer feed-forward neural network** (input → one hidden RBF layer → linear output layer):
1. Each hidden neuron $j$ has a **prototype center $\mathbf{c}_j$** and width $\sigma_j$, computing local Gaussian activation:
   $$\phi_j(\mathbf{x}) = \exp\!\left(-\frac{\|\mathbf{x} - \mathbf{c}_j\|^2}{2\sigma_j^2}\right)$$
2. The output layer computes a weighted linear sum:
   $$\hat{y}(\mathbf{x}) = \sum_{j=1}^M w_j \phi_j(\mathbf{x}) + b$$

```mermaid
flowchart LR
    accTitle: Radial Basis Function network architecture
    accDescr: Input vector x feeds into hidden neurons computing Gaussian radial distance activations around prototype centers c1..cM, which combine linearly to produce output y-hat.
    X["Input x"] --> P1["RBF Neuron 1<br/>φ₁(x) = exp(-‖x−c₁‖²/2σ²)"]
    X --> P2["RBF Neuron 2<br/>φ₂(x) = exp(-‖x−c₂‖²/2σ²)"]
    X --> PM["RBF Neuron M<br/>φₘ(x)"]
    P1 -->|w₁| O["Linear Output<br/>ŷ = Σ wⱼφⱼ(x) + b"]
    P2 -->|w₂| O
    PM -->|wₘ| O
```

**Worked forward pass:** Two centers $\mathbf{c}_1 = (0,0)$, $\mathbf{c}_2 = (2,2)$, width $\sigma = 1.5$, weights $w_1 = 1.2$, $w_2 = -0.8$, bias $b = 0.1$, query $\mathbf{x} = (0.5, 0.5)$:
- $\|\mathbf{x}-\mathbf{c}_1\|^2 = 0.5 \implies \phi_1 = e^{-0.5/4.5} = \mathbf{0.8948}$.
- $\|\mathbf{x}-\mathbf{c}_2\|^2 = 4.5 \implies \phi_2 = e^{-4.5/4.5} = \mathbf{0.3679}$.
- $\hat{y} = 1.2(0.8948) - 0.8(0.3679) + 0.1 = \mathbf{0.8795}$.

**Do NOT confuse RBF Networks with SVM RBF Kernel:** An RBF network explicitly picks $M \ll n$ centers (e.g., via K-means) and learns linear output weights via least squares. An SVM with an RBF kernel places kernel evaluations implicitly at the **support vectors** selected by margin maximization.

---

## Part K — Case-Based Learning (CBR)

**Case-Based Reasoning (CBR)** solves new problems by adapting solutions from previously stored, similar **cases** — often structured symbolic records (e.g., medical patient histories, legal precedents, help-desk troubleshooting logs) rather than just raw numeric vectors.

```mermaid
flowchart LR
    accTitle: Case-Based Reasoning 4R cycle
    accDescr: New problem triggers Retrieve from case base, Reuse/adapt the solution, Revise/validate the proposed solution, and Retain the confirmed case back into the case base.
    N["New Problem"] --> R1["1. Retrieve<br/>Most similar past case(s)"]
    R1 --> R2["2. Reuse<br/>Copy or adapt solution"]
    R2 --> R3["3. Revise<br/>Test & repair proposed fix"]
    R3 --> R4["4. Retain<br/>Store verified case"]
    R4 -->|grows memory| CB[("Case Base")]
    CB -.-> R1
```

**Advantages:** Handles complex structured records; easy to explain ("solved similarly to Case #142"); learns incrementally by retaining new cases without full retraining.
**Limitations:** Requires designing good domain similarity metrics and adaptation rules; case base grows over time, slowing retrieval; poor initial coverage when few cases exist.

**Verified PYQ:** 2023–24 KCS055 Q1(e) — 2m (*Explain Case-based learning*).

---

### Runnable Python Verification (NumPy)

```python
import math
import numpy as np

# 1. 2024-25 Q5(b) Entropy & Information Gain
def entropy(labels):
    _, counts = np.unique(labels, return_counts=True)
    probs = counts / counts.sum()
    return float(-np.sum(probs * np.log2(probs)))

A = np.array([1, 2, 1, 2, 1, 2])
B = np.array([2, 3, 3, 2, 2, 3])
T = np.array(["Yes", "No", "Yes", "No", "Yes", "No"])
H_before = entropy(T)
for name, col in [("A", A), ("B", B)]:
    H_after = sum((col == v).mean() * entropy(T[col == v]) for v in np.unique(col))
    print(f"Q5(b) Attr {name}: H_before={H_before:.4f}, H_after={H_after:.4f}, IG={H_before-H_after:.4f}")

# 2. k-NN classification & regression (k=3)
pts = np.array([[1, 2], [2, 3], [3, 1], [6, 5], [7, 7]], dtype=float)
cls = np.array(["A", "A", "B", "B", "B"])
ys = np.array([10.0, 14.0, 22.0, 30.0, 36.0])
q = np.array([2.5, 2.0])
order = np.argsort(np.linalg.norm(pts - q, axis=1))[:3]
print("k-NN top3 classes:", cls[order].tolist(), "mean y:", ys[order].mean().round(4))

# 3. LWR prediction at xq=2.5 (tau=1.5)
xlw = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
ylw = np.array([1.0, 2.1, 2.8, 3.2, 5.5])
xq, tau = 2.5, 1.5
W = np.diag(np.exp(-((xlw - xq) ** 2) / (2 * tau ** 2)))
X = np.column_stack([xlw, np.ones_like(xlw)])
theta = np.linalg.inv(X.T @ W @ X) @ X.T @ W @ ylw
print(f"LWR theta={np.round(theta, 4)}, pred={theta[0]*xq + theta[1]:.4f}")

# 4. RBF network forward pass
xr = np.array([0.5, 0.5])
c1, c2, sig = np.array([0.0, 0.0]), np.array([2.0, 2.0]), 1.5
phi1 = math.exp(-np.sum((xr - c1) ** 2) / (2 * sig ** 2))
phi2 = math.exp(-np.sum((xr - c2) ** 2) / (2 * sig ** 2))
print(f"RBF net: phi1={phi1:.4f}, phi2={phi2:.4f}, y={1.2*phi1 - 0.8*phi2 + 0.1:.4f}")
```

---

## End-of-Unit Revision & Exam Preparation

### 1. Quick revision summary
- **Entropy** measures node impurity ($0$ pure, $1$ balanced binary); **Information Gain** measures entropy reduction from splitting.
- **ID3** builds multi-way trees greedily using highest IG, with **preference bias** toward shorter trees.
- Avoid overfitting via **pre-pruning** / **post-pruning**; fix multi-valued attribute bias using **Gain Ratio (C4.5)**; CART uses binary **Gini** splits.
- **k-NN**, **LWR**, and **CBR** are **lazy learners** (zero/tiny training, slow query-time inference); scaling is critical for distance metrics.
- **RBF networks** combine local Gaussian hidden units with a linear output layer.

### 2. Formula reference table

| Concept | Formula |
| --- | --- |
| Entropy | $H(S) = -\sum_c p_c \log_2 p_c$ |
| Information Gain | $\text{IG}(S, A) = H(S) - \sum_v \frac{\|S_v\|}{\|S\|} H(S_v)$ |
| Gain Ratio (C4.5) | $\text{IG}(S, A) / \text{SplitInfo}(S, A)$ |
| Gini Impurity (CART) | $1 - \sum_c p_c^2$ |
| Euclidean distance | $\sqrt{\sum_j (x_j - z_j)^2}$ |
| LWR Gaussian weight | $w_i = \exp\!\left(-\frac{\|\mathbf{x}_i - \mathbf{x}_q\|^2}{2\tau^2}\right)$ |
| LWR weighted OLS | $\boldsymbol{\theta} = (\mathbf{X}^T\mathbf{W}\mathbf{X})^{-1}\mathbf{X}^T\mathbf{W}\mathbf{y}$ |

### 3. Important comparisons
- ID3 vs. Candidate Elimination (Part B table).
- ID3 vs. C4.5 vs. CART (Part F table).
- Lazy vs. Eager Learning (Part G table).
- RBF Network vs. SVM RBF Kernel (Part J).

### 4. Short-answer questions (2 marks)
1. **[Verified PYQ: 2025–26, Q1(d)]** What is Entropy in Decision Tree Learning?
2. **[Verified PYQ: 2024–25, Q1(e)]** What is overfitting in decision tree learning, and how can it be avoided?
3. **[Verified PYQ: 2023–24 KCS055, Q1(h)]** Differentiate between Lazy and Eager learning.
4. **[Verified PYQ: 2023–24 KCS055, Q1(e)]** Explain Case-based learning.

### 5. Long-answer questions (7 marks)
1. **[Verified PYQ: 2024–25, Q2(c) / 2025–26, Q3(a)]** Explain the ID3 algorithm step by step for Decision Tree learning.
2. **[Verified PYQ: 2025–26, Q3(b)]** Discuss inductive bias and inductive inference in decision trees.
3. **[Verified PYQ: 2025–26, Q2(e)]** Explain the k-Nearest Neighbour (k-NN) algorithm and its limitations.
4. **[Verified PYQ: 2024–25, Q5(a)]** Describe Locally Weighted Regression (LWR), how it differs from traditional regression, and its applications.

### 6. Numerical practice (Levels 1–3)

- **Level 1:** A node has 6 `Yes` and 2 `No` samples. Compute its Entropy $H(S)$ and Gini impurity.
- **Level 2:** Compute the distance and k-NN prediction ($k=3$) for query $(3, 3)$ given `(1,1): -`, `(2,2): -`, `(4,4): +`, `(3,4): +`, `(5,1): -`.
- **Level 3:** Dataset has 4 samples: `(X=0, Y=1, T=Yes)`, `(X=0, Y=0, T=Yes)`, `(X=1, Y=1, T=No)`, `(X=1, Y=0, T=Yes)`. Compute `IG(S, X)` and `IG(S, Y)` to select the ID3 root.

> [!tip]- Check your answers
> - **Level 1:** $p = 0.75, 0.25$. $H(S) = -(0.75\log_2 0.75 + 0.25\log_2 0.25) = \mathbf{0.8113}$ bits. $\text{Gini} = 1 - (0.5625 + 0.0625) = \mathbf{0.3750}$.
> - **Level 2:** Distances to `(3,3)`: `(3,4)` = $1.00$ (+), `(2,2)` = $1.41$ (−), `(4,4)` = $1.41$ (+), `(1,1)` = $2.83$ (−), `(5,1)` = $2.83$ (−). Top 3 = `{+, -, +}` → **Class `+`**.
> - **Level 3:** Total: 3 `Yes`, 1 `No` $\implies H(S) = 0.8113$. Split on `X`: `X=0` (2Y,0N; $H=0$), `X=1` (1Y,1N; $H=1.0$) → $H_{\text{after}}=0.5 \implies \text{IG}(X)=\mathbf{0.3113}$. Split on `Y`: `Y=1` (1Y,1N; $H=1.0$), `Y=0` (2Y,0N; $H=0$) → $\text{IG}(Y)=\mathbf{0.3113}$ (exact tie!).

### 7. Common misconceptions
- *"Entropy and Information Gain are the same thing."* → False; Entropy measures impurity of one set; IG measures the *drop* in weighted entropy after splitting.
- *"Higher IG always means a better attribute."* → False; attributes with many unique IDs inflate IG — use Gain Ratio or exclude IDs.
- *"k-NN learns model weights during `.fit()`."* → False; k-NN is a **lazy** learner that mainly stores training examples.
- *"RBF Networks and SVM RBF kernels are identical."* → False; RBF networks pick $M$ centers and fit linear output weights; SVMs optimize a maximum-margin dual over support vectors.

### 8. Active recall prompts
1. Why is ID3's bias called a *preference bias* rather than a *restriction bias*?
2. Compute `IG(S, A)` for `2024–25 Q5(b)` from memory without peeking.
3. Draw the 4R Case-Based Reasoning cycle.
4. What happens to LWR when bandwidth $\tau \to 0$ vs. $\tau \to \infty$?

### 9. Self-assessment checklist
- [ ] I can compute Entropy, Information Gain, Gain Ratio, and Gini impurity cleanly.
- [ ] I can trace ID3 on a small categorical table and draw the resulting tree.
- [ ] I can explain overfitting, pre/post-pruning, and ID3 vs. C4.5 vs. CART.
- [ ] I can solve k-NN classification/regression and explain LWR Gaussian weighting.
- [ ] I can explain RBF networks (vs. SVM RBF kernel) and the 4R CBR cycle.

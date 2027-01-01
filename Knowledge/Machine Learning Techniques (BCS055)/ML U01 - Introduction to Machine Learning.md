---
type: unit
course: Machine Learning Techniques
course_code: BCS055
unit: 1
priority: Foundation
status: active
tags:
  - machine-learning
  - bcs055
  - unit-1
aliases:
  - ML Unit I
  - BCS055 Unit I
---

# Unit I — Introduction to Machine Learning

**Preparation priority: Foundation (10% suggested study share).** Exam date: **11 January 2027**. Recommended overall study order across the five notes: **Unit II → Unit III → Unit IV → Unit V → Unit I** (use this unit early whenever you need definitions of $(T, E, P)$, leakage, splits, or evaluation metrics).

> [!info] Syllabus scope (AKTU BCS055, printed p. 14)
> Learning, Types of Learning, Well-defined learning problems, Designing a Learning System, History of ML, Introduction of Machine Learning Approaches (Artificial Neural Network, Clustering, Reinforcement Learning, Decision Tree Learning, Bayesian networks, Support Vector Machine, Genetic Algorithm), Issues in Machine Learning, and Data Science vs. Machine Learning. Model evaluation foundations (Section I) are included as concise supporting material directly needed for Units II–IV.

---

## Part A — Introduction to Learning

### 1. What does "learning" mean?

In humans, learning is acquiring knowledge or improving skill through experience, instruction, and feedback. In computing, **Machine Learning (ML)** follows Tom Mitchell's operational definition:

> A computer program is said to **learn** from experience $E$ with respect to some class of tasks $T$ and performance measure $P$, if its performance at tasks in $T$, as measured by $P$, improves with experience $E$.

Notice what this definition does **not** require: it does **not** require consciousness, biological neurons, or deep neural networks. A linear regression model, a decision tree, or a table-based Q-learner all perform machine learning when they improve on $T$ from data/experience $E$ according to $P$.

### 2. AI vs. Machine Learning vs. Deep Learning vs. Data Science

```mermaid
flowchart TB
    accTitle: Nested relationship of AI, Machine Learning, Deep Learning, and overlapping Data Science
    accDescr: Artificial Intelligence contains Machine Learning, which contains Deep Learning. Data Science overlaps all three alongside statistics, data engineering, and domain communication.
    subgraph AI["Artificial Intelligence (AI) — Intelligent behavior via rules, search, logic, or learning"]
        subgraph ML["Machine Learning (ML) — Systems that improve from data/experience"]
            DL["Deep Learning (DL)<br/>Multi-layer neural networks"]
        end
    end
    DS["Data Science<br/>Collection, cleaning, EDA, statistics,<br/>visualization, storytelling & ML modeling"]
    DS -.->|uses ML & statistics| ML
```

- **Artificial Intelligence (AI):** Broad field concerned with building systems capable of tasks that typically require human intelligence — including rule-based expert systems, search algorithms (e.g., A*), symbolic logic, and learning systems. **AI ≠ ML**: not all AI learns from data.
- **Machine Learning (ML):** Subset of AI focused on algorithms that infer patterns or policies from data without hard-coding every decision rule.
- **Deep Learning (DL):** Subset of ML that uses multi-layer (deep) artificial neural networks to learn hierarchical feature representations directly from raw data (images, audio, text, sensor sequences).
- **Data Science:** Interdisciplinary field spanning data collection, storage, cleaning, exploratory data analysis, statistical inference, visualization, business communication, and often ML modeling.

### 3. Traditional programming vs. Machine Learning

```mermaid
flowchart LR
    accTitle: Traditional programming versus Machine Learning paradigms
    accDescr: Traditional programming takes data and hand-written rules as input to produce answers. Machine Learning takes data and known answers as input to learn a model containing rules, which then predicts answers on new data.
    subgraph TP["Traditional Programming"]
        D1["Input Data"] --> P1["Computer Program"]
        R1["Hand-coded Rules"] --> P1
        P1 --> A1["Output / Answers"]
    end
    subgraph MLP["Machine Learning"]
        D2["Training Data"] --> P2["Learning Algorithm"]
        A2["Known Answers / Rewards"] --> P2
        P2 --> M2["Learned Model (Rules)"]
        D3["New Unseen Data"] --> M2
        M2 --> A3["Predictions"]
    end
```

**Why ML is needed:** Hand-coding rules fails when patterns are too complex (e.g., recognizing handwritten digits or spoken words), when rules change continuously (e.g., spam filters and fraud detection), or when massive datasets contain subtle correlations beyond manual inspection.

**Advantages of ML:** Adapts to changing data, handles high-dimensional patterns, automates repetitive decision tasks, and scales to large datasets.

**Limitations of ML:** Depends heavily on data quality and quantity, can learn spurious correlations or historical biases, often lacks simple interpretability, requires careful validation to avoid overfitting, and can fail silently when deployed on shifted distributions.

**Verified PYQ:** 2025–26, Q1(a) — 2 marks (*Define Machine Learning*).

---

## Part B — Well-Defined Learning Problems

To turn a vague goal ("build a smart app") into an engineering specification, Tom Mitchell's **$(T, E, P)$ framework** specifies three components:

1. **Task ($T$):** What the system must do.
2. **Experience ($E$):** The data, labels, or interactions it learns from.
3. **Performance measure ($P$):** The quantitative metric used to judge improvement on $T$.

| Problem | Task ($T$) | Experience ($E$) | Performance Measure ($P$) |
| --- | --- | --- | --- |
| **Spam classification** | Classify emails as *spam* or *not spam* | Labeled historical emails (text, headers, user spam flags) | F1-score, precision/recall (or false-positive rate vs. catch rate) |
| **House price prediction** | Predict continuous sale price of a house | Past sales with features (area, location, rooms, age) and actual prices | RMSE, MAE, or $R^2$ on unseen sales |
| **Image classification** | Assign a category label (e.g., cat, dog, car) to an image | Labeled image dataset (e.g., CIFAR-10 / ImageNet style) | Top-1 accuracy or macro F1-score on unseen images |
| **Game-playing agent (e.g., Checkers / Chess)** | Play the game and choose legal moves | Practice games against itself or opponents and win/loss/draw outcomes | Percentage of games won against benchmark opponents |
| **Air pollution data imputation** | Estimate missing PM$_{2.5}$ / PM$_{10}$ sensor readings from surrounding timestamps & stations | Historical time-series readings (temperature, humidity, wind, neighboring sensors) with artificially masked gaps for validation | MAE and RMSE computed strictly on held-out masked observations |

> [!important] No universal metric
> Every learning problem requires a performance measure $P$ matched to its goal and error cost. Optimizing the wrong metric (for instance, accuracy on rare-disease screening or RMSE when relative error matters) produces misleadingly "good" models.

**Verified PYQ:** 2024–25, Q1(a) — 2 marks (*What constitutes a well-defined learning problem? Give an example.*); 2025–26, Q1(b) — 2 marks (*What is a well-defined learning problem?*).

---

## Part C — Types of Learning

```mermaid
flowchart TB
    accTitle: Taxonomy of Machine Learning types
    accDescr: Machine Learning splits into four core syllabus paradigms — Supervised, Unsupervised, Semi-supervised, and Reinforcement Learning — plus Self-supervised Learning as a modern supporting paradigm.
    ML["Machine Learning"]
    ML --> S["Supervised Learning<br/>Labeled (x, y)"]
    ML --> U["Unsupervised Learning<br/>Unlabeled (x)"]
    ML --> SS["Semi-supervised Learning<br/>Small labeled + large unlabeled"]
    ML --> R["Reinforcement Learning<br/>State, action, scalar reward"]
    ML -.->|modern supporting| Self["Self-supervised Learning<br/>Labels derived from data itself"]
    S --> C["Classification<br/>(discrete label)"]
    S --> Rg["Regression<br/>(continuous value)"]
    U --> Cl["Clustering<br/>(grouping)"]
    U --> DR["Dimensionality Reduction<br/>(compression / viz)"]
```

1. **Supervised Learning:** Learns a mapping $f: \mathcal{X} \to \mathcal{Y}$ from labeled pairs $\{(x_i, y_i)\}_{i=1}^n$.
   - **Classification:** Target $y$ is discrete/categorical (spam/ham, disease present/absent, digit 0–9).
   - **Regression:** Target $y$ is continuous/numerical (house price, temperature, PM$_{2.5}$ concentration).
2. **Unsupervised Learning:** Given only unlabeled inputs $\{x_i\}_{i=1}^n$, discovers hidden structure such as **clustering** (grouping similar customers or stations), **density estimation**, or **dimensionality reduction** (supporting concept, e.g., PCA).
3. **Semi-supervised Learning:** Combines a **small set of labeled examples** with a **large set of unlabeled examples**. Useful when labeling is expensive (medical scans, expert-annotated documents) but raw data is abundant.
4. **Reinforcement Learning (RL):** An **agent** interacts sequentially with an **environment**, observes a **state**, chooses an **action**, and receives a scalar **reward** (often delayed). Its goal is to learn a **policy** that maximizes cumulative discounted reward. A reward signal is **not** a supervised label telling the agent the "right" action — it only scores how good the outcome was.
5. **Self-supervised Learning *(modern supporting concept — outside strict BCS055 syllabus)*:** Generates pseudo-labels directly from unlabeled data (e.g., predicting a masked word or the next frame in a sequence) and is widely used to pre-train modern foundation models.

| Dimension | Supervised | Unsupervised | Semi-supervised | Reinforcement Learning |
| --- | --- | --- | --- | --- |
| **Data** | Labeled $(x_i, y_i)$ | Unlabeled $x_i$ | Few labeled + many unlabeled | Sequential trajectories $(s, a, r, s')$ |
| **Objective** | Predict $y$ accurately for unseen $x$ | Discover structure / groups / manifolds | Improve prediction using unlabeled structure | Maximize cumulative expected reward |
| **Feedback** | Direct target label per example | None (no explicit target) | Labels on subset only | Scalar reward (possibly delayed) |
| **Output** | Class label or continuous value | Cluster IDs, reduced vectors, density | Class label or continuous value | Policy $\pi(a \mid s)$ / value function |
| **Example Algorithms** | Linear/Logistic Reg, DT, Naïve Bayes, SVM, k-NN, MLP | K-means, SOM, hierarchical clustering, EM | Label propagation, self-training | Q-learning, SARSA, Deep Q-Network (DQN) |
| **Applications** | Fraud detection, price forecasting, OCR | Customer segmentation, anomaly grouping | Medical image tagging, speech | Robotics, game playing, traffic control |

**Verified PYQs:** 2024–25, Q3(b) — 7 marks (*Compare and contrast supervised, unsupervised, and reinforcement learning*); 2025–26, Q2(a) — 7 marks (*Explain types of learning with suitable examples*); 2023–24 KCS055, Q2(a) — 10 marks & Q3(a) — 10 marks.

---

## Part D — Designing a Learning System

### 1. The 14-step Machine Learning lifecycle

```mermaid
flowchart LR
    accTitle: End-to-end 14-step Machine Learning lifecycle
    accDescr: Sequential lifecycle from problem definition and data collection through preprocessing, splitting, model training, validation, hyperparameter tuning, test evaluation, deployment, and continuous monitoring, with a feedback loop for retraining.
    S1["1. Define Problem<br/>(T, E, P)"] --> S2["2. Collect Data"] --> S3["3. Explore &<br/>Understand Data"] --> S4["4. Clean &<br/>Preprocess"]
    S4 --> S5["5. Select / Engineer<br/>Features"] --> S6["6. Split Data<br/>(Train / Val / Test)"] --> S7["7. Select Model<br/>Family"]
    S7 --> S8["8. Define Loss /<br/>Objective"] --> S9["9. Train Model<br/>(Learn Parameters)"] --> S10["10. Validate Model"]
    S10 --> S11["11. Tune<br/>Hyperparameters"]
    S11 -->|iterate| S9
    S11 --> S12["12. Final Test<br/>(Unseen Data)"] --> S13["13. Deploy"] --> S14["14. Monitor &<br/>Maintain"]
    S14 -.->|drift / new data| S2
```

> [!note] Practical nuance on Steps 4 and 6
> Strictly speaking, **exploratory inspection and rule-based cleaning** happen early, while **data-dependent preprocessing** (fitting a mean/std scaler, computing an imputer mean, selecting features from correlations, or building a TF-IDF vocabulary) must be **fit on the training split only** and then merely *applied* (transformed) to validation and test splits — otherwise data leakage occurs.

### 2. Core design concepts

- **Training / Validation / Test split:**
  - *Training set:* Used to fit model parameters (e.g., weights $w, b$ or tree splits).
  - *Validation set:* Used to compare model families, pick hyperparameters, and trigger early stopping.
  - *Test set:* Held out completely until the very end to estimate unbiased generalization performance on unseen data.
- **Parameters vs. Hyperparameters:**
  - *Parameters* are learned directly from training data (linear regression slope $w$, neural network weights, split thresholds).
  - *Hyperparameters* are set before/outside training to control learning behavior (learning rate $\eta$, $k$ in k-NN, tree max depth, SVM $C$ and $\gamma$, regularization strength).
- **Feature engineering:** Transforming raw inputs into informative numerical signals (e.g., extracting hour-of-day, rolling averages, or lag values from sensor timestamps).
- **Data leakage:** Allowing information from validation/test data (or from the future in time-series tasks) to influence training or preprocessing. Leakage inflates validation metrics while causing failure in production.
- **Generalization:** A model's ability to perform accurately on **unseen data** drawn from the same underlying distribution — not merely memorizing the training set.
- **Underfitting (high bias):** Model is too simple to capture the real pattern; both training error and validation error are high.
- **Overfitting (high variance):** Model fits noise and idiosyncrasies of the training data; training error is very low, but validation/test error is high.
- **Bias–variance trade-off:** Expected test error decomposes conceptually into $\text{Bias}^2 + \text{Variance} + \text{Irreducible Noise}$. Increasing model complexity usually decreases bias and increases variance; the sweet spot minimizes total unseen error.

![Underfitting vs. Good Fit vs. Overfitting](../../Resources/Attachments/BCS055/ml-u01-overfit-underfit.svg)

### 3. Random vs. chronological splitting & data leakage (Air Pollution example)

For i.i.d. data (e.g., independent house records), a random or stratified split works well. For **time-series** data (e.g., hourly PM$_{2.5}$ readings), random splitting leaks future observations right next to training points.

- **Wrong (leaky):** Randomly split Jan–Dec 2025 hours into train/test, and normalize using the full-year mean and standard deviation. The model effectively "peeks" at tomorrow's weather to predict today's PM$_{2.5}$.
- **Right (non-leaky):** Use a **chronological split** (e.g., train on Jan–Aug, validate on Sep–Oct, test on Nov–Dec), fit scalers and imputation statistics **strictly on Jan–Aug**, and then transform Sep–Oct and Nov–Dec using those frozen statistics.

**Verified PYQ:** 2024–25, Q2(a) — 7 marks (*Describe the steps involved in designing a machine learning system. Illustrate each step with a real-world example.*).

---

## Part E — Introduction to Machine Learning Approaches

These seven approaches appear in the official Unit I syllabus as a high-level survey (full derivations and worked examples live in Units II–V):

| Approach | Core Idea | Input → Output | Typical Use Case | Detailed Unit |
| --- | --- | --- | --- | --- |
| **Artificial Neural Network (ANN)** | Connected layers of weighted nonlinear units trained via backpropagation | Feature vector / tensor → class scores or continuous value | Image/speech recognition, tabular nonlinear modeling | Unit IV |
| **Clustering** | Groups unlabeled points so intra-cluster similarity is high and inter-cluster similarity is low | Unlabeled points $X$ → cluster assignments | Customer segmentation, anomaly grouping, station zoning | Brief example below + SOM in Unit IV |
| **Reinforcement Learning (RL)** | Agent learns a sequential policy through trial-and-error reward feedback | Environment state $s$ → action $a$ | Robotics, game agents, adaptive control | Unit V |
| **Decision Tree Learning** | Recursively splits data on informative attributes into interpretable if-then rules | Attributes → leaf class or value | Credit scoring, triage rules, interpretable classification | Unit III |
| **Bayesian Networks** | Directed acyclic graph (DAG) encoding conditional dependencies with probability tables | Evidence variables → posterior probabilities | Medical diagnosis, causal/probabilistic reasoning | Unit II |
| **Support Vector Machine (SVM)** | Finds maximum-margin separating hyperplane, optionally via kernel functions | Feature vector → signed class label (or regression) | Text classification, bioinformatics, medium-sized datasets | Unit II |
| **Genetic Algorithm (GA)** | Population-based evolutionary search using selection, crossover, and mutation | Candidate chromosomes → high-fitness solution | Scheduling, combinatorial optimization, hyperparameter search | Unit V |

### Supporting concept: Brief K-means clustering example

*(Clustering is mentioned as an approach in Unit I; it is not a separate official syllabus unit.)* Given 1D points $\{2, 4, 10, 12\}$ and $K = 2$ initial centroids $c_1 = 2, c_2 = 10$:
1. **Assign** each point to its nearest centroid: $\{2, 4\} \to c_1$ and $\{10, 12\} \to c_2$.
2. **Update** each centroid to the mean of its assigned points: $c_1 = (2+4)/2 = 3$, $c_2 = (10+12)/2 = 11$.
3. **Repeat** assignment: $\{2, 4\}$ remain closest to $3$, and $\{10, 12\}$ remain closest to $11$. Centroids stop changing → converged.

---

## Part F — History of Machine Learning

| Year | Milestone | Significance |
| --- | --- | --- |
| **1943** | McCulloch & Pitts neuron | First mathematical model of a binary threshold neuron |
| **1950** | Alan Turing's *"Computing Machinery and Intelligence"* | Proposed the Turing Test and learning machines |
| **1957–58** | Frank Rosenblatt's **Perceptron** | First trainable linear classifier algorithm/hardware |
| **1959** | Arthur Samuel's checkers program | Popularized the term *"Machine Learning"* |
| **1967** | Nearest Neighbor rule (Cover & Hart) | Formal analysis of instance-based pattern classification |
| **1969** | Minsky & Papert, *Perceptrons* | Highlighted linear-separability limits (e.g., XOR), slowing NN funding |
| **1986** | Rumelhart, Hinton & Williams popularize **Backpropagation** | Practical gradient training of multilayer neural networks |
| **1986** | Quinlan's **ID3** decision tree | Information-gain splitting became standard symbolic ML |
| **1992–95** | Vapnik, Boser & Cortes: **SVMs** (kernel trick, soft margin) | Strong geometric margin classifiers for high-dimensional data |
| **1997** | Hochreiter & Schmidhuber: **LSTM**; IBM Deep Blue | Gated sequence memory; milestone in AI search |
| **2006** | Hinton et al., deep belief nets | Renewed research momentum in deep architectures |
| **2012** | **AlexNet** wins ImageNet | Breakthrough GPU-trained CNN sparking modern Deep Learning |
| **2017** | **Transformer** architecture (*Attention Is All You Need*) | Foundation for modern NLP, LLMs, and multimodal AI |

**Verified PYQ:** 2024–25, Q3(a) — 7 marks (*Discuss the history of machine learning. Highlight major milestones and advancements.*).

---

## Part G — Issues in Machine Learning

| Issue | What Goes Wrong | Concrete Mitigation |
| --- | --- | --- |
| **Insufficient data** | High variance; models memorize small samples | Collect more data, data augmentation, simpler models, regularization |
| **Poor-quality / noisy data** | Mislabelled or corrupted records degrade learned rules | Cleaning, outlier detection, robust loss functions |
| **Missing values** | Gaps break algorithms expecting complete vectors | Domain-informed imputation fit on training split only, missingness indicators |
| **Imbalanced datasets** | Majority class dominates; accuracy hides failures | Stratified splits, class weights, precision/recall/F1, PR curves |
| **Overfitting / underfitting** | Memorizing noise vs. failing to capture signal | Cross-validation, regularization, pruning, right model capacity |
| **Data leakage** | Test/future info contaminates training | Strict train-only preprocessing, chronological splits for time series |
| **Feature selection / curse of dimensionality** | Irrelevant features add noise and slow training | Filter/wrapper/embedded selection, regularization, domain insight |
| **Computational cost** | High training/inference latency, GPU/RAM limits | Simpler baselines, batching, pruning, quantization |
| **Interpretability** | Black-box predictions rejected in medicine/finance | Interpretable models (linear, shallow trees), post-hoc explanations |
| **Distribution shift** | Live data differs from training data (covariate/concept drift) | Ongoing monitoring, drift alerts, periodic retraining |
| **Bias & fairness** | Models amplify historical/sampling discrimination | Diverse data collection, subgroup auditing, fairness constraints |

---

## Part H — Data Science vs. Machine Learning

| Dimension | Data Science | Machine Learning |
| --- | --- | --- |
| **Primary Objective** | Extract actionable insight, answers, and decisions from data | Build algorithms that learn predictive/decision functions from data |
| **Scope** | Broad: collection, ETL, SQL, cleaning, EDA, statistics, visualization, storytelling, ML | Focused subset: model design, training, optimization, validation, inference |
| **Typical Workflow** | Ask question → gather/clean → analyze & visualize → model (if needed) → communicate | Frame $(T,E,P)$ → preprocess/split → train → tune → evaluate → deploy |
| **Typical Tools** | SQL, Python/R, Pandas, Matplotlib, BI dashboards, Jupyter, statistics | NumPy, PyTorch, TensorFlow, scikit-learn, XGBoost, optimization libraries |
| **Output** | Reports, dashboards, causal/statistical findings, recommendations, data products | Trained predictive models, policies, APIs, automated decisions |
| **How they complement each other** | Data Science supplies clean, well-understood features and asks the right questions; ML automates predictions at scale inside data products | ML models become trustworthy and impactful when grounded in Data Science EDA, statistics, and validation |

**Verified PYQ:** 2024–25, Q1(b) — 2 marks (*How does machine learning differ from data science, and how do they complement each other?*).

---

## Part I — Model Evaluation Foundations *(supporting material)*

### 1. Classification metrics & confusion matrix

For binary classification, every prediction falls into one of four cells:

| | Predicted Positive ($\hat{y} = 1$) | Predicted Negative ($\hat{y} = 0$) |
| --- | --- | --- |
| **Actual Positive ($y = 1$)** | True Positive (**TP**) | False Negative (**FN**) |
| **Actual Negative ($y = 0$)** | False Positive (**FP**) | True Negative (**TN**) |

**Worked numerical example:** Suppose a test set of $100$ emails has `TP = 45`, `FN = 5`, `FP = 10`, `TN = 40`:
- **Accuracy** $= \frac{TP + TN}{TP + TN + FP + FN} = \frac{45 + 40}{100} = 0.85$ (85%).
- **Precision** $= \frac{TP}{TP + FP} = \frac{45}{55} = 0.8182$ (of emails flagged as spam, 81.8% really are spam).
- **Recall (Sensitivity / TPR)** $= \frac{TP}{TP + FN} = \frac{45}{50} = 0.9000$ (90.0% of all actual spam was caught).
- **Specificity (TNR)** $= \frac{TN}{TN + FP} = \frac{40}{50} = 0.8000$ (80.0% of legitimate emails stayed in inbox).
- **F1-score** $= \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2(0.8182)(0.9000)}{0.8182 + 0.9000} = 0.8571$.

> [!warning] Why accuracy fails on imbalanced data
> If 95 of 100 patients are healthy and 5 have a disease, a useless model that always predicts "Healthy" achieves **95% accuracy** yet **0% recall** (misses every single sick patient). Always report precision, recall, and F1-score for imbalanced classes.

### 2. Regression metrics

Given true values $y = [20, 30, 40, 50, 60]$ and predictions $\hat{y} = [22, 28, 43, 47, 65]$:
- Errors $e_i = y_i - \hat{y}_i = [-2, +2, -3, +3, -5]$.
- **MAE** $= \frac{1}{n}\sum |e_i| = \frac{2 + 2 + 3 + 3 + 5}{5} = \mathbf{3.0000}$.
- **MSE** $= \frac{1}{n}\sum e_i^2 = \frac{4 + 4 + 9 + 9 + 25}{5} = \frac{51}{5} = \mathbf{10.2000}$.
- **RMSE** $= \sqrt{\text{MSE}} = \sqrt{10.2} = \mathbf{3.1937}$ (same units as $y$).
- **$R^2$** $= 1 - \frac{\sum (y_i - \hat{y}_i)^2}{\sum (y_i - \bar{y})^2}$. Here $\bar{y} = 40$, so $SS_{\text{tot}} = 400 + 100 + 0 + 100 + 400 = 1000$, giving $R^2 = 1 - \frac{51}{1000} = \mathbf{0.9490}$.
- **MAPE** $= \frac{100\%}{n}\sum \left|\frac{e_i}{y_i}\right| = \mathbf{7.70\%}$. *(Caution: MAPE divides by $y_i$, so it explodes or becomes undefined when actual values are zero or close to zero.)*

> [!important] Training accuracy ≠ generalization
> A high score on the training set only shows the model memorized the seen examples. Generalization must be measured on a **held-out test set** that played zero role in training, feature scaling, or hyperparameter tuning.

### 3. Runnable Python verification (NumPy)

```python
import numpy as np

# Binary classification confusion matrix
TP, FN, FP, TN = 45, 5, 10, 40
accuracy = (TP + TN) / (TP + TN + FP + FN)
precision = TP / (TP + FP)
recall = TP / (TP + FN)
specificity = TN / (TN + FP)
f1 = 2 * precision * recall / (precision + recall)
print(f"Acc={accuracy:.4f}, Prec={precision:.4f}, Rec={recall:.4f}, Spec={specificity:.4f}, F1={f1:.4f}")

# Regression metrics
y_true = np.array([20, 30, 40, 50, 60], dtype=float)
y_pred = np.array([22, 28, 43, 47, 65], dtype=float)
err = y_true - y_pred
mae = np.mean(np.abs(err))
mse = np.mean(err ** 2)
rmse = np.sqrt(mse)
r2 = 1.0 - np.sum(err ** 2) / np.sum((y_true - y_true.mean()) ** 2)
mape = np.mean(np.abs(err / y_true)) * 100.0
print(f"MAE={mae:.4f}, MSE={mse:.4f}, RMSE={rmse:.4f}, R2={r2:.4f}, MAPE={mape:.2f}%")
```

---

## End-of-Unit Revision & Exam Preparation

### 1. Quick revision summary
- ML improves performance $P$ on task $T$ from experience $E$ (Mitchell's definition).
- Nested relationship: **DL $\subset$ ML $\subset$ AI**; Data Science overlaps all three with EDA/statistics/storytelling.
- Core paradigms: **Supervised** (labeled), **Unsupervised** (unlabeled), **Semi-supervised** (mixed), **Reinforcement Learning** (sequential rewards).
- Lifecycle: define $(T,E,P)$ → collect/explore → split → fit preprocessing **on train only** → train → validate/tune → test once → deploy/monitor.
- Avoid **data leakage** (especially use chronological splits on time series) and check **imbalance-safe metrics** (Precision, Recall, F1).

### 2. Formula reference table

| Metric / Formula | Expression | Key Note |
| --- | --- | --- |
| Accuracy | $(TP + TN) / (TP + TN + FP + FN)$ | Misleading on imbalanced data |
| Precision | $TP / (TP + FP)$ | Quality of positive predictions |
| Recall (Sensitivity) | $TP / (TP + FN)$ | Coverage of actual positives |
| Specificity | $TN / (TN + FP)$ | Coverage of actual negatives |
| F1-score | $2 \cdot \frac{P \cdot R}{P + R}$ | Harmonic mean of Precision & Recall |
| MAE | $\frac{1}{n}\sum \|y_i - \hat{y}_i\|$ | Linear error penalty, robust to outliers |
| MSE / RMSE | $\frac{1}{n}\sum (y_i - \hat{y}_i)^2$ / $\sqrt{\text{MSE}}$ | Penalizes large errors more heavily |
| $R^2$ | $1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}}$ | Fraction of variance explained |

### 3. Important comparisons
- **AI vs. ML vs. DL** (Part A.2).
- **Traditional programming vs. ML** (Part A.3).
- **Supervised vs. Unsupervised vs. Semi-supervised vs. RL** (Part C table).
- **Data Science vs. Machine Learning** (Part H table).
- **Parameters vs. Hyperparameters** and **Underfitting vs. Overfitting** (Part D.2).

### 4. Short-answer questions (2 marks)
1. **[Verified PYQ: 2025–26, Q1(a)]** Define Machine Learning.
2. **[Verified PYQ: 2024–25, Q1(a) / 2025–26, Q1(b)]** What constitutes a well-defined learning problem? Give an example.
3. **[Verified PYQ: 2024–25, Q1(b)]** How does Machine Learning differ from Data Science, and how do they complement each other?
4. **[Practice]** Distinguish parameters from hyperparameters with one example of each.
5. **[Practice]** What is data leakage in a time-series problem?

### 5. Long-answer questions (7 marks)
1. **[Verified PYQ: 2024–25, Q2(a)]** Describe the steps involved in designing a machine learning system. Illustrate each step with a real-world example.
2. **[Verified PYQ: 2024–25, Q3(b) / 2025–26, Q2(a)]** Compare and contrast supervised, unsupervised, semi-supervised, and reinforcement learning with suitable examples.
3. **[Verified PYQ: 2024–25, Q3(a)]** Discuss the history of Machine Learning, highlighting major milestones and advancements.
4. **[Practice]** Explain five major issues in Machine Learning and practical ways to mitigate each.

### 6. Numerical practice (Levels 1–3)

- **Level 1:** A spam filter produces `TP=30, FN=10, FP=5, TN=55`. Compute accuracy, precision, recall, and F1-score.
- **Level 2:** For true values $y = [10, 20, 30, 40]$ and predictions $\hat{y} = [12, 18, 34, 36]$, compute MAE, MSE, RMSE, and $R^2$.
- **Level 3:** A rare-defect detector runs on 1,000 parts (20 defective, 980 good). Model A predicts all 1,000 as good; Model B flags 25 parts (18 truly defective, 7 good). Compute accuracy, precision, recall, and F1 for both and explain which model is useful.

> [!tip]- Check your answers
> - **Level 1:** Accuracy $= 85/100 = 0.85$; Precision $= 30/35 = 0.8571$; Recall $= 30/40 = 0.7500$; F1 $= 2(0.8571)(0.75)/(0.8571+0.75) = 0.8000$.
> - **Level 2:** Errors $[-2, +2, -4, +4]$. MAE $= 12/4 = 3.0$; MSE $= (4+4+16+16)/4 = 10.0$; RMSE $= \sqrt{10} \approx 3.1623$; $\bar{y} = 25$, $SS_{\text{tot}} = 225+25+25+225 = 500$, $R^2 = 1 - 40/500 = 0.9200$.
> - **Level 3:** Model A: Accuracy $= 98\%$, Precision undefined ($0/0$), Recall $= 0\%$, F1 $= 0$. Model B: TP=18, FN=2, FP=7, TN=973 → Accuracy $= 99.1\%$, Precision $= 18/25 = 72.0\%$, Recall $= 18/20 = 90.0\%$, F1 $= 80.0\%$. Model B is vastly better despite both showing ~98–99% accuracy.

### 7. Common misconceptions
- *"Machine Learning and AI mean the same thing."* → False; ML is a subset of AI (symbolic search and expert rules are AI without ML).
- *"Machine Learning always uses neural networks."* → False; linear models, trees, SVMs, and Bayesian methods are core ML.
- *"Correlation proves causation."* → False; observational correlations can come from confounding variables.
- *"99% accuracy means a classifier is great."* → False on imbalanced classes; check recall/precision/F1.
- *"It is okay to normalize the full dataset before splitting into train and test."* → False; that leaks test-set mean/variance into training.

### 8. Active recall prompts
1. Without looking up: write Mitchell's $(T, E, P)$ specification for air pollution imputation.
2. Why does a random train/test split fail for hourly sensor forecasting?
3. Draw the traditional-programming vs. ML block diagram from memory.
4. Explain bias vs. variance in one sentence each.

### 9. Self-assessment checklist
- [ ] I can define ML using $(T, E, P)$ and give 3 concrete examples.
- [ ] I can compare Supervised, Unsupervised, Semi-supervised, and RL cleanly.
- [ ] I can sketch and explain the 14-step ML lifecycle with leakage-free splits.
- [ ] I can summarize all 7 intro ML approaches and distinguish DS from ML.
- [ ] I can compute Accuracy, Precision, Recall, Specificity, F1, MAE, MSE, RMSE, and $R^2$ accurately by hand.

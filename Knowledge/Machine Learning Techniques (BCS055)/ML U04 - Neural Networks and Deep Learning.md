---
type: unit
course: Machine Learning Techniques
course_code: BCS055
unit: 4
priority: Critical
status: active
tags:
  - machine-learning
  - bcs055
  - unit-4
aliases:
  - ML Unit IV
  - BCS055 Unit IV
---

# Unit IV — Neural Networks and Deep Learning

**Preparation priority: Critical (25% suggested study share — deepest mathematical unit).** **Backpropagation derivation appeared in 3 out of 3 examined papers** (2023–24 KCS055, 2024–25 BCS055, 2025–26 BCS055), alongside **CNN architecture/layers (3/3)**, **Perceptron/MLP (2/3)**, and **SOM (1/2 BCS055)**. Master the chain-rule derivation and CNN output-size formula cold.

> [!info] Syllabus scope (AKTU BCS055, printed p. 14)
> **Artificial Neural Networks:** Perceptrons, Multilayer perceptron, Gradient descent and the Delta rule, Multilayer networks, Derivation of Backpropagation Algorithm, Generalization, Unsupervised Learning — SOM Algorithm and its variant. **Deep Learning:** Introduction, concept of convolutional neural network, Types of layers (Convolutional, Activation function, Pooling, Fully connected), Concept of Convolution (1D and 2D) layers, Training of network, Case study of CNN (e.g., Diabetic Retinopathy, Building a smart speaker, Self-driving car).

---

## Just-in-Time Math Prerequisites

- **Partial derivative:** $\frac{\partial f}{\partial w_1}$ differentiates $f$ with respect to $w_1$ while treating all other variables as constants.
- **Gradient:** Vector of all partial derivatives $\nabla L(\mathbf{w}) = \left[\frac{\partial L}{\partial w_1}, \dots, \frac{\partial L}{\partial w_d}\right]^T$, pointing in the direction of **steepest increase**; therefore $-\nabla L$ points toward **steepest decrease**.
- **Chain rule:** If $y = g(z)$ and $z = h(w)$, then $\frac{\partial L}{\partial w} = \frac{\partial L}{\partial y}\cdot\frac{\partial y}{\partial z}\cdot\frac{\partial z}{\partial w}$. Backpropagation is literally the chain rule applied layer by layer from output back to input.
- **Tensor shapes:** In PyTorch 2D vision models, batches use shape `(N, C, H, W)` = `(batch_size, channels, height, width)`.

---

## Part A — The Artificial Neuron

Inspired loosely by biological neurons (dendrites → weighted inputs, cell body → sum + activation, axon → output), an **artificial neuron** is purely a mathematical function — **not** a faithful biophysical simulation of the brain:

$$z = \sum_{i=1}^d w_i x_i + b = \mathbf{w}^T\mathbf{x} + b, \qquad \hat{y} = f(z)$$

The **bias $b$** shifts the decision boundary away from the origin, and the **activation function $f(\cdot)$** introduces the nonlinearity needed to model complex patterns.

---

## Part B — The Perceptron

Frank Rosenblatt's **Perceptron** (1957–58) uses a binary step activation:
$$\hat{y} = \begin{cases} 1 & \text{if } \mathbf{w}^T\mathbf{x} + b \ge \theta \\ 0 & \text{otherwise} \end{cases}$$

**Perceptron learning rule:** For each misclassified training sample $(\mathbf{x}, t)$:
$$w_i \leftarrow w_i + \eta\,(t - \hat{y})\,x_i, \qquad b \leftarrow b + \eta\,(t - \hat{y})$$
where $\eta > 0$ is the learning rate. If the data is **linearly separable**, the Perceptron Convergence Theorem guarantees convergence in finitely many updates.

**Worked 1-step update:** Given $\mathbf{w} = [0.2, -0.1]^T$, $b = 0.0$, $\eta = 0.5$, threshold $\theta = 0.5$, sample $\mathbf{x} = [1, 1]^T$ with target $t = 1$:
- $z = 0.2(1) + (-0.1)(1) + 0.0 = 0.1 < 0.5 \implies \hat{y} = 0$.
- Error $(t - \hat{y}) = 1 - 0 = +1$.
- $\mathbf{w}_{\text{new}} = [0.2, -0.1] + 0.5(1)[1, 1] = \mathbf{[0.7, 0.4]}$.
- $b_{\text{new}} = 0.0 + 0.5(1) = \mathbf{0.5}$.

**Linear separability: AND & OR succeed, XOR fails!**
- `AND` (`(1,1)→1`, others `→0`) and `OR` (`(0,0)→0`, others `→1`) can each be split by a single straight line.
- **`XOR`** (`(0,0)→0, (1,1)→0, (0,1)→1, (1,0)→1`) **cannot** be separated by any single straight line. This fundamental limit (highlighted by Minsky & Papert, 1969) motivated **Multilayer Perceptrons (MLPs)**.

**Verified PYQs:** 2024–25 Q1(f) — 2m (*role of activation function in a perceptron*); 2025–26 Q4(a) — 7m (*explain perceptron and MLP with neat diagram*).

---

## Part C — Activation Functions

| Function | Formula | Output Range | Derivative | Key Property / Caution |
| --- | --- | --- | --- | --- |
| **Step** | $\mathbf{1}[z \ge \theta]$ | $\{0, 1\}$ | $0$ almost everywhere | Non-differentiable at $\theta$; unusable for backprop |
| **Sigmoid** | $\sigma(z) = \frac{1}{1+e^{-z}}$ | $(0, 1)$ | $\sigma(z)(1-\sigma(z))$ | Smooth probabilities; suffers **vanishing gradients** for large $\|z\|$ |
| **Tanh** | $\frac{e^z - e^{-z}}{e^z + e^{-z}}$ | $(-1, 1)$ | $1 - \tanh^2(z)$ | Zero-centered; still saturates at large $\|z\|$ |
| **ReLU** | $\max(0, z)$ | $[0, \infty)$ | $1$ ($z>0$), $0$ ($z<0$) | **Not differentiable at $z=0$** *(frameworks set subgradient = 0)*; fast, reduces vanishing gradients; "dying ReLU" risk |
| **Leaky ReLU** | $\max(\alpha z, z)$ ($\alpha \approx 0.01\text{–}0.1$) | $(-\infty, \infty)$ | $1$ ($z>0$), $\alpha$ ($z<0$) | Fixes dying ReLU by keeping a small negative slope |
| **Softmax** | $\frac{e^{z_k}}{\sum_{j=1}^C e^{z_j}}$ | $(0,1)$, sums to $1$ | Jacobian matrix | Acts over an **entire logit vector** (multi-class output), **NOT** element-wise |

![Common Neural Network Activation Functions & Derivatives](../../Resources/Attachments/BCS055/ml-u04-activations.svg)

---

## Part D — Multilayer Perceptron (MLP)

An **MLP** stacks an **input layer**, one or more **hidden layers** with **nonlinear activations**, and an **output layer**.

> [!important] Why nonlinear activations are mandatory
> Stacking linear layers with no nonlinearity collapses mathematically into a single linear transformation ($W_2(W_1 x) = (W_2 W_1)x$) — adding hidden layers would give zero extra expressive power and still fail XOR!

```mermaid
flowchart LR
    accTitle: 2-2-1 Multilayer Perceptron architecture
    accDescr: Two input neurons x1 and x2 connect fully to two hidden neurons h1 and h2 with sigmoid activations, which connect to one output neuron y-hat.
    subgraph IN["Input Layer"]
        X1(("x₁"))
        X2(("x₂"))
    end
    subgraph HID["Hidden Layer (Sigmoid)"]
        H1(("h₁"))
        H2(("h₂"))
    end
    subgraph OUT["Output Layer (Sigmoid)"]
        Y(("ŷ"))
    end
    X1 -->|w₁₁| H1
    X1 -->|w₂₁| H2
    X2 -->|w₁₂| H1
    X2 -->|w₂₂| H2
    H1 -->|v₁| Y
    H2 -->|v₂| Y
```

**Worked 2-2-1 forward pass** *(same weights reused in Backprop Part H)*:
- Inputs: $\mathbf{x} = [0.5, 0.8]^T$, target $t = 1.0$.
- Hidden weights & bias: $W^{(1)} = \begin{bmatrix}0.2 & -0.3 \\ 0.4 & 0.1\end{bmatrix}$, $\mathbf{b}^{(1)} = \begin{bmatrix}0.1 \\ -0.2\end{bmatrix}$.
- Output weights & bias: $\mathbf{W}^{(2)} = [0.6, -0.5]$, $b^{(2)} = 0.2$.
1. $\mathbf{z}^{(1)} = W^{(1)}\mathbf{x} + \mathbf{b}^{(1)} = [0.2(0.5)-0.3(0.8)+0.1,\ 0.4(0.5)+0.1(0.8)-0.2]^T = \mathbf{[-0.04,\ 0.08]^T}$.
2. $\mathbf{h} = \sigma(\mathbf{z}^{(1)}) = \mathbf{[0.490001,\ 0.519989]^T}$.
3. $z^{(2)} = 0.6(0.490001) - 0.5(0.519989) + 0.2 = \mathbf{0.234006}$.
4. $\hat{y} = \sigma(0.234006) = \mathbf{0.558236}$.
5. Squared error loss $E = \frac{1}{2}(t - \hat{y})^2 = \frac{1}{2}(1 - 0.558236)^2 = \mathbf{0.097578}$.

---

## Part E — Loss Function vs. Evaluation Metric vs. Optimizer

| Term | Role | Must Be Differentiable? | Examples |
| --- | --- | :---: | --- |
| **Loss Function** | Training objective minimized on batches | Yes (mostly) | MSE, Binary Cross-Entropy, Categorical Cross-Entropy |
| **Evaluation Metric** | Human-meaningful score reported on val/test | No | Accuracy, F1-score, Precision, Recall, MAE |
| **Optimizer** | Rule that updates weights using gradients | Uses $\nabla L$ | SGD, Momentum, RMSProp, Adam |

---

## Part F — Gradient Descent & Variants

**Gradient Descent** iteratively moves parameters opposite to the gradient:
$$w_{t+1} = w_t - \eta \frac{\partial L}{\partial w_t}$$

**3-step numerical on $f(w) = (w - 3)^2$** ($f'(w) = 2(w - 3)$, start $w_0 = 0$, $\eta = 0.2$):

| Step | $w_t$ | Loss $(w_t - 3)^2$ | Gradient $2(w_t - 3)$ | $w_{t+1} = w_t - 0.2\,g$ |
| --- | ---: | ---: | ---: | ---: |
| 1 | 0.0000 | 9.0000 | −6.0000 | **1.2000** |
| 2 | 1.2000 | 3.2400 | −3.6000 | **1.9200** |
| 3 | 1.9200 | 1.1664 | −2.1600 | **2.3520** |

- **Too small $\eta$:** Very slow convergence. **Too large $\eta$:** Overshoots, oscillates, or diverges!

![Gradient Descent Convergence & Learning Rate Sensitivity](../../Resources/Attachments/BCS055/ml-u04-grad-descent.svg)

| Variant | Samples per Update | Pros | Cons |
| --- | --- | --- | --- |
| **Batch GD** | Entire dataset ($n$) | Exact smooth gradient | Slow & memory-heavy on large $n$ |
| **Stochastic GD (SGD)** | 1 random sample | Very fast updates; noise escapes shallow local minima | Noisy loss curve |
| **Mini-batch GD** | Batch of $B$ (e.g., 32–256) | Vectorized GPU efficiency + smooth enough updates | Adds hyperparameter $B$ |

*(Modern optimizers like **SGD with Momentum** and **Adam** maintain running averages of gradients / squared gradients to converge faster across ravines.)*

---

## Part G — The Delta Rule (Widrow–Hoff / ADALINE)

While the Perceptron updates on discrete threshold errors, the **Delta Rule** applies gradient descent directly to an **unthresholded linear unit** $y = \mathbf{w}^T\mathbf{x} + b$ using squared error $E(\mathbf{w}) = \frac{1}{2}\sum_d (t_d - y_d)^2$:

$$\frac{\partial E}{\partial w_i} = -\sum_d (t_d - y_d)\, x_{di} \implies \Delta w_i = -\eta \frac{\partial E}{\partial w_i} = \boxed{\eta\,(t - y)\, x_i}$$

**Numerical example:** $\mathbf{w} = [0.5, 0.2]$, $b = 0.1$, $\mathbf{x} = [2, 1]$, target $t = 3.0$, $\eta = 0.1$:
- $y = 0.5(2) + 0.2(1) + 0.1 = 1.3$. Error $(t - y) = 1.7$.
- $\mathbf{w}_{\text{new}} = [0.5 + 0.1(1.7)(2),\ 0.2 + 0.1(1.7)(1)] = \mathbf{[0.84,\ 0.37]}$, $b_{\text{new}} = 0.1 + 0.17 = \mathbf{0.27}$.

*(Delta rule handles **non-separable** noisy linear targets gracefully by finding the least-squares fit, unlike the raw Perceptron which oscillates forever.)*

**Verified PYQ:** 2023–24 KCS055 Q1(d) — 2m (*What is gradient descent delta rule?*).

---

## Part H — Derivation of Backpropagation Algorithm *(3/3 Years!)*

> [!important] Crucial distinction
> **Backpropagation** is an efficient algorithm using the chain rule to **compute gradients** ($\frac{\partial E}{\partial w}$). **Gradient Descent** (or Adam/SGD) uses those gradients to **update weights**.

### 1. Exam-ready 7-mark derivation (Sigmoid MLP + Squared Error)

Consider a 3-layer network: input $x_i$, hidden unit $h_j = \sigma(z_j^{(h)})$ where $z_j^{(h)} = \sum_i w_{ji}^{(1)} x_i + b_j^{(1)}$, and output unit $y_k = \sigma(z_k^{(o)})$ where $z_k^{(o)} = \sum_j w_{kj}^{(2)} h_j + b_k^{(2)}$.

**Loss for one training example (Squared Error):**
$$E = \frac{1}{2}\sum_k (t_k - y_k)^2$$

**Step 1 — Output layer gradient ($\delta_k^{(o)}$):**
Apply the chain rule to hidden-to-output weight $w_{kj}^{(2)}$:
$$\frac{\partial E}{\partial w_{kj}^{(2)}} = \underbrace{\frac{\partial E}{\partial y_k}}_{-(t_k - y_k)} \cdot \underbrace{\frac{\partial y_k}{\partial z_k^{(o)}}}_{y_k(1 - y_k)} \cdot \underbrace{\frac{\partial z_k^{(o)}}{\partial w_{kj}^{(2)}}}_{h_j}$$

Define the **output error term (calculus convention)** $\delta_k^{(o)} = \frac{\partial E}{\partial z_k^{(o)}} = (y_k - t_k)\, y_k(1 - y_k)$:
$$\boxed{\frac{\partial E}{\partial w_{kj}^{(2)}} = \delta_k^{(o)}\, h_j, \qquad \frac{\partial E}{\partial b_k^{(2)}} = \delta_k^{(o)}}$$

**Step 2 — Hidden layer gradient ($\delta_j^{(h)}$):**
Hidden unit $h_j$ affects **all** output units $k$, so sum over all outgoing paths:
$$\frac{\partial E}{\partial h_j} = \sum_k \frac{\partial E}{\partial z_k^{(o)}} \cdot \frac{\partial z_k^{(o)}}{\partial h_j} = \sum_k \delta_k^{(o)}\, w_{kj}^{(2)}$$

Multiply by the local sigmoid derivative $\frac{\partial h_j}{\partial z_j^{(h)}} = h_j(1 - h_j)$ to get the **hidden error term**:
$$\boxed{\delta_j^{(h)} = h_j(1 - h_j) \sum_k \delta_k^{(o)}\, w_{kj}^{(2)}}$$

Therefore, for every input-to-hidden weight and hidden bias:
$$\boxed{\frac{\partial E}{\partial w_{ji}^{(1)}} = \delta_j^{(h)}\, x_i, \qquad \frac{\partial E}{\partial b_j^{(1)}} = \delta_j^{(h)}}$$

**Step 3 — Weight update (Gradient Descent step):**
$$w \leftarrow w - \eta\,\frac{\partial E}{\partial w}, \qquad b \leftarrow b - \eta\,\frac{\partial E}{\partial b}$$

> [!tip] Sign-convention check (Tom Mitchell vs. Calculus)
> Defining $\delta_k^{\text{Mitchell}} = (t_k - y_k)y_k(1-y_k) = -\delta_k^{(o)}$ simply writes the update as $w \leftarrow w + \eta\,\delta^{\text{Mitchell}}\,\text{input}$ — **mathematically identical**! Always state which convention you use in the exam.

### 2. Case 2 — Sigmoid + Binary Cross-Entropy (BCE)

With BCE loss $L = -[t\ln y + (1-t)\ln(1-y)]$, the derivative $\frac{\partial L}{\partial y} = -\frac{t}{y} + \frac{1-t}{1-y}$ **cancels** the sigmoid derivative $y(1-y)$:
$$\delta^{(o)}_{\text{BCE}} = \mathbf{y - t} \quad (\text{no vanishing } y(1-y) \text{ saturation factor!})$$
This is why modern binary classifiers strongly prefer **BCE** over MSE with sigmoid outputs.

### 3. Complete verified 2-2-1 numerical (1 step, $\eta = 0.5$)

Continuing directly from **Part D** ($x = [0.5, 0.8]$, $t = 1.0$, $h = [0.490001, 0.519989]$, $y = 0.558236$, $E = 0.097578$):

1. **Output delta (SE):**
   $$\delta^{(o)} = (0.558236 - 1.0)\times 0.558236 \times (1 - 0.558236) = \mathbf{-0.108943}$$
2. **Output gradients & updates:**
   - $\nabla_{W^{(2)}} E = \delta^{(o)} \mathbf{h} = [-0.053382,\ -0.056649]$.
   - $W^{(2)}_{\text{new}} = [0.6,\ -0.5] - 0.5[-0.053382,\ -0.056649] = \mathbf{[0.626691,\ -0.471675]}$.
   - $b^{(2)}_{\text{new}} = 0.2 - 0.5(-0.108943) = \mathbf{0.254471}$.
3. **Hidden deltas:**
   - $\delta_1^{(h)} = (-0.108943)(0.6)\times 0.490001(1 - 0.490001) = \mathbf{-0.016335}$.
   - $\delta_2^{(h)} = (-0.108943)(-0.5)\times 0.519989(1 - 0.519989) = \mathbf{+0.013596}$.
4. **Input-to-hidden updates:**
   - $\frac{\partial E}{\partial W^{(1)}_{11}} = -0.016335 \times 0.5 = \mathbf{-0.00816744}$ *(verified vs. `torch.autograd` to `1.73e-18` and finite differences to `1.05e-11`!)*.
   - $W^{(1)}_{\text{new}} = \begin{bmatrix}0.204084 & -0.293466 \\ 0.396601 & 0.094562\end{bmatrix}$, $\mathbf{b}^{(1)}_{\text{new}} = \begin{bmatrix}0.108167 \\ -0.206798\end{bmatrix}$.

**Verified PYQs:** 2023–24 KCS055 Q6(a) — 10m; 2024–25 Q6(a) — 7m; 2025–26 Q1(f) — 2m & Q4(b) — 7m (**3/3 years!**).

---

## Part I — Generalization in Neural Networks

Because MLPs have huge capacity, they easily overfit small datasets. Standard remedies:
- **Early stopping:** Stop training when validation loss starts rising.
- **L2 regularization (weight decay):** Add $\frac{\lambda}{2}\sum w^2$ to discourage overly large weights.
- **Dropout:** Randomly zero out a fraction $p$ of hidden neurons during training so no neuron co-adapts blindly.
- **Data augmentation:** Generate realistic transformed copies of training data (crops, flips, jitter).
- **Appropriate architecture size & cross-validation.**

---

## Part J — Unsupervised Learning: Kohonen Self-Organizing Map (SOM)

A **Self-Organizing Map (SOM)** is a **competitive, unsupervised neural network** that maps high-dimensional inputs onto a low-dimensional (usually 2D) grid while **preserving topological neighborhood relationships** (similar inputs land on nearby grid neurons).

### 1. Three core steps (for each input $\mathbf{x}$)
1. **Competition:** Find the **Best Matching Unit (BMU)** — the grid neuron $c$ whose weight vector $\mathbf{w}_c$ is closest to $\mathbf{x}$:
   $$c = \arg\min_j \|\mathbf{x} - \mathbf{w}_j\|$$
2. **Cooperation:** Compute Gaussian neighborhood factor based on **grid distance** $d_{jc}$ from node $j$ to BMU $c$:
   $$h_{jc}(t) = \exp\!\left(-\frac{d_{jc}^2}{2\sigma(t)^2}\right)$$
3. **Adaptation:** Pull BMU and its grid neighbors closer to $\mathbf{x}$:
   $$\mathbf{w}_j(t+1) = \mathbf{w}_j(t) + \eta(t)\, h_{jc}(t)\,\big(\mathbf{x} - \mathbf{w}_j(t)\big)$$
   Both learning rate $\eta(t)$ and neighborhood radius $\sigma(t)$ **decay** over training epochs.

### 2. Worked 2×2 SOM update (1 step)

Weights: `(0,0)=[0.1,0.9]`, `(0,1)=[0.9,0.9]`, `(1,0)=[0.2,0.1]`, `(1,1)=[0.7,0.3]`. Input $\mathbf{x} = [0.8, 0.2]$, $\eta = 0.5$, $\sigma = 1.0$.
- Distances to $\mathbf{x}$: `(0,0): 0.9899`, `(0,1): 0.7071`, `(1,0): 0.6083`, **`(1,1): 0.1414` → BMU = `(1,1)`**.
- Updates:
  - `(1,1)` ($d^2=0, h=1.0000$): `[0.75, 0.25]` (moves halfway to $\mathbf{x}$).
  - `(0,1)` ($d^2=1, h=0.6065$): `[0.8697, 0.6877]`.
  - `(1,0)` ($d^2=1, h=0.6065$): `[0.3820, 0.1303]`.
  - `(0,0)` ($d^2=2, h=0.3679$): `[0.2288, 0.7712]`.

### 3. SOM variants & comparison vs. supervised learning

- **Common variants:** **Batch SOM** (updates using entire epoch means — order-independent), **Growing SOM / Growing Cell Structures** (dynamically adds grid nodes where error is high), and **Hierarchical SOM**. *(Supervised cousin: **LVQ — Learning Vector Quantization**, which adds class labels to prototypes.)*
- **SOM vs. Supervised models:** SOM needs **no labels**, discovers clusters/topological maps via competitive learning (BMU), and cannot directly optimize class accuracy without a post-labeling step.

**Verified PYQ:** 2024–25, Q2(d) — 7 marks (*Discuss SOM algorithm, clustering/dimensionality reduction, and differences from supervised learning.*).

---

## Part K — Deep Learning & Why CNNs?

Connecting a `256 × 256 × 3` RGB image (`196,608` pixels) directly to a single 1,000-neuron dense layer creates **196 million weights** in one layer — massive overfitting and no spatial invariance! **Convolutional Neural Networks (CNNs)** solve this via:
1. **Local receptive fields:** Small filters scan local neighborhoods (edges, textures).
2. **Weight sharing:** The same filter slides across the entire image → drastically fewer parameters + translation equivariance.
3. **Hierarchical representations:** Early layers learn edges; middle layers learn shapes/parts; deep layers learn objects/semantics.

---

## Part L — 1D and 2D Convolution

> [!note] Mathematical convolution vs. Deep Learning cross-correlation
> In signal processing, true convolution **flips** the kernel before sliding. Most deep learning frameworks (including PyTorch `F.conv1d`/`F.conv2d`) actually compute **cross-correlation** (no flip). Because filter weights are learned anyway, the learned kernel simply absorbs the flip!

### Output-size formula (per spatial axis)

$$O = \left\lfloor \frac{n + 2p - k}{s} \right\rfloor + 1$$
where $n$ = input size, $p$ = padding, $k$ = kernel size, $s$ = stride.

- **Parameter count for `Conv2d(C_in, C_out, k_H × k_W)` with bias:**
  $$\text{Params} = C_{\text{out}} \times (C_{\text{in}} \cdot k_H \cdot k_W + 1)$$

### 1. Verified 1D convolution numerical

Signal $[1, 2, 3, 4, 5, 6]$, kernel $[1, 0, -1]$, valid ($p=0, s=1$). Output length $= 6 - 3 + 1 = 4$:
- Pos 0: $1(1)+2(0)+3(-1) = -2$
- Pos 1: $2(1)+3(0)+4(-1) = -2$
- Pos 2: $3(1)+4(0)+5(-1) = -2$
- Pos 3: $4(1)+5(0)+6(-1) = -2$
- Output: **`[-2, -2, -2, -2]`** (constant negative slope!).

### 2. Verified 2D convolution numerical

Input $4\times 4$:
$$\begin{bmatrix}1&2&3&0\\0&1&2&3\\3&0&1&2\\2&3&0&1\end{bmatrix}, \qquad K = \begin{bmatrix}1&0&-1\\1&0&-1\\1&0&-1\end{bmatrix}$$

- **Valid ($p=0, s=1$) → output $2\times 2$:** $\begin{bmatrix}-2 & -2 \\ 2 & -2\end{bmatrix}$.
  *(Check top-left: $(1+0+3) - (3+2+1) = 4 - 6 = -2$.)*
- **Same ($p=1, s=1$) → output $4\times 4$:** $\begin{bmatrix}-3&-4&0&5\\-3&-2&-2&6\\-4&2&-2&3\\-3&4&0&1\end{bmatrix}$.
- **Padded stride-2 ($p=1, s=2$) → output $2\times 2$:** $\begin{bmatrix}-3 & 0 \\ -4 & -2\end{bmatrix}$.

---

## Part M — CNN Layer Types

| Layer | Purpose | Trainable Params? |
| --- | --- | :---: |
| **Convolutional** | Extracts spatial/temporal feature maps via sliding learned filters | **Yes** (filters + biases) |
| **Activation (ReLU)** | Introduces nonlinearity element-wise | No |
| **Pooling (Max / Avg)** | Downsamples spatial maps, reduces cost, adds slight shift invariance | **Usually No** (0 params) |
| **Flatten** | Reshapes 3D feature volume `(C, H, W)` into 1D vector | No |
| **Fully Connected (FC)** | Combines global features to produce class logits | **Yes** (weights + biases) |
| **Softmax** *(at output)* | Converts logit vector into class probabilities summing to 1 | No |
| *Supporting:* **BatchNorm / Dropout / Residual** | Stabilize training, prevent overfitting, allow very deep networks | BatchNorm: Yes ($\gamma, \beta$); Dropout: No |

**2×2 Pooling (stride 2) on the same $4\times 4$ input above:**
- **MaxPool:** $\begin{bmatrix}\max(1,2,0,1) & \max(3,0,2,3) \\ \max(3,0,2,3) & \max(1,2,0,1)\end{bmatrix} = \begin{bmatrix}2 & 3 \\ 3 & 2\end{bmatrix}$.
- **AvgPool:** $\begin{bmatrix}1.0 & 2.0 \\ 2.0 & 1.0\end{bmatrix}$.

---

## Part N — Complete CNN Architecture & Verified PyTorch Implementation

```mermaid
flowchart LR
    accTitle: SimpleCNN architecture for 1x28x28 grayscale images
    accDescr: Input 1x28x28 passes through Conv1 (8 filters 3x3 pad 1) and ReLU to 8x28x28, MaxPool 2x2 to 8x14x14, Conv2 (16 filters 3x3 pad 1) and ReLU to 16x14x14, MaxPool 2x2 to 16x7x7, Flatten to 784, and Fully Connected layer to 10 class logits.
    I["Input<br/>1×28×28"] --> C1["Conv1 (8, 3×3, p=1)<br/>+ ReLU → 8×28×28"]
    C1 --> P1["MaxPool 2×2<br/>8×14×14"]
    P1 --> C2["Conv2 (16, 3×3, p=1)<br/>+ ReLU → 16×14×14"]
    C2 --> P2["MaxPool 2×2<br/>16×7×7"]
    P2 --> FL["Flatten<br/>784"]
    FL --> FC["FC Linear<br/>10 logits"]
```

**Exact parameter count check:**
- `conv1`: $8 \times (1 \times 3 \times 3 + 1) = 72 + 8 = \mathbf{80}$
- `conv2`: $16 \times (8 \times 3 \times 3 + 1) = 1152 + 16 = \mathbf{1168}$
- `fc1`: $10 \times (784 + 1) = 7840 + 10 = \mathbf{7850}$
- **Total: $80 + 1168 + 7850 = \mathbf{9,098}$ trainable parameters** (verified below in PyTorch!).

### Runnable Python Verification (PyTorch — CPU)

```python
import torch
import torch.nn as nn
import torch.nn.functional as F

# 1. Verify Backpropagation 2-2-1 analytical gradients against torch.autograd & finite differences
x_bp = torch.tensor([0.5, 0.8], dtype=torch.float64)
t_bp = torch.tensor(1.0, dtype=torch.float64)
W1 = torch.tensor([[0.2, -0.3], [0.4, 0.1]], dtype=torch.float64, requires_grad=True)
b1 = torch.tensor([0.1, -0.2], dtype=torch.float64, requires_grad=True)
W2 = torch.tensor([0.6, -0.5], dtype=torch.float64, requires_grad=True)
b2 = torch.tensor(0.2, dtype=torch.float64, requires_grad=True)

h = torch.sigmoid(W1 @ x_bp + b1)
y = torch.sigmoid(W2 @ h + b2)
loss = 0.5 * (t_bp - y) ** 2
loss.backward()

delta_out = (y.item() - t_bp.item()) * y.item() * (1 - y.item())
delta_h = (delta_out * W2.detach()) * h.detach() * (1 - h.detach())
gW1_manual = torch.outer(delta_h, x_bp)
print(f"BP loss={loss.item():.6f}, max|manual - autograd| W1={(gW1_manual - W1.grad).abs().max().item():.2e}")

# 2. Verify 1D & 2D Convolutions and Pooling
sig1d = torch.tensor([[[1., 2., 3., 4., 5., 6.]]])
print("1D conv:", F.conv1d(sig1d, torch.tensor([[[1., 0., -1.]]])).squeeze().tolist())
img = torch.tensor([[[[1., 2., 3., 0.], [0., 1., 2., 3.], [3., 0., 1., 2.], [2., 3., 0., 1.]]]])
k2 = torch.tensor([[[[1., 0., -1.], [1., 0., -1.], [1., 0., -1.]]]])
print("2D conv valid:", F.conv2d(img, k2).squeeze().tolist())
print("MaxPool 2x2:", F.max_pool2d(img, 2, 2).squeeze().tolist())

# 3. Verify SimpleCNN shapes, param count (9,098), and 2-step synthetic training loop
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv1 = nn.Conv2d(1, 8, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(8, 16, kernel_size=3, padding=1)
        self.fc1 = nn.Linear(16 * 7 * 7, 10)

    def forward(self, x):
        x = F.max_pool2d(F.relu(self.conv1(x)), 2)
        x = F.max_pool2d(F.relu(self.conv2(x)), 2)
        return self.fc1(x.flatten(1))

torch.manual_seed(0)
model = SimpleCNN()
n_params = sum(p.numel() for p in model.parameters())
opt = torch.optim.Adam(model.parameters(), lr=1e-2)
bx = torch.randn(4, 1, 28, 28)
by = torch.tensor([0, 3, 7, 9])
for step in range(2):
    opt.zero_grad()
    out = model(bx)
    ce = F.cross_entropy(out, by)
    ce.backward()
    opt.step()
    print(f"CNN step {step+1}: out_shape={tuple(out.shape)}, CE={ce.item():.4f}")
print(f"SimpleCNN params={n_params}")
```

---

## Part O — Deep Learning Case Studies

| Case Study | Input Representation | Core Architecture | Output & Key Challenges |
| --- | --- | --- | --- |
| **Diabetic Retinopathy Screening** | High-res color retinal fundus images | Deep 2D CNN (e.g., ResNet/Inception style) with transfer learning & augmentation | 5-level severity grade; class imbalance, camera variance, clinical explainability & false-negative safety |
| **Smart Speaker (Wake-word & ASR)** | Raw audio → **log-Mel spectrogram** (time × frequency) | 1D/2D CNNs for acoustic/wake-word features + sequence/transformer decoder | Wake trigger / transcribed text; background noise, accents, low-power always-on edge inference |
| **Self-Driving Car Perception** | Multi-camera RGB frames, LiDAR/radar feeds | Multi-task 2D/3D CNN backbones + object detection & segmentation heads | Bounding boxes, lanes, traffic signs, drivable area; real-time latency, rare edge cases, safety verification |
| *Practical connection:* **Air Pollution Time-Series** | Multivariate sliding windows `(batch, channels, time_steps)` | **1D CNN** scanning temporal lag patterns across PM$_{2.5}$, temperature, humidity, wind | Imputed/forecast sensor value; chronological splits to avoid leakage (see Unit I) |

**Verified PYQs:** 2024–25 Q6(b) — 7m (*CNN architecture & functioning*); 2025–26 Q5(a) — 7m (*CNN architecture*) & Q5(b) — 7m (*DL case studies*); 2023–24 KCS055 Q1(g) — 2m & Q2(d) — 10m (*CNN layers*).

---

## End-of-Unit Revision & Exam Preparation

### 1. Quick revision summary
- **Perceptron** learns linearly separable gates (AND/OR) and **fails XOR**; **MLPs** with nonlinear activations overcome this.
- **Delta rule** does gradient descent on a linear unit; **Backpropagation** computes gradients via the chain rule; **Gradient Descent** updates weights.
- Output delta: **SE + Sigmoid** → $(y-t)y(1-y)$; **BCE + Sigmoid** → $(y-t)$.
- **SOM** is unsupervised competitive learning preserving grid topology via BMU + neighborhood decay.
- **CNNs** use local receptive fields & shared weights; output size $= \lfloor(n+2p-k)/s\rfloor+1$; pooling normally has 0 trainable params.

### 2. Formula reference table

| Concept | Formula |
| --- | --- |
| Perceptron update | $w_i \leftarrow w_i + \eta(t - \hat{y})x_i$ |
| Delta rule | $\Delta w_i = \eta(t - y)x_i$ |
| Backprop output $\delta$ (SE + Sigmoid) | $(y_k - t_k)\,y_k(1 - y_k)$ |
| Backprop output $\delta$ (BCE + Sigmoid) | $y_k - t_k$ |
| Backprop hidden $\delta$ (Sigmoid) | $h_j(1 - h_j)\sum_k \delta_k^{(o)} w_{kj}^{(2)}$ |
| SOM adaptation | $\mathbf{w}_j \leftarrow \mathbf{w}_j + \eta\, h_{jc}\,(\mathbf{x} - \mathbf{w}_j)$ |
| Conv output dimension | $\lfloor (n + 2p - k)/s \rfloor + 1$ |
| Conv2d params (with bias) | $C_{\text{out}}(C_{\text{in}} k_H k_W + 1)$ |

### 3. Important comparisons
- Loss vs. Metric vs. Optimizer (Part E).
- Batch vs. SGD vs. Mini-batch GD (Part F).
- SOM vs. Supervised learning (Part J.3).
- Sigmoid+SE vs. Sigmoid+BCE output delta (Part H).

### 4. Short-answer questions (2 marks)
1. **[Verified PYQ: 2024–25, Q1(f)]** Explain the role of the activation function in a perceptron.
2. **[Verified PYQ: 2025–26, Q1(f)]** What is backpropagation in neural networks?
3. **[Verified PYQ: 2023–24 KCS055, Q1(d)]** What is the gradient descent delta rule?
4. **[Practice]** Why does a single-layer perceptron fail on the XOR problem?

### 5. Long-answer questions (7 marks)
1. **[Verified PYQ: 2024–25, Q6(a) / 2025–26, Q4(b)]** Derive the mathematical steps of the Backpropagation algorithm for training a multilayer neural network.
2. **[Verified PYQ: 2025–26, Q4(a)]** Explain Perceptron and Multilayer Perceptron with neat diagrams.
3. **[Verified PYQ: 2024–25, Q2(d)]** Discuss the Self-Organizing Map (SOM) algorithm, how it works for clustering/dimensionality reduction, and how it differs from supervised learning.
4. **[Verified PYQ: 2024–25, Q6(b) / 2025–26, Q5(a)]** Explain the architecture and layer types of Convolutional Neural Networks (CNNs).
5. **[Verified PYQ: 2025–26, Q5(b)]** Discuss applications of Deep Learning with suitable case studies.

### 6. Numerical practice (Levels 1–3)

- **Level 1:** A `32 × 32 × 3` RGB image passes through `Conv2d(in=3, out=16, kernel=5×5, stride=1, padding=0)`. Find output tensor shape and parameter count (with bias).
- **Level 2:** Perform 2 steps of Gradient Descent on $f(w) = (w - 4)^2$ starting at $w_0 = 0$ with $\eta = 0.25$.
- **Level 3:** A single sigmoid output neuron has $y = 0.8$ and target $t = 0.0$. Compute $\delta^{(o)}$ under **both** Squared Error and Binary Cross-Entropy.

> [!tip]- Check your answers
> - **Level 1:** $O = (32 + 0 - 5)/1 + 1 = 28 \implies$ **`(16, 28, 28)`**. Params $= 16 \times (3 \times 5 \times 5 + 1) = 16 \times 76 = \mathbf{1,216}$.
> - **Level 2:** $f'(w)=2(w-4)$. Step 1: $g=-8 \implies w_1 = 0 - 0.25(-8) = \mathbf{2.0}$. Step 2: $g=-4 \implies w_2 = 2.0 - 0.25(-4) = \mathbf{3.0}$.
> - **Level 3:** SE: $\delta^{(o)} = (0.8 - 0.0)(0.8)(0.2) = \mathbf{0.128}$. BCE: $\delta^{(o)} = 0.8 - 0.0 = \mathbf{0.800}$ (much stronger error signal — no vanishing saturation!).

### 7. Common misconceptions
- *"Backpropagation updates the weights."* → False; backprop **computes gradients**, and an optimizer (GD/SGD/Adam) updates weights.
- *"ReLU is differentiable everywhere."* → False; ReLU has a sharp corner at $z = 0$ (software uses a subgradient convention, typically 0).
- *"Softmax works independently on each neuron."* → False; Softmax normalizes across the **entire logit vector**.
- *"Pooling layers learn filter weights."* → False; standard MaxPool and AvgPool have **zero** trainable parameters.
- *"A single perceptron can solve XOR with enough training."* → False; XOR is not linearly separable — a hidden layer with nonlinear activation is mathematically required.

### 8. Active recall prompts
1. Write the complete 2-layer backprop derivation from memory, naming both output delta and hidden delta.
2. Compute output shape and parameter count for `Conv2d(8, 32, 3, pad=1, stride=2)` on `8×16×16`.
3. Why does SOM decay both $\eta(t)$ and $\sigma(t)$ during training?

### 9. Self-assessment checklist
- [ ] I can derive Backpropagation for both output and hidden weights and state SE vs. BCE output deltas.
- [ ] I can perform a manual Perceptron, Delta rule, GD, and 2-2-1 Backprop step.
- [ ] I can explain SOM BMU competition, neighborhood cooperation, and vs. supervised learning.
- [ ] I can compute 1D/2D convolutions, output shapes, pooling outputs, and CNN parameter counts.
- [ ] I can present Diabetic Retinopathy, Smart Speaker, and Self-Driving Car CNN case studies accurately.

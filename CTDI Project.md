---
title: "CTDI — Research Paper Deep Dive"
aliases:
  - CTDI
  - CNN-Transformer Air Pollution Imputation
tags:
  - research/air-pollution
  - research/ctdi
  - machine-learning/imputation
  - deep-learning/transformer
  - project/hong-kong
created: 2026-12-12
status: studied
paper-doi: "10.1109/TBDATA.2025.3533882"
---

# CTDI — Research Paper Deep Dive

> [!abstract] Research objective
> Reconstruct missing historical air pollution measurements by jointly exploiting cross-pollutant, spatial and temporal relationships. CTDI combines pointwise CNN feature transformations and sequential spatial–temporal Transformer units.

**Paper:** CTDI: CNN-Transformer-Based Spatial-Temporal Missing Air Pollution Data Imputation  
**Authors:** Yangwen Yu, Victor O. K. Li, Jacqueline C. K. Lam, Kelvin Chan and Qi Zhang  
**Journal:** IEEE Transactions on Big Data, 11(5), September/October 2025, pp. 2443–2456  
**DOI:** [10.1109/TBDATA.2025.3533882](https://doi.org/10.1109/TBDATA.2025.3533882)  
**Publication timeline:** received 7 March 2024; revised 13 January 2025; accepted 20 January 2025; published online 27 January 2025; current version 4 September 2025.  
**Context:** Hong Kong multi-station pollution imputation project; CTDI reproduction, conditional diffusion and context-embedding experiments.

> [!info] How to read this note
> The 14 sections correspond to the uploaded PDF's page numbers (not its printed IEEE page numbers). Source references identify the relevant page, equation, figure or table. Diagrams are original explanatory redraws, and result charts are reconstructed from the paper's reported values. Examples are illustrative, not measured Hong Kong values. Project suggestions are deliberately separated from the original authors' findings. Supplementary Appendices A and B were not included in the uploaded PDF, and the current project repository was not audited here.

## Navigation

| PDF page | Topic | Priority |
|---|---|---|
| 1 | [[#Page 1 — Problem and motivation]] | High |
| 2 | [[#Page 2 — Novelty and related work]] | High |
| 3 | [[#Page 3 — Attention, IDW and windowing]] | Critical |
| 4 | [[#Page 4 — Masking, CNN and Transformer blocks]] | Critical |
| 5 | [[#Page 5 — Tensor operations, loss and dataset split]] | Critical |
| 6 | [[#Page 6 — Dataset and missingness statistics]] | Critical |
| 7 | [[#Page 7 — Experimental protocol]] | Critical |
| 8 | [[#Page 8 — Random missingness results]] | High |
| 9 | [[#Page 9 — Realistic missingness and auxiliary features]] | Critical |
| 10 | [[#Page 10 — Historical masks and correlation analysis]] | High |
| 11 | [[#Page 11 — Conclusions and future work]] | Critical |
| 12 | [[#Page 12 — Acknowledgment and related literature]] | Medium |
| 13 | [[#Page 13 — Technical foundations and data sources]] | High |
| 14 | [[#Page 14 — Author biographies]] | Low |
| Synthesis | [[#Project synthesis — From CTDI to our research]] | Critical |
| Audit | [[#Implementation and research audit checklist]] | Critical |
| Recall | [[#Active recall and exercises]] | Revision |

## One-minute mental model

![[CTDI-assets/03-ctdi-architecture.png]]

| Component | Question it answers |
|---|---|
| IDW | How can weather or traffic readings be mapped to pollution stations? |
| Sliding window | How can a long time series become trainable samples? |
| Binary mask | Which values can the model observe? |
| First 1×1 CNN | What combinations of features are useful? |
| Spatial Transformer | Which station representations are relevant? |
| Temporal Transformer | Which hourly representations are relevant? |
| Final 1×1 CNN | How do latent features become reconstructed channels? |
| Coupled loss | How should errors at hidden and observed positions be penalized? |

---

## Page 1 — Problem and motivation

*Source: PDF p. 1 / IEEE 2443, abstract and introduction.*

### What is missing-data imputation?

Air quality data enables pollution analysis, exposure studies, policy decisions and health-related monitoring. Real monitoring networks nevertheless have gaps from equipment failures, power outages, communications problems and maintenance. Sparse station coverage and less precise mobile sensors create further challenges.

Consider an illustrative PM2.5 matrix (µg/m³):

| Station | 08:00 | 09:00 | 10:00 | 11:00 |
|---|---:|---:|---:|---:|
| Mong Kok | 35 | 40 | ? | 42 |
| Central | 32 | 38 | 40 | 41 |
| Sha Tin | 25 | ? | ? | 31 |
| Tai Po | 22 | 24 | 28 | 30 |

Imputation estimates the unknown historical values from available observations. A missing estimate is not a measured fact; it should retain provenance.

![[CTDI-assets/01-imputation-forecasting.png]]

| Forecasting | Retrospective imputation |
|---|---|
| Estimates future unknown values | Estimates gaps in existing observations |
| Uses data available at forecast time | Can use information on both sides of a gap |
| Predicts what may happen | Reconstructs what likely happened |

> [!important] Project scope
> Our primary problem is retrospective spatiotemporal imputation. Bidirectional context is legitimate if it is actually available at inference time. A real-time or causal recovery experiment needs a separate protocol that excludes future information.

### Why spatiotemporal?

![[CTDI-assets/02-three-dependencies.png]]

- **Spatial:** stations can share pollution conditions because of geography, emissions or similar environments.
- **Temporal:** pollution at one hour is related to neighboring and sometimes more distant hours.
- **Cross-feature:** pollutants and environmental features may contain useful information about one another.

CTDI addresses cross-feature dependencies with 1×1 CNNs and station/time dependencies with two Transformer units. Its abstract reports performance on artificial and historical missingness patterns, with a particularly important temporal Transformer. The strength of those claims must be checked against the actual results tables (see pages 8–11).

---

## Page 2 — Novelty and related work

*Source: PDF p. 2 / IEEE 2444, contributions and Section II.*

### Five contributions claimed by the authors

1. A CNN–Transformer architecture for multi-pollutant reconstruction.
2. IDW spatial alignment and overlapping 24-hour tensors using a 1-hour stride.
3. Simultaneous recovery of several pollution types via cross-channel learning.
4. Spatial and temporal Transformer units to learn long-range relationships; the authors present this as a novel application to pollution recovery.
5. Analysis of actual Hong Kong sensor missingness and evaluation using realistic patterns.

The novelty is in the combination and application, not the invention of convolution, attention or IDW. A novelty claim for our project must likewise establish a concrete unresolved problem and experimental evidence that our proposed method addresses it.

```mermaid
flowchart TD
    A[Missing-data imputation] --> B[Statistical]
    A --> C[Machine learning]
    A --> D[Deep learning]
    B --> B1[Mean / MICE]
    C --> C1[KNN / MissForest]
    D --> D1[CNN / GCN]
    D --> D2[RNN / LSTM]
    D --> D3[Transformer]
```

| Approach | Mechanism | Main trade-off |
|---|---|---|
| Mean | Average observations | Cheap but ignores complex relationships |
| Multiple imputation / MICE | Several plausible fills; iterative conditional models in MICE | Depends on statistical assumptions and model specification |
| KNN | Find similar observations | Sensitive to feature scaling, distance and available overlap |
| MissForest | Iteratively predict features with Random Forests | More flexible but can be expensive |
| MIDA | Denoising autoencoder | Learns reconstruction patterns |
| GINN | Graph convolutional imputation | Depends on graph representation |
| RNN | Sequential hidden state | Sequential computation; long-range information can be difficult |
| LSTM / GRU | Gated recurrent state | Improved memory, but spatial relations need additional modeling |
| CNN–RNN | Local spatial features + sequential temporal features | Increased architecture/training complexity |
| Transformer | Attention over sequence positions | Flexible dependencies; attention cost grows with sequence length |

Example mean fill: for `[20, 30, ?, 40, 50]`, the mean of the four observed values is 35. A statistical estimate like this is not necessarily physically correct, but is essential as a baseline.

> [!tip] Project connection
> Mean and KNN are simple baselines; CTDI is our primary deep-learning reference. Conditional diffusion is a candidate probabilistic model, not a proven improvement. Compare all methods under identical held-out masks and data splits.

---

## Page 3 — Attention, IDW and windowing

*Source: PDF p. 3 / IEEE 2445, Section II-B, Section III-A, Equation 1 and Figure 1.*

### Transformer intuition

Self-attention assigns relevance to different positions in an input sequence instead of relying only on local neighbors or sequential hidden states. Multi-head attention learns multiple projections, allowing different relationships to be represented. Parallel processing is possible within a sequence, although attention still has computation and memory costs.

Standard scaled dot-product attention (background equation, not CTDI Equation 1):

$$
\operatorname{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

| Symbol | Meaning |
|---|---|
| $Q$ | Query: representation looking for relevant context |
| $K$ | Key: representation used for matching |
| $V$ | Value: information aggregated using attention weights |
| $d_k$ | Key dimension; square-root scaling moderates dot-product magnitudes |

A missing Mong Kok measurement might be informed by observations before/after the gap, other stations and other pollutants. These relationships are learned; no hand-assigned attention weights are implied. Attention weights alone are not a causal explanation.

### 3.1 IDW — aligning geographically distributed data

Pollution stations, weather stations and traffic sensors are not necessarily co-located. CTDI maps environmental measurements to pollution station locations using inverse squared distance weights.

![[CTDI-assets/04-idw.png]]

For source location $i$ and target pollution station $j$:

$$
w_{ij}=\frac{1}{d(i,j)^p},\qquad p=2
$$

$$
u'_j=\frac{\sum_{i=1}^{N}w_{ij}u_i}{\sum_{i=1}^{N}w_{ij}}
\tag{1}
$$

$u_i$ is a source urban measurement, $u'_j$ is the aligned value, $N$ is the number of source locations, and $d(i,j)$ is their distance. For a coincident source and target ($d=0$), use the coincident measurement rather than divide by zero.

Worked example: 30°C at 1 km, 26°C at 2 km and 24°C at 4 km.

$$
\frac{1(30)+0.25(26)+0.0625(24)}{1+0.25+0.0625}=28.95\ ^\circ\mathrm C
$$

Normalized weights: approximately 76.19%, 19.05%, 4.76%.

> [!warning] Project engineering checks
> Normalize weights over valid contributing measurements, handle unavailable sources and duplicate/coincident locations explicitly, and use correct station coordinates and distance units. The original paper does not fully specify these operational details. IDW assumes spatial proximity is informative, which may not hold for street canyons, wind transport or traffic topology. Wind direction is circular: averaging 350° and 10° naively gives 180° instead of 0°. Use a validated circular/vector method if applicable. Treat the harbor-tunnel traffic proxy as a proxy, not as the paper's full 607-road dataset.

### 3.2 Raw tensor

$$
X^{raw}\in\mathbb{R}^{s\times t\times c},\qquad c=c_1+c_2
$$

- $s$: stations, $t$: measurement times, $c$: all input channels.
- $c_1$: pollutant channels; $c_2$: auxiliary urban channels.
- Paper's dataset: $(16,26304,13)$ = 5,471,232 positions, including missing values.
- `X[3,1500,0]` could be the fourth station, 1501st timestamp and first feature (depending on declared ordering).

Preserve station IDs, timestamps, channel names and units as explicit metadata rather than relying on undocumented array order.

### 3.3 Sliding window

![[CTDI-assets/05-windowing.png]]

Each sample contains 24 consecutive hours at all stations. Stride = 1 hour.

$$
X\in\mathbb{R}^{s\times t_d\times c},\qquad t_d=24
$$

$$
N=\left\lfloor\frac{T-W}{S}\right\rfloor+1\quad (T\ge W)
$$

For a continuous 100-hour segment, $W=24$, $S=1$, so $N=77$. For 26,304 uninterrupted hours with no split, 26,281 windows would be possible. In practice, calculate windows separately within the actual split segments and respect gaps. If a segment is shorter than 24 hours it contributes zero full windows.

```mermaid
flowchart LR
    A[Raw aligned tensor] --> B[Split on time]
    B --> C[24-hour windows per split]
    C --> D[Stack into N samples]
    D --> E[Batch for model]
```

Paper sample shape: `(16,24,13)`; windowed dataset: `(N,16,24,13)`. The sample count is not the same as timestamp count. Consecutive windows share 23 of 24 hours; they are not independent new measurements.

---

## Page 4 — Masking, CNN and Transformer blocks

*Source: PDF p. 4 / IEEE 2446, Equation 2 and Figures 2–5.*

### 4.1 Masking known values

![[CTDI-assets/06-masking.png]]

$$
M(i,j,k)=\begin{cases}1 & X(i,j,k)\text{ observed}\\0 & X(i,j,k)\text{ missing}\end{cases}\tag{2}
$$

$$
X_{masked}=X\odot M
$$

Elementwise multiplication hides target entries. The original paper restricts simulated missingness to pollutants. Its input uses zero placeholders, while the ground truth remains separate for loss calculation.

> [!important] Natural missingness versus artificial masking
> Genuine missing readings have no known ground truth. Artificially hidden observed readings have known targets. Never evaluate natural missing values against zero placeholders or against values generated by another imputer as though they were measurements.

For our implementation, define a natural availability mask $O$ and a holdout mask $H$ (1 only where an observed target is deliberately hidden). Enforce $H\subseteq O$ and define the available-input mask $A=O(1-H)$. Score only $H$; observed reconstruction loss can use $A$. Apply selection safely with `where` or equivalent; multiplying a NaN by zero still yields NaN. Auxiliary missingness also needs an explicit policy. A mask-aware input is a proposed extension, because zero may itself be a valid value (especially in normalized space).

### 4.2 Pointwise convolution

![[CTDI-assets/08-pointwise-cnn.png]]

A conventional convolution can combine nearby positions. A 1×1 convolution instead spans all feature channels at a single station-hour position. Filters are shared across positions, so each station-hour is transformed in the same learned manner.

$$
h_j=\operatorname{ReLU}\left(\sum_{k=1}^{c}W_{jk}x_k+b_j\right)
$$

Example inputs `[35,62,24,8,42]`, illustrative weights `[0.4,0.3,0.2,0.05,0.05]`, zero bias:

$$
h=14+18.6+4.8+0.4+2.1=39.9
$$

This is a latent feature, not necessarily a physical concentration. Multiple filters create different learned feature combinations.

- First CNN: $c\rightarrow f$ channels; uses $f$ filters of size $1\times1\times c$.
- Last CNN: $f\rightarrow c$ channels; uses $c$ filters of size $1\times1\times f$.
- Both preserve station/time dimensions. They do not independently perform neighbor aggregation.
- The paper's Figures 3–4 depict ReLU. If our normalized targets can be negative, a final ReLU may be inappropriate; decide and document the output activation together with normalization.

Illustrative channel width $f=64$ (not a confirmed CTDI hyperparameter): `(16,24,13) → (16,24,64) → (16,24,64) → (16,24,13)`.

### 4.3 Transformer unit internals

![[CTDI-assets/07-transformer-block.png]]

```mermaid
flowchart TD
    A[Input + positional embedding] --> B[Multi-head self-attention]
    A --> C[Add and LayerNorm]
    B --> C
    C --> D[Feed-forward network]
    C --> E[Add and LayerNorm]
    D --> E
    E --> F[Output]
```

| Part | Why it exists |
|---|---|
| Positional embedding | Gives sequence positions an identity/order |
| Multi-head attention | Contextualizes representations across sequence positions |
| Residual / Add | Supports information and gradient flow |
| LayerNorm | Normalizes hidden activations |
| Feed-forward | Position-wise nonlinear transformation |

The paper follows Vaswani et al. for attention and positional encoding, and points to online Appendix A for details. Do not invent head count, layer widths or exact embedding implementation from the main article alone.

---

## Page 5 — Tensor operations, loss and dataset split

*Source: PDF p. 5 / IEEE 2447, Section III-C/D, Equations 3–7 and Section IV-A.*

### 5.1 Spatial and temporal sequence construction

The CNN output is $X^{in}\in\mathbb R^{s\times t_d\times f}$. Spatial Transformer treats it as a sequence of stations:

$$
X^{in}=\{x_1,\ldots,x_s\},\qquad x_i\in\mathbb R^{t_d\times f}
$$

Its output is $Y\in\mathbb R^{s\times t_d\times f}$. The paper represents each station sequence element by its complete window, not by just a single hourly reading.

![[CTDI-assets/09-transpose.png]]

Next transpose station/time dimensions:

$$
Y^T\in\mathbb R^{t_d\times s\times f},\qquad y^j\in\mathbb R^{s\times f}
$$

Temporal Transformer returns $Z\in\mathbb R^{t_d\times s\times f}$; transpose back $X^{out}=Z^T\in\mathbb R^{s\times t_d\times f}$. The last CNN reconstructs the original $c$ channels.

| Stage | Example shape, batch 32 |
|---|---|
| Input and mask | `(32,16,24,13)` |
| First 1×1 CNN | `(32,16,24,f)` |
| Spatial Transformer | `(32,16,24,f)` |
| Transpose | `(32,24,16,f)` |
| Temporal Transformer | `(32,24,16,f)` |
| Transpose back | `(32,16,24,f)` |
| Output CNN | `(32,16,24,13)` |

> [!warning] Reproduction nuance
> Applying independent spatial attention at every hour, then independent temporal attention per station, is a reasonable factorized architecture but not automatically identical to the paper's sequence formulation. Verify Appendix A or reference code for how each matrix-valued sequence element is embedded, flattened or projected. Check framework dimension order (e.g. channels-first Conv2d vs channels-last tensors) and test transpose round trips.

### 5.2 Coupled loss

Let $C(\cdot)$ denote CTDI, $\hat X=C(M\odot X)$. The authors reconstruct the full tensor and penalize errors differently by mask group.

**Imputation loss — Equations 3–4:**

$$
L_{im}=\|(1-M)\odot(X-C(M\odot X))\|_2^2
=\|(1-M)\odot(X-\hat X)\|_2^2
$$

**Reconstruction loss — Equations 5–6:**

$$
L_{re}=\|M\odot(X-C(M\odot X))\|_2^2
=\|M\odot(X-\hat X)\|_2^2
$$

**Combined loss — Equation 7:**

$$
L=\alpha L_{im}+\beta L_{re},\qquad \alpha=1000,\quad\beta=1
$$

![[CTDI-assets/10-loss.png]]

The authors chose these weights empirically because reconstruction loss dominated in their setting. The written equations are squared Euclidean norms (sums of squared differences), not explicitly per-group means. More observed entries can cause larger reconstruction loss. If our code uses mask-normalized MSE, Smooth L1/Huber, or different weights, it is a modified objective; compare and report it as such.

Recommended inference merge (project proposal):

$$
X_{final}=A\odot X+(1-A)\odot\hat X
$$

Use safe selection with actual missing-value arrays, preserve observed values exactly, and restrict replacements to the intended pollutant targets. Do not overwrite raw measurements. Store predicted values, masks and provenance separately.

### 5.3 Dataset split and leakage

The original paper describes a random 80/10/10 split of raw data, then sliding windows separately for each set. It does not detail the precise unit of randomization or continuity handling in the main PDF. This is an ambiguity, not proof of leakage.

![[CTDI-assets/11-split.png]]

Our proposed chronological protocol preserves the ratios but changes the split strategy. Fit preprocessing statistics on training data, apply to validation/test, then generate windows independently. Verify raw station-hour IDs do not overlap between split samples.

> [!danger] Leakage risks to audit
> - Creating overlapping windows before random splitting can expose near-identical samples across sets.
> - Global normalization, target-derived statistics or imputation before masking can expose held-out data.
> - Using test metrics to select epochs or hyperparameters biases evaluation.
> - Target values must not leak through context embeddings, diffusion conditioning, feature engineering or adjacent overlapping windows at inference.
> - For retrospective window inference, an artificially hidden station-hour should remain hidden wherever that same target appears during a reconstruction experiment; define the masking protocol explicitly.

Chronological splitting reduces overlap risk, but does not by itself guarantee a leakage-free experiment.

---

## Page 6 — Dataset and missingness statistics

*Source: PDF p. 6 / IEEE 2448, Table I and Figures 6–8.*

### 6.1 Hong Kong dataset (2019-01-01 to 2021-12-31)

1,096 days including leap year 2020 = 26,304 hours. Sixteen pollution stations; two newer stations excluded for consistency. Weather has 47 stations and traffic has 607 roads in the original study. Data updated more than once per hour is averaged to hourly resolution.

| Domain | Channel | Unit in paper | Original frequency |
|---|---|---|---|
| Pollution | PM2.5 | µg/m³ | 1 hour |
| Pollution | PM10 | µg/m³ | 1 hour |
| Pollution | NO₂ | µg/m³ | 1 hour |
| Pollution | SO₂ | µg/m³ | 1 hour |
| Pollution | O₃ | µg/m³ | 1 hour |
| Meteorology | Pressure | hPa | 10 min |
| Meteorology | Relative humidity | % | 10 min |
| Meteorology | Temperature | °C | 10 min |
| Meteorology | Visibility | km | 10 min |
| Meteorology | Wind direction | N/A | 10 min |
| Meteorology | Wind speed | km/h | 10 min |
| Traffic | Traffic speed | km/h | 5 min |
| Traffic | Traffic congestion | N/A | 5 min |

Project decisions: m/s is our chosen canonical wind-speed unit (convert km/h by dividing by 3.6). Timestamp meaning, timezone, aggregation convention, missing codes and unit conversions must be documented. Circular direction averaging needs separate handling. Our traffic proxy is not the original traffic archive.

### 6.2 Actual missingness characteristics

- Reported missing entries: **55,875**.
- Reported arithmetic mean missing rate: **2.46%**.
- Maximum 24-hour missingness exceeds 50%.
- Figure 6 shows peaks near 01:00, 04:00 and noon; earlier morning and midday have more losses. Figure 7 presents the relative hourly shares.
- Figure 8 shows broadly similar pollutant shares, with PM2.5/PM10 sharing patterns and NO₂/SO₂/O₃ sharing patterns.

![[CTDI-assets/17-missing-share.png]]

Possible explanations proposed by the authors: maintenance schedules, delays resolving failures, and shared measurement devices. These are hypotheses, not verified causes.

> [!warning] Numerical discrepancy
> $16\times26304\times5=2,104,320$ potential pollutant entries. $55,875/2,104,320\times100\approx2.66\%$, not the paper's stated 2.46%. The main text does not explain this difference completely. Reproduce the original denominator/eligibility rules if available and independently compute our own missing rates. Do not silently equate the two numbers.

---

## Page 7 — Experimental protocol

*Source: PDF p. 7 / IEEE 2449, Figures 9–10, Section IV-B/C, Equation 8.*

### 7.1 Missingness patterns

![[CTDI-assets/12-missing-patterns.png]]

The five panels represent illustrative masks. Rows represent stations except pollutant co-missingness, where rows represent pollutant channels at one station. Columns represent hours. Figure 9 of the paper reports station-level shares of losses; the distribution is less uniform than pollutant shares but more uniform than hourly shares. Most actual missing items are consecutive rather than isolated.

| Pattern | Meaning |
|---|---|
| Sporadic | Occasional isolated missing readings |
| Temporal consecutive | Multiple contiguous hours of loss |
| Spatial consecutive | Simultaneous loss across stations |
| Pollutant consecutive | Several pollutant channels lost at same station/time |
| Mixed | Combination of consecutive forms |

### 7.2 Five cases

| Case | Rate | Mask construction |
|---|---|---|
| 1 | 2, 4, 6, 8, 10% | Random low missingness per window |
| 2 | 20, 30, 40, 50, 60% | Random high missingness per window |
| 3 | 2.46% | Across total dataset; match observed hour/pollutant/station proportions |
| 4 | 24.60% | Per 24-hour window; same statistical proportions |
| 5 | 2.29, 5.47, 12.08, 23.13% | Historical masks sampled from 2016–2018 |

Case 4 is ten times the reported rate of Case 3, but the denominator scope also changes (whole dataset versus each 24-hour window). Multiple masks were generated per rate for Cases 1–4. Figure 10 illustrates the historical daily missing-rate histogram; Mask 1 and Mask 2 come from common 2–4% and 4–6% bins; Masks 3/4 sample severe intervals. Historical masks test the *pattern* of actual gaps using known targets; they do not reveal the original missing readings.

### 7.3 Baselines

| Baseline | Type / rationale |
|---|---|
| Mean | Statistical reference |
| MICE | Multivariate chained equations |
| KNN | Nearest neighbors |
| MissForest | Random Forest imputation |
| MIDA | Denoising autoencoder |
| LSTM | Recurrent learning |
| GINN | Graph imputation |
| SVT | Optimization-based low-rank recovery, especially short gaps |
| GSTR | GCN-ST-MDIR, adaptive LSCE/ILSCE recovery by pattern |

### 7.4 Hyperparameters

| Item | Paper value |
|---|---|
| Batch size | 32 |
| Learning rate | 0.002 |
| Max epochs (CTDI) | 100 |
| Checkpoint selection | Best validation error within max epochs |
| Window / stride | 24 h / 1 h |
| Loss weights | α = 1000, β = 1 |

Optimizer and exact attention parameters need the supplement/code; do not assume AdamW or specific embedding widths are paper facts.

### 7.5 MAPE and complementary metrics

$$
\operatorname{MAPE}=\frac{100}{n}\sum_{i=1}^n\left|\frac{y_i-\hat y_i}{y_i}\right|\tag{8}
$$

Example true 40, predicted 36 → 10% absolute percentage error. MAPE is undefined at zero and unstable near zero. The paper's primary metric is MAPE; the main PDF does not fully specify its zero-denominator policy.

For the project also report:

$$
\operatorname{MAE}=\frac1n\sum_i|y_i-\hat y_i|,\qquad
\operatorname{RMSE}=\sqrt{\frac1n\sum_i(y_i-\hat y_i)^2}
$$

Evaluate on valid artificially hidden targets in physical units after inverse normalization. Use one shared mask per matched comparison; declare MAPE's zero policy, aggregation (micro/macro/per pollutant), random seeds and treatment of duplicate predictions from overlapping windows. MAE/RMSE units are µg/m³ for pollution concentrations. Percentage error is not classification accuracy.

---

## Page 8 — Random missingness results

*Source: PDF p. 8 / IEEE 2450, Tables II–III and Section V-A.*

![[CTDI-assets/13-missing-rate-results.png]]

### Full benchmark table (MAPE %, lower is better)

| Missing % | Mean | MICE | KNN | MissForest | MIDA | LSTM | GINN | SVT | GSTR | CTDI |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 15.96 | 15.98 | 16.30 | 16.12 | 15.45 | 17.97 | 14.98 | 14.93 | **13.23** | 13.29 |
| 4 | 18.33 | 15.49 | 17.56 | 17.04 | 16.39 | 18.22 | 16.00 | 15.52 | 13.98 | **13.91** |
| 6 | 19.21 | 17.96 | 18.69 | 18.88 | 17.62 | 18.14 | 16.42 | 15.99 | **13.57** | 13.59 |
| 8 | 20.09 | 19.46 | 20.50 | 19.95 | 19.51 | 20.82 | 17.85 | 17.05 | 14.05 | **13.88** |
| 10 | 23.45 | 23.22 | 22.03 | 23.00 | 20.93 | 21.89 | 18.36 | 18.63 | 14.59 | **14.06** |
| 20 | 28.14 | 26.96 | 25.52 | 26.24 | 23.40 | 22.61 | 20.04 | 26.84 | 14.98 | **14.45** |
| 30 | 32.95 | 27.58 | 27.98 | 25.98 | 24.01 | 23.16 | 21.32 | 29.76 | 16.19 | **15.05** |
| 40 | 37.87 | 30.37 | 30.11 | 29.85 | 26.85 | 25.07 | 23.71 | 32.33 | 18.13 | **15.90** |
| 50 | 44.20 | 37.88 | 37.50 | 35.72 | 30.82 | 28.15 | 26.99 | 42.59 | 21.35 | **17.26** |
| 60 | 60.79 | 45.03 | 48.08 | 41.21 | 35.67 | 32.01 | 33.47 | 56.58 | 25.94 | **18.57** |

The gap between CTDI and conventional methods generally becomes larger at severe missingness. At 60% missing, CTDI achieves 18.57% versus GSTR 25.94%. Relative MAPE reduction is $(25.94-18.57)/25.94\times100\approx28.41\%$ (7.37 percentage points of absolute difference). SVT performs relatively well for short/low-rate gaps, GINN benefits from graph relationships, and GSTR adapts to different missingness patterns.

> [!warning] Narrative vs actual table
> The authors say CTDI consistently outperforms all methods, but GSTR has slightly lower MAPE at 2% and 6%. Also, errors do not increase strictly monotonically at every rate for every method (e.g., CTDI 4% to 6%). Say CTDI generally wins and is particularly strong under severe missingness, rather than claiming a universal win. No statistical uncertainty around these small differences is given in the main tables.

---

## Page 9 — Realistic missingness and auxiliary features

*Source: PDF p. 9 / IEEE 2451, Tables IV–V and Sections V-B/C/D.*

### 9.1 Cases 3–4: statistically realistic missingness

| Missing % | Mean | MICE | KNN | MissForest | MIDA | LSTM | GINN | SVT | GSTR | CTDI |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.46 | 14.35 | 14.93 | 15.60 | 15.33 | 14.07 | 18.48 | 13.88 | 14.13 | 12.64 | **10.90** |
| 24.60 | 31.12 | 26.76 | 26.88 | 26.12 | 22.65 | 21.84 | 20.70 | 28.25 | 14.29 | **13.05** |

CTDI remains strongest in these comparisons. The rate and distribution of missingness both matter.

### 9.2 Pollutant-specific errors (Table V)

![[CTDI-assets/16-pollutant-results.png]]

| Pollutant | Case 3 (2.46%) | Case 4 (24.60%) |
|---|---:|---:|
| PM2.5 | 10.38 | 12.92 |
| PM10 | 7.82 | 10.41 |
| NO₂ | 9.92 | 11.01 |
| O₃ | 12.41 | 14.60 |
| SO₂ | 13.97 | 16.29 |

SO₂ and O₃ are more difficult to recover in these experiments by MAPE. Authors suggest differences in feature correlations and emissions/formation processes: vehicle emissions and road/tire wear are associated with NOx and particulate matter; O₃ forms through photochemical reactions involving NOx and VOCs in sunlight; SO₂ can be associated with fossil-fuel combustion. These are possible explanations, not demonstrated causal attribution. Small concentration denominators may also influence MAPE.

**Project research question:** can context conditioning or diffusion improve difficult pollutants, especially during long gaps? Report per-pollutant error, not just a pooled average.

### 9.3 Does more input data improve accuracy?

| Original configuration | Channels | Window shape |
|---|---|---|
| A | Five pollutants | `(16,24,5)` |
| AU | Five pollutants + six weather + two traffic | `(16,24,13)` |

The pollutant-only A dataset is slightly better in most experiments (see next page). Authors hypothesize that observed pollution already captures the effects of urban conditions and that IDW-aligned urban data may not provide enough additional accurate information. AU generally converges in fewer epochs. This does not prove urban features are useless, nor that larger channel count itself guarantees faster convergence.

> [!important] Project implication
> Our 11-channel B configuration is not an original CTDI experiment. A must remain a fair comparison, B is our weather-augmented working choice, C tests the available traffic proxy. More channels add value only if they improve reconstruction under an appropriate controlled evaluation.

---

## Page 10 — Historical masks and correlation analysis

*Source: PDF p. 10 / IEEE 2452, Tables VI–VIII, Figures 11–13.*

### 10.1 Case 5: historical missingness masks (Table VII)

| Missing % | Mean | MICE | KNN | MissForest | MIDA | LSTM | GINN | SVT | GSTR | CTDI |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.29 | 16.05 | 15.12 | 15.92 | 15.41 | 14.77 | 15.00 | 14.36 | 14.94 | 11.58 | **10.71** |
| 5.47 | 19.45 | 18.54 | 18.69 | 18.74 | 17.96 | 18.31 | 17.05 | 16.42 | 13.31 | **12.35** |
| 12.08 | 28.91 | 24.66 | 24.64 | 24.45 | 21.58 | 20.96 | 20.07 | 22.51 | 15.72 | **14.44** |
| 23.13 | 40.07 | 34.04 | 35.32 | 32.41 | 24.96 | 23.47 | 24.12 | 33.28 | 21.26 | **18.87** |

The 23.13% historical mask yields 18.87% error, slightly higher than the 60% random-mask experiment (18.57%). These are different experiments, not a controlled same-rate comparison. Nevertheless, the observation motivates explicit tests of missingness structure, rather than relying on percentage alone.

### 10.2 A vs AU (Table VIII)

![[CTDI-assets/14-feature-comparison.png]]

| Rate (%) / case | AU MAPE | AU best epoch | A MAPE | A best epoch |
|---|---:|---:|---:|---:|
| 2 | 13.29 | 96 | 12.99 | 92 |
| 4 | 13.91 | 77 | 13.16 | 97 |
| 6 | 13.59 | 80 | 13.24 | 97 |
| 8 | 13.88 | 81 | 13.48 | 58 |
| 10 | 14.06 | 65 | 13.33 | 74 |
| 20 | 14.45 | 30 | 14.18 | 35 |
| 30 | 15.05 | 41 | 15.22 | 30 |
| 40 | 15.90 | 32 | 15.85 | 42 |
| 50 | 17.26 | 31 | 16.35 | 40 |
| 60 | 18.57 | 22 | 18.55 | 24 |
| 2.46 | 10.90 | 85 | 10.63 | 98 |
| 24.60 | 13.05 | 94 | 12.75 | 98 |
| 2.29 historical | 10.71 | 43 | 11.02 | 88 |
| 5.47 historical | 12.35 | 54 | 12.11 | 67 |
| 12.08 historical | 14.44 | 48 | 14.07 | 65 |
| 23.13 historical | 18.87 | 75 | 18.52 | 85 |

A is lower-error in 14 of 16 comparisons. AU reaches the best validation epoch earlier in 13 of 16 comparisons. Fewer epochs need not mean shorter wall-clock training; compare time and memory if evaluating efficiency.

### 10.3 Time-of-day recovery (Table VI)

| Hour | 2.46% | 24.60% | Hour | 2.46% | 24.60% |
|---|---:|---:|---|---:|---:|
| 00 | 12.77 | 11.71 | 12 | 11.68 | 12.90 |
| 01 | 12.14 | 17.51 | 13 | 10.95 | 12.72 |
| 02 | 12.20 | 13.91 | 14 | 8.86 | 12.42 |
| 03 | 10.34 | 13.01 | 15 | 9.90 | 11.52 |
| 04 | 10.29 | 13.14 | 16 | 10.19 | 11.76 |
| 05 | 8.88 | 12.17 | 17 | 9.93 | 11.93 |
| 06 | N/A | 10.77 | 18 | 10.07 | 11.13 |
| 07 | N/A | 11.04 | 19 | N/A | 11.07 |
| 08 | N/A | 10.53 | 20 | N/A | 11.25 |
| 09 | N/A | 10.80 | 21 | N/A | 10.80 |
| 10 | 9.07 | 11.27 | 22 | N/A | 10.50 |
| 11 | 11.64 | 12.13 | 23 | N/A | 10.86 |

N/A is not zero error. At 24.60%, the five highest errors are at 01, 02, 03, 04 and 12 hours. Authors connect difficulty to concentrated missingness. Project dashboard: hourly error, number of valid scored targets and per-station/pollutant breakdown should all be visible.

### 10.4 Temporal correlation (Figure 11)

The paper aggregates/averages pollutant data into a representative 24-hour profile, then computes Pearson similarities between hours. Early-morning hours and commuting periods show strong relationships. This supports the motivation for long-range temporal attention. It is not direct evidence of the attention weights learned by the model.

### 10.5 Spatial correlation (Figures 12–13)

Nearby stations such as Mong Kok and Sham Shui Po are strongly correlated. Some distant stations in similar environments also correlate, e.g. busy urban areas or lower-activity areas. The station correlation heatmap and station map motivate learned spatial relationships rather than strictly distance-only modeling.

The study's 16 named stations include Causeway Bay, Central, Central/Western, Eastern, Kwai Chung, Kwun Tong, Mong Kok, Sham Shui Po, Sha Tin, Tai Po, Tap Mun, Tseung Kwan O, Tsuen Wan, Tuen Mun, Tung Chung and Yuen Long. Verify IDs and ordering from our dataset metadata; the paper's figures do not establish our loader's ordering.

---

## Page 11 — Conclusions and future work

*Source: PDF p. 11 / IEEE 2453, Figure 14 and Section VI.*

### 11.1 Correlation across pollutants

Figure 14 compares pollutants using the average daily profile. CTDI uses its 1×1 CNN to learn useful combinations of channels; the feature relationship can help recover a missing pollutant. Correlation is not causation and an averaged daily profile can conceal event-, season- or station-specific behavior.

> [!note] Pearson range correction
> The paper describes the coefficient as ranging from 0 to 1. Standard Pearson correlation ranges from −1 to +1. The displayed examples show positive correlations. Our analysis should handle negative values and explicitly address missing data and zero variance.

### 11.2 What the conclusion supports

- IDW aligns heterogeneous environmental observations; temporal windows increase sample count.
- 1×1 convolution learns channel interactions without changing station/time dimensions.
- Spatial and temporal attention capture complex relationships across sequence positions.
- Coupled loss prioritizes missing-value recovery while encouraging reconstruction of observed values.
- Overall, CTDI is competitive and particularly robust at severe missingness in the reported Hong Kong tests.
- Additional urban channels are not necessarily needed for Hong Kong imputation accuracy.
- The authors report that all studied components contribute, especially the temporal Transformer under varying missing rates.

### 11.3 Ablation

Ablation isolates the contribution of components. The paper refers to **online Appendix B** for details; exact ablation settings and scores are not in the uploaded PDF. The following is a proposed conceptual ablation design, not a transcription of Appendix B.

| Variant | Cross-feature CNN | Spatial attention | Temporal attention |
|---|:---:|:---:|:---:|
| Full CTDI | ✓ | ✓ | ✓ |
| Replace CNN with suitable projection/identity | — | ✓ | ✓ |
| Remove spatial module | ✓ | — | ✓ |
| Remove temporal module | ✓ | ✓ | — |

When removing a component, preserve valid tensor shapes and control parameter count/training budget where possible.

### 11.4 Authors' future directions

Evaluate other cities, assess co-located weather/traffic sensors, investigate mobile pollution sensors, and consider other correlated systems such as traffic flow and power systems. These are suggestions for future research, not tested conclusions in this article.

---

## Page 12 — Acknowledgment and related literature

*Source: PDF p. 12 / IEEE 2454, references 1–44.*

The authors acknowledge Hong Kong EPD and a researcher who supplied downloaded urban data. Our public-source reconstruction may differ from their archived records, especially traffic; document this as a reproducibility limitation.

| Ref | Topic | Why it matters |
|---|---|---|
| [11] | GCN-ST-MDIR | Strong graph-based missing-pattern recovery baseline |
| [12] | SVT | Low-rank pollution reconstruction |
| [13] | Improved LSCE | Hierarchical recovery for different patterns |
| [17] | Deep-Air | Hybrid CNN-LSTM fine-grained estimation/forecast |
| [20] | Interpolation-SVT | Interpolation-based low-rank recovery |
| [32] | KNN imputation | Conventional baseline |
| [33] | MissForest | Nonparametric baseline |
| [35] | MIDA | Denoising autoencoder |
| [37] | LSCE | Long-short term context encoding |
| [44] | Graph-based imputation | Graph convolutional baseline |

Prioritize refs 11, 13 and 37 for the authors' progression toward CTDI.

---

## Page 13 — Technical foundations and data sources

*Source: PDF p. 13 / IEEE 2455, references 45–86.*

| Ref | Topic |
|---|---|
| [50–53] | Convolutional networks |
| [57–60] | Recurrent and gated networks |
| [65] | Attention Is All You Need |
| [67–68] | Relative position and multi-head attention |
| [72] | Spatial-temporal Transformer for traffic flow |
| [75] | Adaptive IDW |
| [76] | Sliding-window sequence modeling |
| [77] | All-convolutional networks |
| [79] | SAITS: Self-Attention-based Imputation for Time Series |
| [86] | Pearson correlation |

Recommended reading sequence: attention foundations [65] → SAITS [79] → GCN-ST-MDIR [11] → related context encoders [13,37] → further current diffusion literature (not covered in the main CTDI paper).

### Original provider links

- [Hong Kong EPD station data](https://cd.epic.epd.gov.hk/EPICDI/air/station/) [80]
- [Hong Kong Observatory Open Data](https://www.hko.gov.hk/en/abouthko/opendata_intro.htm) [81]
- [Hong Kong Traffic Speed Map](https://data.gov.hk/en-data/dataset/hk-ogcio-da_div_02-city-dashboard-traffic-speed) [82]

These are the URLs cited in the article; current availability was not independently verified here. Record provider, archive source, retrieval date, raw file checksum, units, timestamp meaning, coordinate reference system, station mapping and preprocessing version.

---

## Page 14 — Author biographies

*Source: PDF p. 14 / IEEE 2456.*

The author profiles describe expertise in electrical/electronic engineering, environmental research, AI, big data, sustainability, urban computing and spatiotemporal analysis. No additional architecture, equation, experiment or dataset specification is introduced on this page.

---

## Project synthesis — From CTDI to our research

![[CTDI-assets/15-project-blueprint.png]]

### Research architecture versus software architecture

```mermaid
flowchart TD
    A[Raw source archives] --> B[Validated aligned dataset]
    B --> C[Versioned configurations A / B / C]
    C --> D[Split and train-only normalization]
    D --> E[24-hour windows + observation and holdout masks]
    E --> F[Mean / KNN / CTDI]
    E --> G[Conditional diffusion experiments]
    H[Available context / SLM embeddings] -. proposed conditioning .-> G
    F --> I[Matched reconstruction evaluation]
    G --> I
    I --> J[Experiment artifacts + metadata]
    J --> K[Backend API + React dashboard]
```

The research pipeline establishes validity; the software platform exposes controlled results and visualizations. A polished dashboard is not evidence of model quality. Do not combine model training and frontend implementation milestones into a single research claim.

### Configurations

| Configuration | Features | Role |
|---|---|---|
| A | 5 pollutant channels | Pollutant-only control |
| B | 5 pollutants + 6 meteorological channels (11) | Our default extended configuration |
| C | Pollution + weather + available traffic proxy | Optional ablation; not necessarily original AU |

Our approved Hong Kong project direction preserves the frozen v1.0 dataset, versions corrected runtime transforms, uses explicit station ordering, corrects IDW/duplicate aggregation, documents traffic as a harbor-tunnel proxy, and uses m/s as canonical wind speed. These are earlier project decisions, not a current repository audit. Independently verify actual feature manifests and shapes before training.

### Original CTDI versus proposed extension

| Area | Paper | Project direction |
|---|---|---|
| Split | Random 80/10/10, then windows | Chronological 80/10/10 with overlap checks |
| Channel configurations | A = 5; AU = 13 | A / B / C |
| Spatial alignment | IDW, p=2 | Validated IDW; test geographic/physical alternatives |
| Window | 24h, stride 1h | Same baseline; alternatives in controlled tests |
| Feature transformation | 1×1 CNN | Preserve baseline; test embeddings or other conditioning |
| Spatial/temporal learning | Two Transformer units | Reproduce CTDI first; evaluate extensions |
| Reconstruction | Deterministic point estimate | Conditional diffusion as experimental generative method |
| SLM | Not part of paper | Proposed context embeddings only |
| Uncertainty | No explicit predictive distribution | Calibrated intervals / multiple samples |
| Metric | MAPE | MAE, RMSE, MAPE, uncertainty diagnostics |

### Candidate research questions

1. **Uncertainty:** Does conditional diffusion generate calibrated distributions of plausible missing values, rather than just one point estimate? Compare coverage and interval width, and use point metrics on a predefined summary (e.g. sample mean or median). Avoid selecting the best sample using hidden truth.
2. **Severe or structured gaps:** Does diffusion help when multiple stations, hours and pollutants disappear together? Compare matched random and consecutive masks at the same rates.
3. **Context value:** Do SLM-derived context embeddings provide additional information beyond pollutant and weather tensors? Compare no context, conventional engineered context, and SLM context under otherwise comparable settings. Context must not contain target measurements or held-out statistics.
4. **Physical spatial conditioning:** Does distance, wind or environmental similarity improve recovery? Compare learned attention with distance/physical priors using valid data.
5. **Reproducibility:** How sensitive are results to split strategy, loss normalization, mask policy and channel configuration? Publish seeds, masks, preprocessing versions and exact metrics.

These are plausible gaps **relative to CTDI**, not established first-in-field contributions. A current literature review is necessary to support novelty, especially for conditional diffusion and SLMs.

### Recommended experiment progression

| Stage | Research evidence required |
|---|---|
| 0 — Data integrity | Manifest, missing-rate report, valid timestamp continuity, station order, no split overlap |
| 1 — Simple baselines | Mean, KNN and optionally interpolation with valid evaluation masks |
| 2 — CTDI reproduction | Correct tensor axes, paper loss and supplement-informed architecture |
| 3 — Configuration study | Same masks, compare A/B/C; per-pollutant metrics |
| 4 — Diffusion | Matched baseline comparison; fixed conditioning and sampling procedure |
| 5 — SLM context | Incremental ablation and cost/benefit against simple context features |
| 6 — Robustness | Structured masks, severe gaps, multiple seeds, uncertainty and limitations |
| 7 — Platform | Versioned experiment API, result tables, visualizations, export metadata |

---

## Implementation and research audit checklist

> [!todo] Dataset and preprocessing
> - [ ] Verify original source provenance and archive limitations.
> - [ ] Validate station IDs, ordering, coordinates and distance matrix.
> - [ ] Check hourly alignment, timestamp semantics, duplicates and gaps.
> - [ ] Verify normalized IDW weights and zero-distance handling.
> - [ ] Validate physical units and circular wind representation.
> - [ ] Independently calculate natural missing rates per station/hour/pollutant.
> - [ ] Preserve frozen v1.0 and version derived corrections/configurations.
> - [ ] Verify chronological train/validation/test boundaries and disjoint raw IDs.
> - [ ] Fit normalization only on training observations; test inverse transform.
> - [ ] Generate 24-hour windows per split, never across gaps or boundaries.
> - [ ] Distinguish original observation masks from artificial holdouts.
> - [ ] Ensure target values are absent from all model inputs and conditioning.

> [!todo] Architecture and training
> - [ ] Obtain CTDI supplementary Appendices A and B for exact implementation details.
> - [ ] Verify batch/channel dimensions before and after both CNNs.
> - [ ] Verify spatial and temporal sequence axes and transpose round trip.
> - [ ] Verify positional encoding, attention projections and output activation.
> - [ ] Reproduce coupled loss and explicitly distinguish sums from means.
> - [ ] Check empty-mask handling, NaNs and gradient flow.
> - [ ] Use validation only for model selection; preserve observed values at inference.
> - [ ] Reproduce CTDI baseline before claiming improvements from diffusion.

> [!todo] Evaluation
> - [ ] Implement the paper's five cases or document exact deviations.
> - [ ] Use identical held-out targets and seeds for compared methods.
> - [ ] Evaluate MAE/RMSE/MAPE in original physical units; document zero handling.
> - [ ] Report per pollutant/station/hour and missingness pattern.
> - [ ] Define aggregation of overlapping predictions and avoid double counting.
> - [ ] Compare A/B/C with comparable training budgets.
> - [ ] Test CNN, spatial and temporal ablations.
> - [ ] Test conditional diffusion and SLM embeddings independently.
> - [ ] Report uncertainty calibration, compute cost and reproducibility metadata.
> - [ ] Keep paper findings, our measured results and research hypotheses distinct.

---

## Active recall and exercises

Use these without immediately looking at the answer. The aim is to be able to reconstruct the paper's logic and spot implementation bugs independently.

1. Why is retrospective imputation different from forecasting? When does future context become leakage?
2. Given weather values 30°C at 1 km and 26°C at 2 km, calculate the IDW estimate with p=2.
3. For 200 continuous hours, window length 24 and stride 1, how many samples result? What changes if the segment is only 20 hours?
4. Draw the shape transitions from `(B,16,24,11)` through two CNNs and both Transformers.
5. Why does a 1×1 CNN not learn spatial neighbors directly? What do its filters actually compute?
6. Given three stations and four hours, transpose station-first data into time-first data. Which axis must attention operate over in each module?
7. If ground truth is `[10,20,30]`, predictions `[12,18,31]` and mask `[1,0,1]`, compute imputation loss, reconstruction loss and coupled loss.
8. Why can a natural missing observation not be evaluated using the artificial holdout loss?
9. Which two low-rate experiments contradict the claim of universal CTDI superiority?
10. Why do the A/AU results challenge our assumption that auxiliary features always improve performance?
11. What experiment would demonstrate that SLM context is adding useful information, rather than merely more parameters?
12. How would you measure whether diffusion's uncertainty estimates are calibrated?

> [!answer]- Selected numerical answers (expand after attempting)
> 2. $(30+0.25\times26)/1.25=29.2$°C.
> 3. 177 windows; zero full windows for 20 hours.
> 4. `(B,16,24,11) → (B,16,24,f) → (B,16,24,f) → (B,24,16,f) → (B,24,16,f) → (B,16,24,f) → (B,16,24,11)`.
> 5. Hidden loss = 4; observed loss = 4+1=5; coupled = 4005.
> 6. 2% and 6% (GSTR wins narrowly).

## Glossary

| Term | Meaning |
|---|---|
| Imputation | Estimation of missing data |
| Spatiotemporal | Related to both location and time |
| Tensor | Multidimensional numeric array |
| IDW | Inverse distance weighted interpolation |
| Channel | One measured or learned feature dimension |
| Mask | Indicator of availability or intentional holdout |
| Self-attention | Learned interaction between sequence representations |
| Positional embedding | Representation of a sequence element's position or identity |
| Latent feature | Learned representation, not necessarily a physical measurement |
| Ablation | Controlled removal/replacement of a component to assess contribution |
| Baseline | Reference method used for comparison |
| Data leakage | Information unavailable under the intended evaluation/inference protocol reaches the model or selection process |
| Conditional diffusion | Generative denoising process conditioned on available observations/context |
| SLM embedding | Representation produced using a small language model; proposed for our project, not part of CTDI |

---

> [!summary] Final takeaway
> CTDI's central design learns complementary relationships across feature channels, monitoring stations and time. Its most valuable lessons for our project are rigorous missingness modeling, correct tensor organization, fair baseline comparisons and skepticism about auxiliary features. Establish an auditable reproduction before testing new components. A lower score alone is not proof of a superior model unless the comparison is controlled.

**Source boundary:** The main paper and earlier project context inform this note. Exact Appendix A hyperparameters, Appendix B numerical results, current repository status and current data-provider availability remain unverified. No new model performance or research novelty is claimed.

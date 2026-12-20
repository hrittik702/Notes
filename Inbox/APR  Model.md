# Complete Architecture of M3 + APR

### From Input to Final Output

Let's understand our entire architecture in a way that you can explain to your mentor during your presentation.

The main objective of our model is to **reconstruct missing air pollution measurements using spatial, temporal, neural and statistical information.**

First, remember the role of each component.

|Component|Responsibility|
|---|---|
|**M1**|Generates the initial neural prediction|
|**M2**|Introduces enhanced guidance for different missing-data patterns|
|**M3**|Combines multiple estimates using two learned guides|
|**APR**|Refines M3 predictions using statistical relationships between pollutants|

**M3 is an independent imputation model. APR is an additional refinement stage applied after M3.**

The following architecture is based on our comparison report and earlier project discussion. The original implementation files are currently unavailable for independent verification.

---

# 1. Complete Architecture Pipeline


```mermaid
flowchart TD
    A["Raw Hong Kong Dataset"] --> B["Data Preprocessing"]
    B --> C["24-Hour Sliding Window"]
    C --> D["Input Tensor<br/>16 × 24 × 13"]
    D --> E["Missing Data Mask"]

    E --> F["Frozen M1<br/>Neural Prediction P"]
    E --> G["Station Graph<br/>Spatial Estimate S"]
    E --> H["Temporal Interpolation I"]

    G --> I["Spatially Adjusted<br/>Interpolation A"]
    H --> I

    F --> J["Feature Construction<br/>81 Features"]
    G --> J
    H --> J
    I --> J
    E --> J

    J --> K["Reference Guide"]
    J --> L["Enhanced Guide"]

    K --> M["Mask-Based Guide Selection"]
    L --> M

    M --> N["M3 Prediction"]

    E --> O["Paired Gaussian Estimation"]
    O --> P["APR Refinement"]
    N --> P

    P --> Q["Preserve Observed Values"]
    Q --> R["Final Reconstructed Dataset"]

    style A fill:#dbeafe,stroke:#2563eb,color:#000
    style N fill:#fef3c7,stroke:#d97706,color:#000
    style P fill:#ede9fe,stroke:#7c3aed,color:#000
    style R fill:#dcfce7,stroke:#16a34a,color:#000
```

Now let's break down every block individually.

---

# 2. Stage 1 — Input Dataset

We are working with Hong Kong air pollution data collected from 16 monitoring stations.

## Input features

|Category|Features|Count|
|---|---|--:|
|Air pollutants|PM₂.₅, PM₁₀, NO₂, SO₂, O₃|5|
|Meteorological data|Weather-related variables|6|
|Traffic data|Traffic-related variables|2|
|**Total**||**13**|

Our model processes 24 hours of observations at a time.

### Input tensor

\[ X \in \mathbb{R}^{16\times24\times13} \]

|Dimension|Meaning|
|---|---|
|16|Monitoring stations|
|24|Hours|
|13|Features|

Total values in a single input window are

\[ 16\times24\times13=4,992 \]

Of these, the target pollutant measurements are

\[ 16\times24\times5=1,920 \]

### Example input

Suppose we have the following NO₂ measurements.

|Station|9 AM|10 AM|11 AM|12 PM|1 PM|
|---|--:|--:|--:|--:|--:|
|Station A|15|18|❌|22|25|
|Station B|16|17|19|21|24|
|Station C|14|16|18|20|23|
|Station D|17|19|21|23|26|

Our objective is to reconstruct the missing value at **Station A at 11 AM**.

We'll follow this example throughout the architecture. All example predictions below are illustrative.

---

# 3. Stage 2 — Data Preprocessing and Masking

Before passing data into the neural network, we prepare the dataset.

````
```mermaid
flowchart TD
    A["Air Quality Data"] --> D["Hourly Alignment"]
    B["Meteorological Data"] --> D
    C["Traffic Data"] --> D
    D --> E["Station Alignment"]
    E --> F["Data Cleaning"]
    F --> G["Training and Evaluation Split"]
    G --> H["Training-Based Normalization"]
    H --> I["24-Hour Window Generation"]
    I --> J["Observation Mask"]
```
````

## 3.1 Temporal sliding window

A 24-hour window moves forward by one hour.

|Window|Starting hour|Ending hour|
|---|--:|--:|
|Window 1|1|24|
|Window 2|2|25|
|Window 3|3|26|
|Window 4|4|27|

According to our project report, we have 21,043 historical training hours.

\[ \text{Training windows}=21,043-24+1 \]\[ \boxed{21,020} \]

## 3.2 Missing data mask

We create a binary mask to tell the model which values are available.

\[ M_{s,t,f}= \begin{cases} 1 & \text{Observed value}\\ 0 & \text{Missing value} \end{cases} \]

For our example,

|Hour|9 AM|10 AM|11 AM|12 PM|1 PM|
|---|--:|--:|--:|--:|--:|
|Original|15|18|Missing|22|25|
|Mask|1|1|0|1|1|
|Masked input|15|18|0|22|25|

The mask helps the model distinguish an actual zero measurement from an unavailable reading.

---

# 4. Stage 3 — Generation of Four Candidate Predictions

This is one of the most important parts of our architecture.

Instead of depending entirely on a single neural prediction, M3 generates four candidate estimates.

````
```mermaid
flowchart TD
    X["Masked Input Dataset"]

    X --> P["P — Neural Prediction"]
    X --> S["S — Spatial Prediction"]
    X --> I["I — Temporal Interpolation"]

    S --> A["A — Spatially Adjusted Interpolation"]
    I --> A

    P --> F["Four Candidate Estimates"]
    S --> F
    I --> F
    A --> F

    style P fill:#dbeafe,stroke:#2563eb,color:#000
    style S fill:#dcfce7,stroke:#16a34a,color:#000
    style I fill:#fef3c7,stroke:#d97706,color:#000
    style A fill:#ede9fe,stroke:#7c3aed,color:#000
```
````

## 4.1 P — Neural Prediction using M1

M1 is our previously trained neural model, which acts as a frozen predictor inside M3.

It uses learned relationships between pollutants, stations and time.

### Architecture

````
```mermaid
flowchart TD
    A["Masked Input"] --> B["CNN Feature Extraction"]
    B --> C["Spatial Transformer"]
    C --> D["Temporal Transformer"]
    D --> E["Reconstruction Layer"]
    E --> F["Neural Prediction P"]
```
````

### What does frozen mean?

The M1 model has already been trained.

During the subsequent guide training, its parameters remain unchanged.

**M1 parameters = 380,453**

Suppose M1 predicts the missing NO₂ reading as

\[ P=21 \]

However, a neural network can make errors, particularly when the missing-data pattern changes. Therefore, we generate additional estimates.

---

## 4.2 S — Spatial Prediction

Spatial prediction uses information from other monitoring stations.

Consider the readings at 11 AM.

|Station|NO₂|Example spatial weight|
|---|--:|--:|
|A|Missing|—|
|B|19|0.40|
|C|18|0.40|
|D|21|0.20|

The station graph represents relationships between monitoring stations.

````
```mermaid
flowchart TD
    B["Station B<br/>19"] -->|0.40| A["Station A<br/>Missing"]
    C["Station C<br/>18"] -->|0.40| A
    D["Station D<br/>21"] -->|0.20| A
    A --> S["Spatial Estimate = 19"]
```
````

A simplified weighted spatial estimate is

\[ S=(19\times0.4)+(18\times0.4)+(21\times0.2) \]\[ \boxed{S=19} \]

### Why do we need this?

If Station A stops recording data for several hours, other stations may still provide useful information about pollution conditions.

---

## 4.3 I — Temporal Interpolation

Temporal interpolation uses previous and subsequent observations from the same station.

|Time|NO₂|
|---|--:|
|10 AM|18|
|11 AM|Missing|
|12 PM|22|

Using linear interpolation,

\[ I=\frac{18+22}{2} \]\[ \boxed{I=20} \]

### Why do we need this?

Pollution measurements often change gradually over short periods.

For a short missing interval, simple interpolation can provide a strong estimate.

Its limitation is that it may miss sudden pollution spikes or drops.

---

## 4.4 A — Spatially Adjusted Temporal Interpolation

This combines temporal interpolation with changes observed at other stations.

Suppose temporal interpolation predicts 20.

However, other stations indicate that pollution at 11 AM is slightly higher than their interpolated trend.

We adjust the temporal prediction using that difference.

A simplified representation is

\[ A=I+(S_{\text{current}}-S_{\text{interpolated}}) \]

Suppose

- Temporal interpolation = 20
- Current spatial estimate = 19
- Interpolated spatial trend = 18.5

Then

\[ A=20+(19-18.5) \]\[ \boxed{A=20.5} \]

This allows the model to account for changes occurring across the monitoring network.

---

## Summary of all four predictions

|Candidate|Information used|Predicted NO₂|
|---|---|--:|
|P|Neural network|21|
|S|Other stations|19|
|I|Previous and subsequent hours|20|
|A|Spatially adjusted interpolation|20.5|

Now we have four different predictions for a single missing value.

**The next problem is deciding how much we should trust each prediction.**

This is where our learned guides come into play.

---

# 5. Stage 4 — Feature Construction

The model constructs 81 input features for each guide using information such as

- Available measurements
- Observation masks
- Neural predictions
- Spatial estimates
- Temporal estimates
- Adjusted interpolation
- Missing-data information

The exact channel-by-channel breakdown of all 81 features needs confirmation from the original implementation.

````
```mermaid
flowchart TD
    A["Observed Measurements"] --> G["Feature Construction"]
    B["Missing Data Mask"] --> G
    C["Neural Prediction P"] --> G
    D["Spatial Prediction S"] --> G
    E["Temporal Prediction I"] --> G
    F["Adjusted Prediction A"] --> G

    G --> H["81 Input Features"]
    H --> I["Reference Guide"]
    H --> J["Enhanced Guide"]
```
````

The purpose of feature construction is to provide enough information for the guides to determine which candidate estimates are reliable.

For example,

- If only one hour is missing, temporal interpolation might be reliable.
- If an entire station is missing, spatial information becomes more important.
- If many stations are missing, the neural predictor may become more useful.

---

# 6. Stage 5 — Dual-Guide Architecture of M3

This is the core architecture of M3.

M3 uses two learned guides.

|Component|Reference Guide|Enhanced Guide|
|---|---|---|
|Input features|81|81|
|Residual convolution blocks|2|2|
|Output channels|25|25|
|Parameters|41,305|41,305|
|Purpose|Standard missing patterns|Additional challenging missing patterns|

## Internal architecture of both guides

````
```mermaid
flowchart TD
    A["81 Input Features"] --> B["Linear Projection"]
    B --> C["Residual Convolution Block 1"]
    C --> D["Residual Convolution Block 2"]
    D --> E["Output Projection"]
    E --> F["25 Output Channels"]

    F --> G["20 Candidate Weights"]
    F --> H["5 Signed Corrections"]

    G --> I["Weighted Prediction"]
    H --> I
    I --> J["Guide Estimate"]

    style F fill:#fef3c7,stroke:#d97706,color:#000
    style J fill:#dcfce7,stroke:#16a34a,color:#000
```
````

## 6.1 Why 25 output channels?

We have five pollutants.

For each pollutant, the guide generates four candidate weights and one correction.

|Pollutant|P weight|S weight|I weight|A weight|Correction|
|---|---|---|---|---|---|
|PM₂.₅|✓|✓|✓|✓|✓|
|PM₁₀|✓|✓|✓|✓|✓|
|NO₂|✓|✓|✓|✓|✓|
|SO₂|✓|✓|✓|✓|✓|
|O₃|✓|✓|✓|✓|✓|

\[ 5\times4=20\text{ weights} \]\[ 5\times1=5\text{ corrections} \]\[ \boxed{20+5=25\text{ outputs}} \]

## 6.2 How does the guide calculate a prediction?

Suppose the guide generates these weights.

|Candidate|Prediction|Weight|Contribution|
|---|--:|--:|--:|
|P|21|0.20|4.20|
|S|19|0.30|5.70|
|I|20|0.40|8.00|
|A|20.5|0.10|2.05|
|**Total**||**1.00**|**19.95**|

The simplified prediction equation is

\[ \hat{Y}=w_PP+w_SS+w_II+w_AA+\Delta \]

Where \(\Delta\) is the learned correction.

Suppose the correction is +0.05.

\[ \hat{Y}=19.95+0.05 \]\[ \boxed{\hat{Y}=20} \]

## 6.3 Why do we need two guides?

The enhanced guide is trained using a mixture of missing-data scenarios.

|Training scenario|Proportion|
|---|--:|
|Original masking distribution|60%|
|Single pollutant dropout|10%|
|Particle or gas group outage|10%|
|Periodic gaps over 72 hours|10%|
|90% random missingness|10%|

The reference guide handles the original patterns, while the enhanced guide provides additional experience with difficult scenarios.

M3 uses the missing-data pattern to determine how to use these guides.

````
```mermaid
flowchart TD
    A["81 Input Features"] --> B["Reference Guide"]
    A --> C["Enhanced Guide"]
    D["Missing Pattern Analysis"] --> E["Guide Selection"]
    B --> E
    C --> E
    E --> F["Final M3 Prediction"]

    style F fill:#dcfce7,stroke:#16a34a,color:#000
```
````

For our running example, suppose the selected M3 prediction is

\[ \boxed{M3=20} \]

**At this point, M3 has completed its reconstruction.**

We can independently evaluate M3 without applying APR.

---

# 7. Stage 6 — APR Architecture

Now comes our additional statistical refinement mechanism.

## Why do we need APR after M3?

Consider these relationships.

- PM₂.₅ and PM₁₀ often exhibit related concentration patterns.
- NO₂ and O₃ have atmospheric chemical relationships.
- Measurements across stations and hours can be statistically dependent.

M3 already uses spatial and temporal information. APR explicitly models statistical dependencies between selected pollutant pairs to refine eligible predictions.

## APR architecture

````
```mermaid
flowchart TD
    A["Historical Training Data"] --> B["Covariance Estimation"]

    B --> C["PM2.5 and PM10<br/>Covariance Matrix"]
    B --> D["NO2 and O3<br/>Covariance Matrix"]

    E["Current Observed Values"] --> F["Conditional Gaussian Estimation"]
    G["Observation Mask"] --> F

    C --> F
    D --> F

    F --> H["Statistical Prediction"]
    I["M3 Prediction"] --> J["Pollutant-Specific Blending"]
    H --> J

    J --> K["APR Refined Prediction"]

    style H fill:#dbeafe,stroke:#2563eb,color:#000
    style I fill:#fef3c7,stroke:#d97706,color:#000
    style K fill:#dcfce7,stroke:#16a34a,color:#000
```
````

APR has two main phases.

1. Learning statistical relationships from historical training data.
2. Using those relationships to estimate missing values during inference.

---

# 8. Stage 7 — Covariance Matrix Generation

## What is covariance?

Covariance describes how two variables change together.

For example,

|Hour|PM₂.₅|PM₁₀|
|---|--:|--:|
|9 AM|20|40|
|10 AM|25|48|
|11 AM|30|55|
|12 PM|35|63|

Here, both pollutant concentrations generally increase together.

A covariance matrix captures such relationships across pollutants, stations and time.

## How do we get a 768 × 768 matrix?

For each pollutant pair, we have

- 2 pollutants
- 16 stations
- 24 hours

\[ 2\times16\times24=768 \]

Therefore, each pair has a covariance matrix of shape

\[ \boxed{768\times768} \]

|Covariance matrix|Shape|
|---|---|
|PM₂.₅ and PM₁₀|768 × 768|
|NO₂ and O₃|768 × 768|

These matrices capture relationships across different time lags, from 0 to 23 hours.

### What happens to SO₂?

SO₂ retains its M3 prediction under the reported configuration.

---

# 9. Stage 8 — Conditional Gaussian Estimation

This is the mathematical core of APR.

Suppose NO₂ is missing at Station A at 11 AM.

APR considers available information such as

- Observed NO₂ readings at other hours.
- Observed NO₂ readings at other stations.
- Available O₃ readings.
- Historical relationships between NO₂ and O₃.

Using these observations, APR calculates a conditional estimate.

The mathematical equation is

\[ \hat{x}_M= \mu_M+ \Sigma_{MO} (\Sigma_{OO}+\lambda I)^{-1} (x_O-\mu_O) \]

Don't worry about memorising the equation initially. Understand what each term represents.

|Symbol|Meaning|
|---|---|
|\(x_O\)|Currently observed values|
|\(\mu_O\)|Historical mean of observed variables|
|\(\mu_M\)|Historical mean of missing variables|
|\(\Sigma_{OO}\)|Relationships among observed variables|
|\(\Sigma_{MO}\)|Relationships between missing and observed variables|
|\(\lambda\)|Regularization value of 0.02|
|\(\hat{x}_M\)|Statistically estimated missing values|

The implementation described in our report uses a Cholesky solve for numerical stability.

For our example, suppose APR's statistical estimator predicts

\[ \boxed{G=16} \]

We now have two estimates.

|Method|Predicted NO₂|
|---|--:|
|M3|20|
|Gaussian estimator|16|

The next step is to combine them.

---

# 10. Stage 9 — Pollutant-Specific Weighted Blending

APR applies different blending weights to different pollutants.

|Pollutant|M3 weight|Statistical weight|Estimation scale|
|---|--:|--:|---|
|PM₂.₅|25%|75%|Logarithmic|
|PM₁₀|25%|75%|Logarithmic|
|NO₂|62.5%|37.5%|Linear|
|O₃|62.5%|37.5%|Linear|
|SO₂|100%|0%|Original|

These are the reported nominal weights for eligible missing entries.

For a linear-scale pollutant, the blending equation is

\[ Y_{\text{final}}=(1-\alpha)Y_{M3}+\alpha Y_G \]

For NO₂,

\[ \alpha=0.375 \]

Therefore,

\[ Y_{\text{final}}=0.625(20)+0.375(16) \]\[ =12.5+6 \]\[ \boxed{Y_{\text{final}}=18.5} \]

The particulate pair uses a logarithmic transformation, \(\log(1+x)\), for statistical estimation.

---

# 11. Stage 10 — Final Output Reconstruction

The final stage preserves all original observed values and fills only missing entries.

\[ X_{\text{final}}= M\odot X_{\text{observed}} +(1-M)\odot X_{\text{predicted}} \]

## Before reconstruction

|Station|9 AM|10 AM|11 AM|12 PM|1 PM|
|---|--:|--:|--:|--:|--:|
|A|15|18|❌|22|25|
|B|16|17|19|21|24|
|C|14|16|18|20|23|
|D|17|19|21|23|26|

## After M3 + APR reconstruction

|Station|9 AM|10 AM|11 AM|12 PM|1 PM|
|---|--:|--:|--:|--:|--:|
|A|15|18|**18.5**|22|25|
|B|16|17|19|21|24|
|C|14|16|18|20|23|
|D|17|19|21|23|26|

The reconstructed pollutant tensor has the logical shape

\[ \boxed{16\times24\times5} \]

When combined with the eight auxiliary channels, the completed input window retains its original shape of \(16\times24\times13\).

---

# 12. Complete Numerical Example in One Diagram

This is the diagram I recommend using in your presentation to explain how a single value is reconstructed.

````
```mermaid
flowchart TD
    A["Missing NO2<br/>Station A at 11 AM"]

    A --> B["Neural Prediction<br/>P = 21"]
    A --> C["Spatial Estimate<br/>S = 19"]
    A --> D["Temporal Estimate<br/>I = 20"]
    A --> E["Adjusted Estimate<br/>A = 20.5"]

    B --> F["Learned Guide Weights"]
    C --> F
    D --> F
    E --> F

    F --> G["Weighted Estimate<br/>19.95"]
    G --> H["Learned Correction<br/>+0.05"]
    H --> I["M3 Output = 20"]

    J["Observed NO2 and O3"] --> K["Gaussian Estimation"]
    L["Historical Covariance"] --> K
    K --> M["Statistical Estimate = 16"]

    I -->|62.5%| N["APR Blending"]
    M -->|37.5%| N

    N --> O["Final NO2 = 18.5"]

    style A fill:#fee2e2,stroke:#dc2626,color:#000
    style I fill:#fef3c7,stroke:#d97706,color:#000
    style M fill:#dbeafe,stroke:#2563eb,color:#000
    style O fill:#dcfce7,stroke:#16a34a,color:#000
```
````

---

# 13. CTDI vs Our Architecture — Side-by-Side

|Stage|Base CTDI|Our M3 + APR|
|---|---|---|
|Input|16 × 24 × 13|16 × 24 × 13|
|Masking|Binary masking|Mask-aware estimation|
|Feature extraction|1 × 1 CNN|Neural prior and candidate feature construction|
|Spatial learning|Spatial Transformer|Neural prior and station graph|
|Temporal learning|Temporal Transformer|Neural prior and temporal interpolation|
|Candidate generation|Direct reconstruction|Four candidate estimates|
|Decision mechanism|Learned attention and output projection|Dual learned guides|
|Error correction|Reconstruction layer|Learned residual correction|
|Statistical refinement|None separately|Paired Gaussian estimation|
|Pollutant-specific blending|None separately|Yes|
|Final output|Reconstructed window|Refined reconstructed window|

## Architecture comparison diagram

````
```mermaid
flowchart TD
    X["Input Dataset and Mask"]

    X --> A1["CTDI"]
    X --> B1["M3 + APR"]

    A1 --> A2["1 × 1 CNN"]
    A2 --> A3["Spatial Transformer"]
    A3 --> A4["Temporal Transformer"]
    A4 --> A5["1 × 1 CNN"]
    A5 --> A6["CTDI Output"]

    B1 --> B2["Four Candidate Estimates"]
    B2 --> B3["81-Feature Construction"]
    B3 --> B4["Dual Learned Guides"]
    B4 --> B5["M3 Output"]
    B5 --> B6["APR Statistical Refinement"]
    B6 --> B7["Final Output"]

    style A1 fill:#dbeafe,stroke:#2563eb,color:#000
    style A6 fill:#dbeafe,stroke:#2563eb,color:#000
    style B1 fill:#dcfce7,stroke:#16a34a,color:#000
    style B5 fill:#fef3c7,stroke:#d97706,color:#000
    style B7 fill:#dcfce7,stroke:#16a34a,color:#000
```
````

---

# 14. Model Size and Parameter Analysis

|Component|Parameters|
|---|--:|
|Frozen M1|380,453|
|Reference Guide|41,305|
|Enhanced Guide|41,305|
|APR additional neural parameters|0|
|**Total**|**463,063**|

### Estimated storage

|Component|FP32 storage|
|---|--:|
|M3 neural weights|1.77 MiB|
|PM₂.₅–PM₁₀ covariance matrix|2.25 MiB|
|NO₂–O₃ covariance matrix|2.25 MiB|
|**Total estimated storage**|**6.27 MiB**|

APR introduces zero additional neural parameters, although it requires additional statistical storage and computation.

The actual deployed model file size and runtime memory still require measurement.

---

# 15. Results Comparison with CTDI Base Paper

## 15.1 MAPE comparison

Lower is better.

|Missing rate|CTDI AU|M3|M3 + APR|
|---|--:|--:|--:|
|20%|14.45%|14.403%|**14.015%**|
|30%|15.05%|15.457%|**14.985%**|
|40%|**15.90%**|16.541%|16.002%|
|50%|17.26%|17.797%|**17.133%**|
|60%|**18.57%**|19.475%|18.667%|

## 15.2 Overall impact of APR across 51 development scenarios

|Metric|M3|M3 + APR|Relative improvement|
|---|--:|--:|--:|
|MAE|3.230|**3.152**|2.41%|
|RMSE|5.474|**5.346**|2.34%|
|MAPE|21.234%|**21.000%**|1.10%|

## 15.3 Performance under extreme missingness of 70–90%

|Metric|M3|M3 + APR|Relative improvement|
|---|--:|--:|--:|
|MAE|3.846|**3.499**|9.02%|
|RMSE|6.851|**6.211**|9.34%|
|MAPE|24.135%|**23.175%**|3.98%|

### What do these results suggest?

- APR improved M3 at all five common missing rates.
- APR recorded lower MAPE than published CTDI AU at three of five rates.
- APR provided larger improvements over M3 under extreme missingness.
- APR increased structured ozone outage MAPE from 14.888% to 15.087%, which remains a limitation.

**Research limitation:** The APR figures are preliminary development results from our project notes. CTDI and APR were evaluated using different experimental protocols, so we cannot yet claim controlled superiority over CTDI. The independent Q2 2022 evaluation covered M3 alone.

---

# 16. How to Explain This Architecture to Your Mentor

You can present it in the following way.

> Our proposed architecture follows a hybrid neural and statistical approach for spatial-temporal air pollution imputation.
> 
> Initially, we construct a 24-hour input tensor containing observations from 16 monitoring stations and 13 environmental features.
> 
> We generate four candidate estimates using a pretrained neural network, spatial graph information, temporal interpolation and spatially adjusted interpolation.
> 
> These estimates are combined with observation masks and other contextual features to construct an 81-dimensional feature representation. Two learned guides generate adaptive weights and residual corrections to produce the M3 prediction.
> 
> Subsequently, we apply APR, a statistical refinement mechanism that exploits covariance relationships between selected pollutant pairs across stations and time.
> 
> Finally, the statistical estimates are blended with the M3 predictions using pollutant-specific weights, and the original observed measurements are preserved to produce the reconstructed dataset.

---

## The most important concept to remember

|Component|Question it answers|
|---|---|
|**P**|What does the trained neural network predict?|
|**S**|What are other stations indicating?|
|**I**|What do previous and subsequent hours indicate?|
|**A**|How should changing spatial conditions adjust interpolation?|
|**M3**|How much should we trust each candidate prediction?|
|**APR**|Can relationships between pollutants further improve the prediction?|
|**Final output**|What value should replace the missing measurement?|

That is the complete conceptual journey from an incomplete input dataset to a reconstructed output dataset.
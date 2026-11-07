---
type: research-concept
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - research
  - concepts
  - generative-models
  - diffusion
---

# Diffusion Models for Missing-Data Imputation

## 1. Limitations of Deterministic Imputation

Classical deep learning architectures for spatio-temporal missing data (e.g., BRITS, SAITS, CTDI) are deterministic regressors trained via Mean Absolute Error (MAE) or Mean Squared Error (MSE) loss functions:
$$\mathcal{L}_{\text{det}}(\theta) = \frac{1}{|\Omega|} \sum_{(t, s, c) \in \Omega} |X_{t, s, c} - \mathcal{F}_\theta(\mathbf{X} \odot \mathbf{M}, \mathbf{M})_{t, s, c}|$$

When multiple physical trajectories are plausible (e.g., during an abrupt meteorological shift or sudden industrial plume), regression models predict the conditional expectation $\mathbb{E}[\mathbf{X} \mid \mathbf{X}_{\text{obs}}]$. This produces:
1. **Severe Over-Smoothing**: Variance is systematically suppressed, failing to reconstruct localized hazardous pollution spikes.
2. **Zero Uncertainty Bounds**: No native mechanism to assess whether a reconstructed concentration carries high confidence or severe uncertainty.

## 2. Generative Denoising Diffusion Probabilistic Formulation

Score-based diffusion models formulate imputation as sampling from the true multivariate conditional posterior distribution $p(\mathbf{X}_{\text{target}} \mid \mathbf{X}_{\text{observed}}, \mathbf{z}_C)$.

### Forward Noise Process
Given a normalized 24-hour observation tensor $\mathbf{X}_0 \in \mathbb{R}^{24 \times 13}$, Gaussian noise is injected over $T$ discrete diffusion timesteps:
$$q(\mathbf{X}_t \mid \mathbf{X}_{t-1}) = \mathcal{N}\left(\mathbf{X}_t; \sqrt{1 - \beta_t}\mathbf{X}_{t-1}, \beta_t \mathbf{I}\right)$$
Using the notation $\alpha_t = 1 - \beta_t$ and $\bar{\alpha}_t = \prod_{s=1}^t \alpha_s$, arbitrary noise states are evaluated in closed form:
$$\mathbf{X}_t = \sqrt{\bar{\alpha}_t}\mathbf{X}_0 + \sqrt{1 - \bar{\alpha}_t}\boldsymbol{\epsilon}, \quad \boldsymbol{\epsilon} \sim \mathcal{N}(\mathbf{0}, \mathbf{I})$$

### Conditional Reverse Denoising Process
A neural denoising backbone $\boldsymbol{\epsilon}_\theta(\mathbf{X}_t, t, \mathbf{M}, \mathbf{z}_C)$ is parameterized to estimate the injected Gaussian perturbation, conditioned on the observation mask $\mathbf{M}$ and SLM semantic narrative vector $\mathbf{z}_C$:
$$p_\theta(\mathbf{X}_{t-1} \mid \mathbf{X}_t, \mathbf{z}_C) = \mathcal{N}\left(\mathbf{X}_{t-1}; \boldsymbol{\mu}_\theta(\mathbf{X}_t, t, \mathbf{z}_C), \sigma_t^2 \mathbf{I}\right)$$
During conditional sampling, observed values $\mathbf{X}_{\text{obs}}$ are clamped or conditioned at each reverse iteration, ensuring reconstructed target cells remain consistent with surrounding empirical measurements.

## 3. Calibrated Probabilistic Metrics

By drawing $K$ independent stochastic sample paths ($\{\mathbf{X}^{(k)}\}_{k=1}^K$) from the reverse process:
- **Continuous Ranked Probability Score (CRPS)**: Measures probabilistic distribution sharpness and calibration:
  $$\text{CRPS}(F, y) = \int_{-\infty}^\infty \left( F(x) - \mathbb{I}(x \ge y) \right)^2 dx$$
- **Prediction Interval Coverage Probability (PICP)**: Verifies empirical coverage over $90\%$ and $95\%$ nominal intervals.

## 4. Navigation & Cross-Links

- Global Theory: [[Missing Data Imputation|Missing Data Imputation (Global Knowledge)]]
- Architecture Specification: [[Conditional Diffusion Model|Conditional Diffusion Model Architecture]]
- Loss Objectives: [[Loss Functions & Objectives|Loss Functions & Objectives]]
- Evaluation Protocol: [[Evaluation Metrics|Evaluation Metrics]]

---
type: planning
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - project
  - research
  - hypotheses
---

# Research Questions & Formal Hypotheses

## 1. Motivation & Theoretical Gaps

Standard spatial-temporal imputation architectures (e.g., BRITS, SAITS, CTDI) operate exclusively in numerical tensor space. They denoise masked matrices in an epistemic vacuum without awareness of macro synoptic weather regimes (e.g., winter monsoon vs typhoon passages), municipal rush-hour congestion peaks, or urban canyon microclimates. Conversely, Small Language Models (SLMs) excel at qualitative semantic reasoning over structured text narratives.

## 2. Research Questions (RQs)

- **RQ1 (Semantic Conditioning Advantage)**: Does conditioning a spatio-temporal diffusion model on natural-language atmospheric and urban contextual narratives ($\mathbf{z}_C$) improve pollutant reconstruction accuracy over purely numerical baselines?
- **RQ2 (Extreme Missingness Robustness)**: Under severe missingness regimes ($50\%$ to $70\%$ MCAR, continuous block missingness $>12\text{h}$, and full station blackouts), does semantic conditioning prevent model hallucination and maintain physical plausibility?
- **RQ3 (Uncertainty Quantification)**: Can an ensemble posterior distribution generated via conditional reverse diffusion provide calibrated prediction intervals that outperform deterministic point-estimate baselines?

## 3. Formal Hypotheses

### Hypothesis 1: SLM-Conditioned Semantic Prior (H1)
> *Conditioning the diffusion reverse process on dense semantic vectors $\mathbf{z}_C$ generated from 24-hour environmental narrative descriptors will yield a statistically significant reduction in Mean Absolute Error (MAE) on criteria pollutants ($\text{PM}_{2.5}$, $\text{NO}_2$, $\text{O}_3$) compared to the unconditional CTDI architecture (Yu et al., 2025).*
- **Verification Metric**: Paired Wilcoxon signed-rank test on test-set MAE across all 16 stations ($\alpha = 0.01$).

### Hypothesis 2: Robustness Under Extreme Missingness (H2)
> *Under block missingness regimes ($\ge 12\text{ hours}$) and complete single-station blackouts ($S_1, S_2$), SLM context vectors preserve diurnal baseline dynamics through cross-station semantic grounding, reducing peak reconstruction error by at least $15\%$ relative to spatial IDW and CTDI.*
- **Verification Metric**: Peak Hourly Reconstruction Error and Block-Specific MAE.

### Hypothesis 3: Calibrated Probabilistic Imputation (H3)
> *Posterior diffusion sampling generates calibrated $90\%$ and $95\%$ prediction intervals with empirical coverage probabilities matching nominal confidence levels while minimizing Continuous Ranked Probability Score (CRPS).*
- **Verification Metric**: Prediction Interval Coverage Probability (PICP) $\ge 0.90$ and mean CRPS evaluation against MCAR test scenarios.

## 4. Literature Claims vs Project Hypotheses

| Literature Claim (Yu et al., 2025) | Project Extension / Refinement |
| :--- | :--- |
| CNN-Transformer captures local spatial and global temporal dynamics. | Spatial convolutions lack non-Euclidean urban topology awareness; graph attention coupled with language priors resolves complex urban boundaries. |
| Deterministic MAE loss yields optimal point estimates. | Deterministic models underestimate extreme concentration spikes; generative diffusion samples posterior distributions reflecting true meteorological variance. |
| Numerical variables alone suffice for imputation. | Textual narratives synthesize cross-channel interactions (e.g., photochemical ozone formation under solar radiation and $\text{NO}_x$ titration) into compact conditioning tokens. |

## 5. Navigation

- Goals & Targets: [[Goals & Objectives|Goals & Objectives]]
- Baseline Specs: [[Baseline Imputation Models|Baseline Imputation Models]]

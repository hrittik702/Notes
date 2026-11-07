---
type: research-methodology
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - research
  - methodology
  - experimental-protocol
---

# End-to-End Scientific Research Methodology

## 1. Methodological Philosophy & Core Principles

This project establishes a standardized, reproducible, and leakage-safe experimental framework for spatial-temporal missing air quality data reconstruction. The scientific procedure is guided by three non-negotiable invariants:
1. **Cryptographic Raw Immutability**: All original telemetry source files ($683/683$) remain unaltered with verified SHA-256 manifests.
2. **Zero Target Data Leakage**:
   - Split chronologically into Train ($2019-01-01$ to $2021-01-13$), Validation ($2021-01-14$ to $2021-07-08$), and Test ($2021-07-09$ to $2021-12-31$).
   - 24-hour chronological purge buffers separate partitions to prevent sliding-window temporal contamination.
   - Normalization statistics (mean, std, min, max, robust quantiles) are strictly fitted on the Training partition.
3. **Conservation of Empirical Truth**:
   - Naturally occurring sensor dropouts ($55,876$ NaNs across AQ channels) are preserved bit-for-bit without artificial imputation.
   - Benchmark evaluation masks are applied exclusively over verified, ground-truth observed readings ($M_{\text{obs}} = 1$).

## 2. Five-Phase Research Workflow

```
Phase 1: Source Ingestion ───► Phase 2: Spatio-Temporal Grid ───► Phase 3: Sliding Windows
(Raw AQ, Met, Traffic)       (13-Channel Cartesian Tensor)      (24h Trajectories & Masks)
                                                                            │
Phase 5: Benchmark Evaluation ◄── Phase 4: Generative Training ◄────────────┘
(MAE, RMSE, CRPS, Ablations)     (SLM Context + Diffusion)
```

### Phase 1: Source-Specific Cleaning & Standardization
- Independently standardize heterogeneous raw archives: HKEPD air quality telemetry ($16$ stations), ERA5 land surface meteorological reanalysis ($0.1^\circ \times 0.1^\circ$), and Hong Kong Transport Department SpeedMap traffic speed archives ($774,686$ snapshots across $590$ core links).
- Physical bound validation and coordinate standardization under WGS84.

### Phase 2: Spatio-Temporal Tensor Alignment
- Assemble a unified hourly grid across $16 \text{ stations} \times 26,304 \text{ hours} = \mathbf{420,864} \text{ station-hours}$ for all 13 canonical channels.
- Project link-level road speeds onto stationary sensor nodes using Inverse Distance Weighting (IDW, $p=2$) based on symmetric Haversine geographical distance matrices.

### Phase 3: 24-Hour Observation Window Segmentation
- Generate non-leaking sliding observation windows ($\mathbf{X} \in \mathbb{R}^{24 \times 13}$) matching diurnal cycles ($420,496$ total windows).
- Construct binary observation masks $\mathbf{M} \in \{0, 1\}^{24 \times 13}$ reflecting natural missingness bit-for-bit.

### Phase 4: Context Generation & Generative Denoising
- Synthesize natural-language narrative descriptors from exogenous meteorology and calendar variables via a deterministic Environmental Context Builder.
- Map narratives into dense conditioning vectors $\mathbf{z}_C$ using a frozen Small Language Model.
- Train a conditional Denoising Diffusion Probabilistic Model (DDPM) equipped with spatio-temporal attention layers.

### Phase 5: Multi-Scale Benchmark Evaluation
- Evaluate reconstructed target values against identical pre-computed evaluation masks across:
  - Point MCAR ($10\%, 30\%, 50\%, 70\%$)
  - Temporal Continuous Block Missingness ($3\text{h}, 6\text{h}, 12\text{h}, 24\text{h}$)
  - Spatial Station Outages ($S_1, S_2, S_4, S_{\text{full}}$)
- Compute paired deterministic error metrics (MAE, RMSE, MAPE) and probabilistic uncertainty metrics (CRPS, PICP).

## 3. Navigation & Documentation

- Mathematical Formulation: [[Diffusion Models for Missing Data|Diffusion Models for Missing Data]]
- Masking Protocol: [[Experimental Dataset Construction & Masking Protocol|Dataset Construction & Masking Protocol]]
- Training Protocol: [[Experimental Training Protocol|Experimental Training Protocol]]
- Evaluation Metrics: [[Evaluation Metrics|Evaluation Metrics]]

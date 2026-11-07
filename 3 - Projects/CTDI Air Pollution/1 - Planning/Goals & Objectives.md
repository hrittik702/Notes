---
type: planning
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - project
  - research
  - goals
---

# Research Goals & Quantitative Objectives

## 1. Primary Research Goal

Establish an open, reproducible, and verifiable scientific benchmark for air pollution missing-data imputation that outperforms published state-of-the-art architectures (specifically Yu et al., *IEEE Transactions on Big Data*, 2025) across diverse missingness topographies using Small Language Model (SLM)-conditioned spatio-temporal diffusion.

## 2. Benchmark Comparison against Published Baseline (Yu et al., 2025)

The model evaluates test set performance against the published CTDI metrics on criteria pollutants:

| Missingness Scenario | Baseline CTDI MAE ($\text{PM}_{2.5}$) | Target Model MAE ($\text{PM}_{2.5}$) | Target Error Reduction | Target CRPS Improvement |
| :--- | :--- | :--- | :--- | :--- |
| **10% Point MCAR** | $6.18\text{ }\mu\text{g/m}^3$ | $\le 5.50\text{ }\mu\text{g/m}^3$ | $\ge 11.0\%$ | Calibrated baseline |
| **30% Point MCAR** | $7.45\text{ }\mu\text{g/m}^3$ | $\le 6.55\text{ }\mu\text{g/m}^3$ | $\ge 12.0\%$ | $\ge 10.0\%$ |
| **50% Point MCAR** | $9.82\text{ }\mu\text{g/m}^3$ | $\le 8.20\text{ }\mu\text{g/m}^3$ | $\ge 16.5\%$ | $\ge 15.0\%$ |
| **70% Point MCAR** | $13.40\text{ }\mu\text{g/m}^3$ | $\le 10.85\text{ }\mu\text{g/m}^3$ | $\ge 19.0\%$ | $\ge 20.0\%$ |
| **12h Block Missing** | $11.20\text{ }\mu\text{g/m}^3$ | $\le 9.10\text{ }\mu\text{g/m}^3$ | $\ge 18.7\%$ | $\ge 18.0\%$ |
| **Station Outage (S1)**| $14.15\text{ }\mu\text{g/m}^3$ | $\le 11.60\text{ }\mu\text{g/m}^3$ | $\ge 18.0\%$ | $\ge 15.0\%$ |

*Secondary criteria targets*: Achieve analogous relative error reductions ($\ge 12\%$) on $\text{NO}_2$ and $\text{O}_3$ concentrations.

## 3. Engineering & Dataset Deliverables

1. **Frozen Canonical Training Dataset v1.0**:
   - Standardized 13-channel Cartesian tensor ($16 \text{ stations} \times 26,304 \text{ hours} \times 13 \text{ channels}$).
   - Leakage-safe chronological splits: Train ($294,160$), Validation ($62,608$), Test ($62,224$).
   - Dual Parquet and dense NumPy `.npz` representations with cryptographic verification.
2. **Context Builder Engine**:
   - Zero-target leakage textual narrative builder extracting exogenous meteorology, temporal calendar cycles, and regional road network dynamics for arbitrary 24-hour observation windows.
3. **Reproducible Benchmark Evaluation Pipeline**:
   - Pre-computed deterministic evaluation masks across 12 standard benchmarking scenarios.
   - Comprehensive automated evaluation suite computing MAE, RMSE, MAPE, CRPS, and PICP.
4. **Comprehensive Publication Suite**:
   - Scientific paper manuscript, IEEE-style two-column PDF documentation, and code release.

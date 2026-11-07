---
type: planning
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - project
  - research
  - decisions
  - adr
---

# Architecture & Methodological Decision Records (ADRs)

## 1. Overview & Decision Framework

This document maintains the centralized register of all formal Architecture and Methodological Decision Records for the **CTDI Air Pollution (SLM-Conditioned Diffusion)** project.

Every architectural, mathematical, preprocessing, dataset, or experimental choice is governed by an ADR specifying:
- **Context**: The scientific challenge or operational dilemma.
- **Evidence**: The empirical datasets, papers, or benchmarks informing the choice.
- **Decision**: The chosen implementation invariant.
- **Alternatives Rejected**: Alternative approaches evaluated and why they were dismissed.
- **Consequences**: Direct advantages and trade-offs incurred.

---

## 2. Master Decision Index

### Dataset Decision Records
- **D01: Strict Adoption of CTDI Table I 13-Channel Formulation**: Adopts the exact 13 physical telemetry channels from Yu et al. (2025).
- **D02: Rejection of Traffic Volume & Adoption of Traffic Congestion**: Rejects non-existent volume counts and adopts saturation/speed mapping.
- **D03: Investigation of Visibility vs Rainfall** *(Superseded by D07)*.
- **D04: Absolute Prohibition Against Synthetic Data Injection**: Prohibits filling raw gaps with synthetic heuristics before tensor creation.
- **D05: Exclusion of Southern (#84) & North (#85) Stations**: Excludes stations commissioned post-2022 to preserve temporal alignment.
- **D06: Source-System Reconstruction vs Exact Raw Dataset Reproduction**: Distinguishes independent pipeline verification from verbatim file cloning.
- **D07: Formal Adoption of ERA5 Rainfall Substitution for Channel 9**: Substitutes unavailable airport visibility with physical ERA5 rainfall.

### Architecture Decision Records 
- **A01: Adoption of SLM Conditioning for Generative Diffusion**: Uses Small Language Models to encode structured environmental narratives as conditioning tokens $\mathbf{z}_C$.
- **A02: Discrete Cosine Diffusion Variance Schedule**: Employs cosine noise schedule over linear schedules to preserve fine-grained temporal structures.
- **A03: Multi-Modal Spatial Graph Attention Coupled with Temporal Transformer Blocks**: Models non-Euclidean urban station topologies via graph attention while capturing temporal dependencies via multi-head self-attention.

### Preprocessing Decision Records
- **P01: Inverse Distance Weighting (IDW, $p=2$) for Spatial Mapping**: Interpolates regional traffic speeds to station coordinates using Euclidean distance decay.
- **P02: Air Quality Stations as Immutable Coordinate Anchors**: Station coordinates define the immutable spatial graph anchors.
- **P03: Zero Data Leakage Enforcement**: Scalers fit exclusively on Training set ($294,160$ windows) with 24h chronological purge buffers.
- **P04: 24-Hour Sliding Window Geometry**: Adopts $(24 \times 13)$ sliding window geometry matching diurnal atmospheric cycles.

### Experimental Decision Records
- **E01: Multi-Scale Missingness Evaluation Matrix**: Standardizes evaluations across Point MCAR, Temporal Block Missingness, and Single/Multi Station Blackouts.
- **E02: Dual Deterministic and Probabilistic Metrics**: Evaluates accuracy via MAE, RMSE, and MAPE; evaluates calibration via CRPS and PICP.
- **E03: Primary Published Baseline Selection**: Formally benchmarks against the published CNN-Transformer baseline (Yu et al., IEEE TBDATA 2025).

## 3. Related Links

- Project Scope: [[Project Scope|Project Scope]]
- Research Status: [[Research Status|Research Status]]
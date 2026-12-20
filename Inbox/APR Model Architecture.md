```mermaid
flowchart TD
    X["INPUT DATASET<br/>16 stations × 24 hours × 13 features<br/>5 pollutants + 6 weather + 2 traffic"]

    X --> PRE["DATA PREPROCESSING<br/>Station alignment, normalization<br/>24-hour sliding window"]

    PRE --> MASK["OBSERVATION MASK<br/>1 = Observed, 0 = Missing<br/>Example: NO₂ at Station A, 11 AM"]

    MASK --> P
    MASK --> S
    MASK --> I

    subgraph ANCHORS["Four Candidate Estimates"]
        P["Neural Prior P<br/>Frozen M1: CNN + Spatial Transformer<br/>+ Temporal Transformer<br/>P = 21"]
        S["Spatial Estimate S<br/>Weighted station graph<br/>S = 19"]
        I["Temporal Estimate I<br/>Linear interpolation<br/>I = 20"]
        S --> A
        I --> A
        A["Adjusted Estimate A<br/>Temporal + Spatial correction<br/>A = 20.5"]
    end

    P --> F
    S --> F
    I --> F
    A --> F
    MASK --> F

    F["FEATURE CONSTRUCTION<br/>81 features per station-hour<br/>Candidates + Masks + Context"]

    F --> R
    F --> E

    subgraph GUIDES["M3 Dual-Guide Architecture"]
        R["Reference Guide<br/>Standard missing patterns"]
        E["Enhanced Guide<br/>Challenging missing patterns"]

        R --> ROUTE
        E --> ROUTE

        ROUTE["Mask-Based Router<br/>Select appropriate guide"]

        ROUTE --> W["Softmax Weights + Residual Correction<br/>20 weight logits + 5 corrections"]

        W --> M3["M3 PREDICTION<br/>Adaptive weighted fusion<br/>NO₂ = 20"]
    end

    subgraph STAT["APR Statistical Estimator"]
        H["Historical Training Data<br/>21,043 unique hours"]

        H --> PAIR["Pollutant Pairing<br/>PM2.5 ↔ PM10<br/>NO₂ ↔ O₃"]

        PAIR --> N["Remove hourly means<br/>Transform and standardize"]

        N --> C["Lag Covariance Estimation<br/>768 × 768 matrix per pair"]

        C --> G["Conditional Gaussian Estimation<br/>Cholesky solver<br/>Statistical NO₂ = 16"]
    end

    MASK --> G
    MASK --> GATE
    M3 --> GATE
    G --> GATE

    GATE{"APR Eligibility Check"}

    GATE -->|Eligible| BLEND["Pollutant-Specific Blending<br/>PM2.5 and PM10: 75% statistical<br/>NO₂ and O₃: 37.5% statistical<br/>SO₂: unchanged"]

    GATE -->|Not eligible| KEEP["Retain M3 Prediction"]

    BLEND --> RES["Refined Prediction<br/>0.625 × 20 + 0.375 × 16<br/>NO₂ = 18.5"]

    RES --> RESTORE
    KEEP --> RESTORE

    RESTORE["Restore Original Observations<br/>Replace only missing values<br/>Aggregate overlapping windows"]

    RESTORE --> OUT["FINAL OUTPUT<br/>Reconstructed air pollution dataset<br/>16 × 24 × 5 per window"]

    style X fill:#dbeafe,stroke:#2563eb,color:#111
    style MASK fill:#fee2e2,stroke:#dc2626,color:#111
    style F fill:#fef3c7,stroke:#d97706,color:#111
    style M3 fill:#dbeafe,stroke:#2563eb,color:#111
    style G fill:#ede9fe,stroke:#7c3aed,color:#111
    style BLEND fill:#ede9fe,stroke:#7c3aed,color:#111
    style RES fill:#dcfce7,stroke:#16a34a,color:#111
    style OUT fill:#dcfce7,stroke:#16a34a,color:#111
```
![[Pasted image 20261220212639.jpg]]
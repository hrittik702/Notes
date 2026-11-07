---
type: research-concept
project: CTDI Air Pollution
domain: spatial-temporal-ml
status: active
tags:
  - research
  - concepts
  - environmental-science
---

# Spatial-Temporal Environmental Dynamics in Urban Air Pollution

## 1. Physical Foundations & Chemical Coupling

Urban air quality is governed by coupled physical transport dynamics and non-linear photochemical chemical kinetics:

- **Primary Traffic Pollutants ($\text{NO}_2$, $\text{CO}$, Particulates)**:
  - Directly emitted at ground level by motor vehicles along highway corridors and dense urban canyons (e.g., Causeway Bay, Mong Kok).
  - Strong diurnal bimodal concentration profiles matching morning ($07:00–09:00$) and evening ($17:00–20:00$) traffic congestion peaks.
- **Secondary Photochemical Oxidants ($\text{O}_3$)**:
  - Ground-level ozone is not directly emitted; it is photochemically generated through complex reactions between volatile organic compounds (VOCs) and nitrogen oxides ($\text{NO}_x$) driven by solar radiation:
    $$\text{NO}_2 + h\nu \xrightarrow{\lambda < 420\text{ nm}} \text{NO} + \text{O}(^3P), \quad \text{O}(^3P) + \text{O}_2 + M \rightarrow \text{O}_3 + M$$
  - In high-$\text{NO}$ urban street canyons, ozone is rapidly titrated: $\text{NO} + \text{O}_3 \rightarrow \text{NO}_2 + \text{O}_2$, causing urban ozone valleys during peak traffic hours, while rural downwind stations (e.g., Tap Mun) accumulate regional ozone plumes.
- **Particulate Matter ($\text{PM}_{2.5}, \text{PM}_{10}$)**:
  - Formed via direct mechanical suspension (dust, brake wear) and secondary aerosol condensation (sulfate/nitrate formation under humid marine atmospheric regimes).

## 2. Spatial Topography & Non-Euclidean Sensor Networks

In the Hong Kong SAR domain, spatial relationships between the 16 monitoring stations deviate significantly from pure Euclidean distance:
- **Topographical Barriers**: High relief features (e.g., Tai Mo Shan, Victoria Peak) partition urban air basins, decoupling wind fields between the New Territories (Yuen Long, Tuen Mun) and the Victoria Harbour basin (Central, Tsim Sha Tsui).
- **Urban Microclimates**: Street aspect ratios ($H/W > 2$) create recirculating vortex flow regimes that trap vehicular exhaust near roadside stations, contrasting sharply with elevated rural background stations.
- **Spatio-Temporal Graph Formulation**: Sensor stations are represented as nodes $\mathcal{V}$ in a graph $\mathcal{G} = (\mathcal{V}, \mathcal{E}, \mathbf{W})$, where edge weights $W_{ij}$ encode symmetric Haversine geographic proximity modulated by land-use topography and predominant wind advection vectors.

## 3. Implications for Generative Imputation

1. **Cross-Channel Constraints**: Reconstructing a missing $\text{O}_3$ reading requires conditioning on observed $\text{NO}_2$ and solar radiation/temperature to preserve photochemical titration balance.
2. **Regional Advection Priors**: Reconstructing missing downwind station data requires tracking the upstream pollutant concentration vector along the wind direction angle $\theta$.

## 4. Navigation & Cross-Links

- Global Theory: [[Spatial-Temporal Modeling|Spatial-Temporal Modeling (Global Knowledge)]]
- Station Topography: [[Station Inventory & Spatial Network|Station Inventory & Spatial Network]]
- Channel Definitions: [[CTDI 13-Channel Specification|CTDI 13-Channel Specification]]
- Baseline Literature: [[CTDI Paper Exhaustive Analysis|CTDI Paper Exhaustive Analysis]]

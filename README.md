# Explainable AI for Flood Risk Prediction in Pakistan

## Current status

**In Development (starter).** Antecedent rainfall totals that use prior observations and exclude same-day rainfall.

## Project overview

Assess flood susceptibility in Pakistan from historical floods, rainfall, terrain, and environmental variables.

## Problem statement

Flood exposure varies sharply by location, while historical observations and environmental inputs arrive at different spatial and temporal resolutions.

## Research objectives

Align flood labels and environmental features, compare tree-based models, and explain which inputs contribute to spatial predictions.

## Proposed methodology

1. Combine labeled flood events with rainfall, elevation, and environmental layers.
2. Align coordinate systems and grid cells; derive antecedent rainfall and terrain features.
3. Compare Random Forest and XGBoost using spatial and temporal holdouts.
4. Visualize susceptibility and SHAP summaries on an interactive map.

## Technology stack

The current starter uses Python 3.10+ and the standard library. Proposed stack: Python, Pandas, scikit-learn, XGBoost, SHAP, GeoPandas, Plotly, Streamlit.

## Dataset sources

Scope observations to Pakistan and record source resolution, event timing, and missing coverage. Keep label and feature timestamps separate.

- [NASA IMERG precipitation](https://gpm.nasa.gov/data/imerg)
- [NASA SRTM elevation](https://www.earthdata.nasa.gov/data/instruments/srtm)
- [Global Flood Database](https://global-flood-database.cloudtostreet.ai/)

## Installation and checks

With Python 3.10 or later, clone the repository and run from its root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The starter needs no external packages or downloaded data.

## Planned features

- Historical flood analysis
- geospatial preprocessing
- environmental features
- model comparison
- SHAP
- susceptibility maps

## Development roadmap

1. Document dataset access and create a reproducible split.
2. Implement and evaluate the baseline pipeline.
3. Compare proposed methods and record limitations.
4. Publish reproducible findings and a demo after validation.

## Evaluation metrics

Report PR-AUC, calibration, and recall by held-out region and event. Compare against simple baselines and check for spatial leakage and class imbalance.

## Limitations

The starter assumes daily aligned rainfall. Remote-sensing joins, validated labels, operational forecasting, and maps remain planned.

## Future improvements

An experimental susceptibility map with documented uncertainty and feature attributions. Supports climate resilience research and SDG 13 planning. The prototype is for research and education.

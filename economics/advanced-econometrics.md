
---
name: advanced-econometrics
description: Structured workflow for developing and applying advanced econometric techniques, including panel data models, structural estimation and dynamic modeling, to answer complex economic questions and simulate policy outcomes.
category: analysis
trigger:
  - "advanced econometrics"
  - "structural modeling"
  - "dynamic model"
  - "panel data"
  - "simulate policy"
output:
  - model_specification
  - estimated_parameters
  - simulation_results
success_criteria:
  - econometric models are appropriately specified and grounded in economic theory
  - estimation methods are correctly implemented and results are interpretable
  - simulations or counterfactuals provide insight into policy impacts
  - analysis is reproducible with code and data
---

# Advanced Econometrics and Structural Modeling Workflow

This skill assists applied economists who want to move beyond basic regression analysis to estimate complex relationships and simulate the effects of policies or shocks.  It is relevant for research on labor supply, childcare policy, regional growth or any context requiring dynamic or structural models.

## Stage 1 — Define Economic Model and Objectives

Ask the user:
- What economic behavior or decision process is being modeled?  Examples: labor force participation, household childcare choices, firm location decisions.
- What policy or counterfactual scenarios are of interest?
- What are the key state variables, choices and constraints in the model?

Use economic theory to specify functional forms and relationships among variables.

## Stage 2 — Select Econometric Approach

Based on the objectives:
- **Panel Data Methods:** Fixed effects, random effects, difference‑in‑differences with multiple time periods, dynamic panel models (e.g. Arellano‑Bond).
- **Limited Dependent Variable Models:** Probit, logit, ordered or multinomial choice models for discrete choices (e.g. hours worked categories).
- **Structural Models:** Discrete choice dynamic programming, equilibrium search models, general equilibrium frameworks.
- **Time‑Series and State‑Space Models:** VARs, error correction models, Kalman filtering.

Consider computational complexity and data requirements.

## Stage 3 — Data Preparation

Prepare panel or cross‑sectional data:
- Ensure correct alignment of time periods and units.
- Construct variables consistent with the theoretical model.
- Handle missing data and measurement error.
- Normalize or scale variables as appropriate.

## Stage 4 — Estimation

### Panel and Reduced Form Models
- Use software packages to estimate fixed or random effects models.
- Test for serial correlation, heteroskedasticity and cross‑section dependence.
- Implement specification tests (Hausman, F‑tests).

### Structural Estimation
- Choose estimation method (method of moments, maximum likelihood, simulated method of moments, Bayesian estimation).
- Program the model solution and estimation routines, possibly using specialized libraries.
- Validate the model by checking in‑sample fit and out‑of‑sample predictive performance.

### Dynamic Models
- Estimate dynamic models with appropriate instruments or lag structures.
- Use state‑space models to extract unobserved components if needed.

## Stage 5 — Simulation and Policy Analysis

Once parameters are estimated:
- Simulate the model under current policy to match observed data.
- Counterfactually simulate policy changes (e.g. increased childcare subsidies, changes in minimum wage).
- Compute elasticities, welfare measures and distributional effects.

## Stage 6 — Robustness and Reproducibility

- Conduct sensitivity analyses to model assumptions and parameter values.
- Check robustness using alternative model specifications.
- Document code and data so that results can be replicated.

## Conclusion

Advanced econometric and structural modeling techniques allow economists to understand complex behaviors and simulate policy impacts.  This workflow provides a systematic approach to defining models, preparing data, estimating parameters, running simulations and communicating findings.

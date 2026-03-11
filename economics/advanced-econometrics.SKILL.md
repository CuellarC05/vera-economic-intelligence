---
name: advanced-econometrics
description: Develop and apply advanced econometric and structural techniques for causal inference and policy simulation.
owner: Vera / Economics
tags: [econometrics, structural, modeling, simulation]
triggers: ["advanced econometrics", "structural modeling", "panel data", "simulate policy"]
inputs:
  - name: analysis_question
    type: string
    required: true
outputs:
  - name: model_specification
    type: document
  - name: estimation_results
    type: file
  - name: simulation_results
    type: document
examples:
  - prompt: |
      I want to estimate the effect of childcare subsidies on maternal employment using panel data; propose model and estimation plan.
    expected: |
      Suggested model(s), identification strategy, data requirements, estimation steps, and robustness checks.
guardrails: |
  For high-stakes policy claims, require human review of identification assumptions and result interpretation.
---

Purpose

Support applied economists in specifying models, preparing data, estimating parameters, and simulating counterfactual policies.

Workflow

1. Define economic model and research objectives.
2. Select econometric approach (panel, limited dependent, structural, time-series).
3. Prepare data consistent with model assumptions.
4. Estimate models and run specification tests.
5. Simulate policy scenarios and compute welfare metrics.
6. Conduct robustness and reproducibility checks.

---
name: causal-inference
description: Design and implement causal inference analyses to estimate impacts of policies and interventions using observational or experimental data.
owner: Vera / Economics
tags: [causal, evaluation, econometrics]
triggers: ["causal inference", "policy evaluation", "estimate impact"]
inputs:
  - name: study_question
    type: string
    required: true
outputs:
  - name: causal_model_specification
    type: document
  - name: estimated_effects
    type: document
  - name: robustness_checks
    type: document
examples:
  - prompt: |
      I want to estimate the impact of expanded childcare subsidies on employment using county-level data.
    expected: |
      Recommended identification strategy, data needs, estimation plan and robustness checks.
guardrails: |
  Require explicit statement of identification assumptions; escalate for high-stakes policy claims requiring external validation.
---

Purpose

Provide a systematic workflow for selecting identification strategies (DiD, RD, IV, synthetic control), preparing data, estimating effects and conducting robustness checks.

Workflow

1. Formulate causal question and mechanism.
2. Choose identification strategy and justify assumptions.
3. Prepare and validate data, construct treatment indicators.
4. Estimate models, run diagnostics and sensitivity analyses.
5. Interpret results and document limitations.

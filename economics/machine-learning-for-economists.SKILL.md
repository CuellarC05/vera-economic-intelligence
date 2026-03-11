---
name: machine-learning-for-economists
description: Apply machine learning methods to economic data for prediction, pattern discovery, and complementary analysis.
owner: Vera / Economics
tags: [machine-learning, prediction, text-analysis]
triggers: ["machine learning", "predict", "classification model", "cluster analysis"]
inputs:
  - name: task_description
    type: string
    required: true
outputs:
  - name: model_plan
    type: document
  - name: trained_models
    type: file
  - name: model_diagnostics
    type: document
examples:
  - prompt: |
      Build a model to predict county-level childcare provider closures using administrative and ACS data.
    expected: |
      Feature engineering plan, algorithm suggestions, training/validation split, and evaluation metrics.
guardrails: |
  Ensure interpretability for policy contexts; flag when models may amplify biases or require anonymization.
---

Purpose

Guide ML workflows for economists: define tasks, prepare features, select models, evaluate and interpret results.

Workflow

1. Define ML task in economic context.
2. Prepare and split data; engineer features.
3. Select and train models with cross-validation.
4. Evaluate diagnostics and interpretability (SHAP, feature importance).
5. Deploy or integrate results into dashboards and policy briefs with documented limitations.

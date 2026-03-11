---
name: decision-making-uncertainty
description: Structured workflow to make decisions under uncertainty by balancing evidence, stakeholder priorities, and risk.
owner: Vera / Personal
tags: [decision-support, strategy]
triggers: ["decision-making","evaluate options","risk analysis"]
inputs:
  - name: decision_context
    type: string
    required: true
outputs:
  - name: decision_framework
    type: document
  - name: prioritized_options
    type: document
examples:
  - prompt: |
      Help choose between two grant proposals with different timelines and resource demands.
    expected: |
      A weighted scoring matrix, sensitivity analysis, and recommended option.
guardrails: |
  Make uncertainty and assumptions explicit; avoid recommending actions that require private data disclosure.
---

Purpose

Provide a repeatable process for clarifying context, generating options, weighting criteria, and documenting a defensible decision.

Workflow

1. Clarify objective, constraints, stakeholders, and horizon
2. Generate options and define criteria
3. Score options, run sensitivity checks, and document rationale
4. Choose, document, and plan contingencies

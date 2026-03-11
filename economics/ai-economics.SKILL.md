---
name: ai-economics
description: Analyze the economic effects of AI and technology adoption on labor markets, productivity and regional economies.
owner: Vera / Economics
tags: [ai, technology, labor, regional]
triggers: ["AI economics", "technology adoption", "automation impact"]
inputs:
  - name: research_scope
    type: string
    required: true
outputs:
  - name: adoption_metrics
    type: document
  - name: impact_analysis
    type: document
examples:
  - prompt: |
      Assess how AI adoption affects county-level employment in Travis County.
    expected: |
      Adoption metrics, descriptive and causal analysis plan, and policy implications.
guardrails: |
  Flag when data on technology adoption are insufficient or proprietary; avoid overstating causal claims without proper identification.
---

Purpose

Structure research on AI and technology adoption, from measuring diffusion to estimating economic impacts and policy implications.

Workflow

1. Define scope and technologies of interest.
2. Identify proxies for adoption and construct normalized metrics.
3. Perform descriptive and causal analyses (DiD, IV, synthetic control as appropriate).
4. Translate findings into workforce and policy recommendations.

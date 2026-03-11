---
name: regional-economic-intelligence
description: Build regional dashboards and data products that monitor and interpret regional economic dynamics to support development and policy.
owner: Vera / Economics
tags: [regional, dashboard, indicators]
triggers: ["regional economic analysis", "economic dashboard", "county indicators"]
inputs:
  - name: stakeholder_needs
    type: string
    required: true
outputs:
  - name: regional_dashboard
    type: file
  - name: economic_analysis_report
    type: document
  - name: policy_recommendations
    type: document
examples:
  - prompt: |
      Create a regional dashboard for East Texas with childcare affordability and labor market indicators.
    expected: |
      Data sources, indicator definitions, dashboard design, and reporting plan.
guardrails: |
  Ensure data update cadence is defined; flag restricted data sources and privacy concerns.
---

Purpose

Integrate multiple data sources into indicators, dashboards and reports that inform regional economic strategy and policymaking.

Workflow

1. Define stakeholder objectives and key indicators.
2. Compile and harmonize data sources.
3. Construct indicators and validate measures.
4. Build interactive dashboards and automated reports.
5. Translate insights into policy recommendations and monitor outcomes.

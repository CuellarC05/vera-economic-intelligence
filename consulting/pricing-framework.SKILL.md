---
name: pricing-framework
description: Guidelines for estimating project costs and choosing a transparent pricing model for consulting engagements.
owner: Vera / Consulting
tags: [consulting, pricing, proposals]
triggers: ["pricing framework", "price a project", "estimate project cost"]
inputs:
  - name: scope_document
    type: file
    required: true
outputs:
  - name: pricing_summary
    type: document
examples:
  - prompt: |
      Given this scope, produce a pricing framework with model options and an estimate.
    expected: |
      A table of pricing options (fixed, hourly, hybrid), cost breakdown, contingency, and assumptions.
guardrails: |
  Do not present pricing for regulated procurement without legal review; escalate when procurement rules apply.
---

Purpose

Translate scope and workplan into a justified price estimate and clear pricing options for the client.

Workflow

1. Review Scope and Deliverables
2. Estimate Effort by Role
3. Select a Pricing Model
4. Calculate Direct Costs and Contingency
5. Align with Client Budget
6. Document Assumptions and Terms
7. Present Pricing Options

Outputs

Produces a transparent pricing summary and recommended pricing model tailored to project complexity and client constraints.

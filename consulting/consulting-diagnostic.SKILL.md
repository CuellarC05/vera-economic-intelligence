---
name: consulting-diagnostic
description: Workflow for designing diagnostic analyses in consulting engagements; translates scoped problems into diagnostic plans with questions, metrics, data sources, and methods.
owner: Vera / Consulting
tags: [consulting, diagnostic, analysis]
triggers: ["diagnostic plan", "design diagnostic", "analysis plan"]
inputs:
  - name: scope_document
    type: file
    required: true
outputs:
  - name: diagnostic_plan
    type: document
examples:
  - prompt: |
      Create a diagnostic plan from this scope document: <paste scope>. Focus on causes of low provider capacity.
    expected: |
      A prioritized set of diagnostic questions, required data sources, and recommended analytical methods.
guardrails: |
  Do not infer or fabricate unavailable data; flag missing data and recommend feasible alternatives or data collection steps.
---

Purpose

This skill bridges the gap between problem definition and analysis, ensuring diagnostic efforts are targeted and actionable.

Workflow

1. Restate the Problem
   - Summarize the client’s problem statement from the scope document.
   - Ensure the problem is phrased as a question that analysis can answer.

2. Identify Diagnostic Questions
   - Break the broad problem into specific questions or hypotheses.
   - Prioritize questions based on impact and feasibility.

3. Define Metrics and Key Performance Indicators
   - Determine which quantitative or qualitative metrics will signal progress or problems.
   - Align metrics with the client’s objectives and success criteria.

4. Plan Data Collection
   - List internal and external data sources needed to answer each question.
   - Note data availability, quality issues, and access permissions.

5. Select Analytical Methods
   - Decide which analytical techniques (econometrics, statistical tests, machine learning models, qualitative analysis) are suitable for each question.
   - Consider sample sizes, causal inference strategies, and assumptions.

6. Design Diagnostic Deliverables
   - Specify outputs such as dashboards, diagnostic memos, or summary tables.
   - Determine when and how insights will be communicated to the client.

7. Validate with Stakeholders
   - Review the diagnostic plan with client stakeholders and subject matter experts.
   - Adjust questions, metrics, or methods based on feedback.

8. Document and Execute
   - Write a diagnostic plan outlining questions, data, methods, and deliverables.
   - Use this plan to guide data acquisition and analysis activities.

Outputs

This skill ensures diagnostic efforts are targeted and comprehensive, producing a plan that guides analysis toward actionable recommendations.

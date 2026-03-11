---
name: stakeholder-briefing
description: Craft concise, audience-tailored briefings and presentations that translate analysis into actionable recommendations.
owner: Vera / Consulting
tags: [consulting, communication, stakeholder-engagement]
triggers: ["stakeholder briefing", "prepare briefing", "presentation for stakeholders"]
inputs:
  - name: analysis_summary
    type: file
    required: true
outputs:
  - name: briefing_materials
    type: document
examples:
  - prompt: |
      Prepare a stakeholder briefing from these analysis notes: <paste>. Target audience: county leaders.
    expected: |
      A short briefing with key insights, visuals, talking points, and recommended next steps.
guardrails: |
  Avoid revealing sensitive personal data; flag any outputs that require anonymization or legal review.
---

Purpose

Translate technical findings into persuasive, accessible materials tailored for non-technical stakeholders.

Workflow

1. Identify Audience
2. Highlight Key Insights and Implications
3. Translate Technical Language to Plain Terms
4. Structure the Briefing (Intro, Findings, Implications, Recommendations)
5. Use Visuals That Support the Narrative
6. Prepare Talking Points and Q&A
7. End with Clear Call to Action

Outputs

Produces stakeholder-ready briefs, slides, and talking points aligned to the audience and decision context.

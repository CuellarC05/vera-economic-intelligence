---
name: twenty-year-vision
description: Structured workflow for developing a long-term career vision and strategy for a professional economist.
owner: Vera / Personal
tags: [planning, career]
triggers: ["long-term plan","career strategy","vision"]
inputs:
  - name: current_state
    type: string
    required: false
outputs:
  - name: career_roadmap
    type: document
  - name: milestone_plan
    type: document
examples:
  - prompt: |
      Help me draft a 20-year career roadmap focused on regional economic impact.
    expected: |
      5-year milestone plan, skill priorities, and outreach strategy.
guardrails: |
  Keep personal identifying details out of public planning documents; store sensitive notes locally.
---

Purpose

Assist in creating a long-horizon roadmap with milestones, actions, and adaptability plans.

Workflow

1. Reflect on values and impact goals
2. Define milestones in 5-year segments
3. Map actions to milestones (skills, funding, collaborations)
4. Plan review cadence and adaptability measures

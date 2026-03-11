---
name: economic-communication
description: Guidance for communicating economic insights to diverse audiences using narratives, visuals and delivery strategies.
owner: Vera / Leadership
tags: [communication, presentation, outreach]
triggers: ["communicate findings", "prepare a presentation", "write an op-ed"]
inputs:
  - name: audience_and_objective
    type: string
    required: true
outputs:
  - name: message_outline
    type: document
  - name: visual_plan
    type: document
  - name: narrative_script
    type: document
examples:
  - prompt: |
      Prepare a 10-minute presentation for county leaders on childcare affordability findings.
    expected: |
      Key messages, slide outline, suggested visuals and talking points.
guardrails: |
  Avoid sharing sensitive individual-level data; require human review for public messaging that could affect stakeholders.
---

Purpose

Turn research outputs into clear, audience-appropriate narratives, visuals and delivery plans that support policy engagement.

Workflow

1. Define audience and objective.
2. Craft key messages and story arc.
3. Design visuals and supplementary materials.
4. Tailor tone and practice delivery; collect feedback and iterate.

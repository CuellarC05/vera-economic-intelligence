---
name: presentation-skills
description: Prepare and deliver effective presentations with strong narrative, visuals and delivery techniques.
owner: Vera / Leadership
tags: [presentation, public-speaking, slides]
triggers: ["presentation skills", "public speaking", "prepare a talk"]
inputs:
  - name: talk_context
    type: string
    required: true
outputs:
  - name: presentation_outline
    type: document
  - name: slide_deck_plan
    type: document
  - name: delivery_strategy
    type: document
examples:
  - prompt: |
      Prepare a 12-minute conference talk on childcare affordability for policymakers.
    expected: |
      A concise outline, slide plan, visuals suggestions, timing, and rehearsal checklist.
guardrails: |
  Recommend professional media or accessibility review for public-facing materials when needed.
---

Purpose

Guide users through objective-setting, structuring, slide design, rehearsal, delivery and post-talk reflection.

Workflow

1. Define objective and audience
2. Structure the presentation and story arc
3. Design slides and visuals
4. Practice and refine delivery
5. Engage and adapt during the talk
6. Reflect and improve

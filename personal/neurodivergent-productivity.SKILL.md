---
name: neurodivergent-productivity
description: Workflow to reduce cognitive overload, structure tasks, and maintain focus for neurodivergent professionals.
owner: Vera / Personal
tags: [productivity, neurodiversity]
triggers: ["I feel overwhelmed","focus help","executive function help"]
inputs:
  - name: task_dump
    type: string
    required: true
outputs:
  - name: task_plan
    type: document
  - name: schedule
    type: document
examples:
  - prompt: |
      I have many research and admin tasks; help me plan a week.
    expected: |
      Categorized tasks, micro-actions, and an energy-based schedule.
guardrails: |
  Avoid storing identifiable personal notes in public outputs; recommend local-only journaling for private reflections.
---

Purpose

Transform large workloads into actionable micro-steps and schedule them by cognitive energy.

Workflow

1. Capture a task dump without organizing
2. Classify tasks into categories and break into micro-actions
3. Produce an energy-aware weekly schedule
4. Protect hyperfocus windows and provide communication templates

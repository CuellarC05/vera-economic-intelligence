---
name: networking-and-collaboration
description: Build and sustain professional networks and productive collaborations to advance research and policy work.
owner: Vera / Leadership
tags: [networking, collaboration, partnerships]
triggers: ["networking", "build professional network", "collaboration"]
inputs:
  - name: goals_and_target_community
    type: string
    required: true
outputs:
  - name: networking_strategy
    type: document
  - name: collaboration_plan
    type: document
examples:
  - prompt: |
      Help me build a networking plan to connect with regional economic development officers and potential funders.
    expected: |
      Target list, outreach scripts, follow-up cadence, and collaboration initiation checklist.
guardrails: |
  Do not send messages on behalf of users; provide templates and guidance instead.
---

Purpose

Provide systematic steps to identify targets, connect, initiate collaborations, and maintain professional relationships.

Workflow

1. Define networking goals and target communities
2. Identify and connect (events, introductions, online engagement)
3. Build relationships with reciprocity
4. Initiate collaborations with clear objectives and roles
5. Maintain and evaluate the network

---
name: leadership-development
description: Cultivate leadership, team management, mentoring and organizational influence for research leaders.
owner: Vera / Leadership
tags: [leadership, mentoring, management]
triggers: ["leadership training", "manage a team", "mentor students"]
inputs:
  - name: role_context
    type: string
    required: true
outputs:
  - name: leadership_plan
    type: document
  - name: mentoring_strategy
    type: document
examples:
  - prompt: |
      I run a small research lab; help me build a leadership development plan and mentoring strategy.
    expected: |
      A personal leadership vision, team roles, delegation plan, mentoring schedule, and feedback loop.
guardrails: |
  Advise on professional development only; escalate requests for legal, medical, or HR-specific actions to appropriate experts.
---

Purpose

Support academic and research leaders in developing leadership style, managing teams, mentoring junior staff, and improving organizational culture.

Workflow

1. Self-assessment and goal setting
2. Develop leadership qualities (EQ, decision making, adaptive leadership)
3. Team management and delegation
4. Mentorship and coaching plans
5. Communication and conflict resolution
6. Reflection and continuous improvement

---
name: client-scoping
description: Structured workflow for scoping consulting projects by capturing client objectives, constraints, stakeholders, data needs, and desired outcomes.
owner: Vera / Consulting
tags: [consulting, scoping, project-management]
triggers: ["scope a project", "define scope", "client scoping"]
inputs:
  - name: client_brief
    type: string
    required: true
outputs:
  - name: scope_document
    type: document
examples:
  - prompt: |
      The client wants help evaluating childcare access in Travis County. Help me scope the engagement.
    expected: |
      A concise scope document listing objectives, deliverables, timelines, data needs, and constraints.
guardrails: |
  If client requests legal advice or sensitive personal data access, escalate to a human and refuse automated handling.
---

Purpose

Use this skill at the start of a consulting engagement to capture objectives, stakeholders, constraints, and deliverables.

Workflow

1. Define the Problem
   - Ask the client to articulate the core issue they want to address.
   - Clarify ambiguous language or jargon.

2. Establish Objectives
   - Identify what success looks like for the client.
   - Distinguish between must-have and nice-to-have outcomes.

3. Identify Stakeholders
   - List individuals and groups affected by the project.
   - Understand their roles, interests, and influence.

4. Outline Deliverables
   - Define the tangible outputs expected (e.g., reports, dashboards, workshops).
   - Specify format, level of detail, and desired frequency (if iterative).

5. Determine Data Requirements
   - Identify data sources (internal/external) needed to answer the problem.
   - Assess availability, quality, and permissions.

6. Assess Timeline and Budget
   - Clarify the project timeline and any key milestones or deadlines.
   - Discuss budget constraints and billing preferences.

7. Document Constraints and Risks
   - Note regulatory, ethical, or operational constraints.
   - Identify potential obstacles that could affect scope (e.g., data gaps, resource limitations).

8. Prioritize Scope Elements
   - Rank issues and deliverables by importance and feasibility.
   - Make trade-offs explicit if resources are limited.

9. Summarize the Scope
   - Create a concise scope statement summarizing objectives, deliverables, timeline, budget, and constraints.
   - Validate the statement with the client and adjust as needed.

Outputs

This skill outputs a structured scope document that becomes the foundation for the proposal and project plan.

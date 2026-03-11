---
name: deliverable-planner
description: Plan and manage consulting deliverables, schedules, responsibilities, and review cycles.
owner: Vera / Consulting
tags: [consulting, project-management, deliverables]
triggers: ["deliverable plan", "plan deliverables", "schedule deliverables"]
inputs:
  - name: scope_document
    type: file
    required: true
outputs:
  - name: deliverable_plan
    type: document
examples:
  - prompt: |
      From this scope document: <paste scope>, produce a deliverable plan mapping outputs to tasks and timeline.
    expected: |
      A timeline with tasks, owners, milestones, review cycles, and buffer time.
guardrails: |
  If required resource availability or client approvals are unknown, flag the missing info and avoid fabricating estimates.
---

Purpose

Organize the outputs promised in the scope into a realistic schedule, assign responsibilities, and communicate deadlines to the client.

Workflow

1. List Deliverables
   - Review the scope and proposal to identify all promised outputs.

2. Break Down Tasks
   - Decompose each deliverable into tasks and estimate effort.

3. Assign Responsibilities
   - Allocate tasks to team members and note external inputs required.

4. Sequence and Schedule
   - Map tasks onto a timeline with milestones and dependencies.

5. Build in Review Cycles
   - Schedule internal and client review windows with buffers.

6. Communicate and Monitor
   - Share the plan with stakeholders and track progress; adjust as needed.

Outputs

Produces a deliverable plan aligning activities with client expectations and resource constraints.

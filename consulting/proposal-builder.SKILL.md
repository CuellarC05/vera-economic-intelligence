---
name: proposal-builder
description: Turn a scoped engagement into a formal client proposal with objectives, methodology, deliverables, timeline, and pricing.
owner: Vera / Consulting
tags: [consulting, proposals, client-facing]
triggers: ["build proposal", "draft proposal", "proposal template"]
inputs:
  - name: scope_document
    type: file
    required: true
outputs:
  - name: proposal_document
    type: document
examples:
  - prompt: |
      Create a client-ready proposal from this scope: <paste scope>. Include methodology and timeline.
    expected: |
      A structured proposal with objectives, methods, deliverables, phased plan, pricing, and terms.
guardrails: |
  If the scope is incomplete or assumptions are unclear, request clarification before finalizing the proposal.
---

Purpose

Convert an agreed scope into a polished proposal that sets expectations and reduces misunderstandings.

Workflow

1. Review Scope
2. Define Objectives and Success Metrics
3. Outline Methodology and Data Needs
4. Describe Deliverables and Revisions
5. Provide Project Plan and Timeline
6. Present Budget and Pricing
7. State Terms, Assumptions, and IP
8. Compile, Polish, and Review

Outputs

Produces a client-ready proposal document for review and approval.

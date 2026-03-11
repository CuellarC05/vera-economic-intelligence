---
name: <skill-name>
description: <one-line summary of the skill's purpose>
owner: <team or person responsible>
tags: [<comma-separated tags>]
triggers: [<short phrases or intents that should route to this skill>]
inputs:
  - name: <input-name>
    type: <string|file|url|other>
    required: true
outputs:
  - name: <output-name>
    type: <document|json|report|other>
examples:
  - prompt: |
      <example user prompt>
    expected: |
      <short description of expected output>
guardrails: |
  <short list of refusal or escalation conditions>
---

Purpose

Describe when to use this skill and what it produces.

Workflow

1. Step one
2. Step two

Notes

Add any implementation notes, required tools, or package dependencies here.

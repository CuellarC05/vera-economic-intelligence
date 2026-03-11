---
name: personal-knowledge-management
description: Organize and retrieve research notes, datasets, literature, and insights to build a personal knowledge system for economists and researchers.
owner: Vera / Data
tags: [knowledge, productivity, research]
triggers: ["organize notes", "manage knowledge", "tag literature"]
inputs:
  - name: goals_and_tools
    type: string
    required: true
outputs:
  - name: knowledge_system_design
    type: document
  - name: tagging_scheme
    type: document
  - name: retrieval_strategy
    type: document
examples:
  - prompt: |
      Help me set up a knowledge system for childcare research using Obsidian and Zotero.
    expected: |
      Suggested folder/taxonomy structure, tagging conventions, and workflows for capture and retrieval.
guardrails: |
  Respect privacy for sensitive materials and recommend anonymization or restricted storage where needed.
---

Purpose

Help researchers build a reproducible second brain for notes, data and code with clear capture, processing and retrieval workflows.

Workflow

1. Define objectives and tool choices.
2. Design taxonomy and tagging conventions.
3. Capture, process and store materials with versioning.
4. Implement retrieval strategies and maintenance schedules.

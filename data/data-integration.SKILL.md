---
name: data-integration
description: Assemble, harmonize, and document data from multiple sources to create reproducible datasets and regional indexes.
owner: Vera / Data
tags: [data, integration, indexes]
triggers: ["build dataset", "integrate data", "create an index", "regional indicators"]
inputs:
  - name: project_brief
    type: string
    required: true
outputs:
  - name: integrated_dataset
    type: file
  - name: constructed_index
    type: document
  - name: data_documentation
    type: document
examples:
  - prompt: |
      I need an integrated dataset and affordability index for childcare in Travis County, years 2015-2024.
    expected: |
      A plan listing sources, crosswalks, harmonization steps, and an index construction plan plus output files.
guardrails: |
  Do not fabricate data; flag restricted sources and recommend access or alternative public datasets.
---

Purpose

Guide building integrated datasets and indexes (e.g., childcare affordability), ensuring reproducibility and documented methods.

Workflow

1. Define objectives, geographic and temporal scope.
2. Identify and evaluate data sources, noting access and legal constraints.
3. Plan harmonization and crosswalks between geographies and variable definitions.
4. Clean, merge, and create derived variables with documented code.
5. Construct indexes with transparent formulas and validation checks.
6. Produce a codebook, metadata and shareable output files.

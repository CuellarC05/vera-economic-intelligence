
---
name: data-integration
description: Structured workflow for assembling, harmonizing and documenting economic data from multiple sources to create reproducible datasets and regional indexes. Useful when building indicators such as childcare affordability, AI exposure or regional economic performance.
category: data
trigger:
  - "build dataset"
  - "integrate data"
  - "combine datasets"
  - "create an index"
  - "regional indicators"
output:
  - integrated_dataset
  - constructed_index
  - data_documentation
success_criteria:
  - data sources are clearly identified and legally accessible
  - variables are harmonized across geographic units and time periods
  - indexes are constructed using transparent formulas
  - datasets and code are reproducible and documented
---

# Data Integration and Index Construction Workflow

This skill guides the user through building complex economic datasets and indexes.  It is particularly suited for regional economic research, such as creating a childcare affordability index, a regional AI adoption metric, or labor market dashboards for East Texas.

## Stage 1 — Define Objectives and Scope

Ask the user to specify:
- The research or policy question the dataset will support.
- The geographic and temporal scope (e.g. counties in East Texas, years 2010–2025).
- Key variables or indexes to produce (e.g. price index, participation rates).

Clarify whether the dataset will be public or restricted, and any ethical or legal considerations.

## Stage 2 — Identify and Evaluate Data Sources

Work with the user to list potential sources:
- Administrative data (e.g. NDCP, state childcare registries, workforce agency records).
- Survey data (e.g. American Community Survey, CPS).
- Private data (e.g. JobsEQ, job postings).
- Other research datasets or local studies.

Assess each source for coverage, reliability, frequency, and alignment with the desired variables.  Note any access requirements or limitations.

## Stage 3 — Harmonize and Crosswalk

Plan how to align different datasets:
- Determine geographic crosswalks (e.g. PUMA to county, ZIP code to metropolitan area).
- Standardize variable definitions (e.g. age groups, household income brackets).
- Adjust for inflation or currency differences if needed.
- Decide on the unit of analysis and how to handle missing data.

Prepare crosswalk tables and code to convert between geographies.

## Stage 4 — Data Cleaning and Integration

For each dataset:
- Import the data into a statistical environment (R, Python).
- Clean variable names, handle missing values and correct inconsistencies.
- Merge datasets using the crosswalks and common keys.
- Create derived variables and indicators.

Document each step to ensure reproducibility.

## Stage 5 — Index Construction

If constructing an index:
- Define the formula and rationale (e.g. childcare affordability = average price / median household income).
- Normalize component variables if necessary (z‑scores, min–max scaling).
- Choose weights based on theory or empirical considerations.
- Validate the index by checking distribution and comparing with known benchmarks.

## Stage 6 — Documentation and Sharing

Prepare comprehensive documentation including:
- A codebook explaining variables, units and sources.
- Metadata on data collection dates and methodologies.
- Notes on limitations and potential sources of bias.

If the dataset will be shared, provide data in accessible formats (CSV, Excel) along with analysis code (R scripts, Python notebooks).  Use version control or replication packages to enable others to reproduce the dataset.

## Conclusion

This workflow helps transform disparate data sources into integrated datasets and indexes that can support high‑quality economic research and policy analysis.  By following these steps, the user ensures transparency, replicability and usefulness of the data products.

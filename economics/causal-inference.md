
---
name: causal-inference
description: Structured workflow for designing and implementing causal inference analyses to estimate the impact of policies and interventions using observational or experimental data. Tailored for applied economic research such as evaluating childcare subsidies, labor market programs or AI adoption.
category: analysis
trigger:
  - "causal inference"
  - "policy evaluation"
  - "estimate impact"
  - "difference in differences"
  - "instrumental variables"
output:
  - causal_model_specification
  - estimated_effects
  - robustness_checks
success_criteria:
  - a credible identification strategy is articulated and justified
  - assumptions are clearly stated and tested when possible
  - results are robust to alternative specifications and checked for sensitivity
  - findings are interpreted carefully and linked to policy questions
---

# Causal Inference Workflow

This skill guides the user through a systematic process for estimating causal effects in applied economic research.  It draws on modern econometric methods to produce credible evidence from observational data.

## Stage 1 — Formulate the Causal Question

Ask the user:
- What is the treatment or intervention?  Examples: expansion of childcare subsidies, introduction of universal pre‑K, local AI adoption.
- What is the outcome of interest?  Examples: maternal labor supply, wage growth, productivity.
- What is the population and time period under study?
- What decision will the causal estimate inform?

Encourage the user to describe the theory or mechanism linking the treatment to the outcome.

## Stage 2 — Choose an Identification Strategy

Work with the user to select an appropriate design:
- **Randomized experiments** if feasible.
- **Difference‑in‑Differences** (DiD) for policy changes that affect some units but not others; consider staggered adoption and event study specifications.
- **Regression Discontinuity** when assignment is based on a threshold (e.g. income cut‑offs).
- **Instrumental Variables** when a valid instrument can be found to address endogeneity.
- **Synthetic Control** to construct a counterfactual for treated units.
- **Selection Models or Matching** to control for observed confounders.

Discuss the assumptions underlying each method (parallel trends, excludability, monotonicity) and how they may be tested or justified.

## Stage 3 — Data Preparation

Identify the data needed:
- Treatment indicator and timing.
- Outcome variables.
- Control variables and potential confounders (demographics, macro conditions).
- Instrumental variables or running variables where appropriate.

Prepare the data:
- Define the unit of analysis and time window.
- Merge datasets and construct variables.
- Visualize trends and check for pre‑treatment balance.

## Stage 4 — Estimation and Inference

Implement the chosen model:
- Use appropriate software (e.g. `fixest`, `did`, `rdrobust` in R; or `statsmodels` in Python).
- Estimate the average treatment effect and, if relevant, heterogeneous effects by subgroup.
- Include fixed effects and clustering as needed to account for multi‑level data.

Conduct diagnostic checks:
- Graphical checks (parallel trends plots, RD bandwidth choice).
- Placebo tests or falsification exercises.
- Sensitivity analyses to alternative specifications.

## Stage 5 — Interpretation and Communication

Interpret the estimates in substantive terms:
- Magnitude and direction of effects.
- Confidence intervals and statistical significance.
- Implications for policy decisions.

Discuss limitations:
- Potential violations of assumptions.
- Data quality issues or unobserved confounders.
- External validity (generalizability to other contexts).

## Stage 6 — Robustness and Reproducibility

Ensure that results are reproducible:
- Provide code, data and documentation.
- Report robustness checks and sensitivity analyses.
- If possible, replicate key findings with alternative methods or datasets.

## Conclusion

By following this workflow, researchers can produce credible causal estimates that inform policy debates and economic understanding.  The assistant can guide selection of methods, help prepare data and interpret results while ensuring transparent communication of assumptions and limitations.

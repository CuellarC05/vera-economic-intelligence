
---
name: machine-learning-for-economists
description: Structured workflow for applying machine learning techniques to economic data to uncover patterns, improve predictions and complement traditional econometric analysis. Designed for applied economists working with large datasets, regional indicators or unstructured text.
category: analysis
trigger:
  - "machine learning"
  - "predict"
  - "classification model"
  - "cluster analysis"
  - "text analysis"
output:
  - feature_engineering_plan
  - trained_models
  - model_diagnostics
success_criteria:
  - problem is framed appropriately for supervised or unsupervised learning
  - data is cleaned, prepared and split into training/validation/test sets
  - models are evaluated using suitable metrics and checked for overfitting
  - results are interpretable and useful for economic questions
---

# Machine Learning Workflow for Economists

This skill guides the use of machine learning (ML) to analyze economic data.  It complements econometric methods by enabling prediction, pattern recognition and analysis of large or unstructured datasets.

## Stage 1 — Define the ML Task and Economic Context

Ask the user:
- What is the objective?  Examples: predict county‑level employment growth, classify job postings by skill requirements, cluster neighborhoods by economic indicators.
- How does this relate to economic theory or policy?  Ensure that the ML output will inform a substantive economic question.
- What type of problem is it?  Regression, classification, clustering, dimensionality reduction or time‑series forecasting.

## Stage 2 — Data Preparation and Feature Engineering

### Data Collection
Identify relevant datasets (e.g. ACS, NDCP, job postings, consumer surveys).  Ensure the data are at the appropriate geographic and temporal resolution.

### Cleaning and Transformation
- Handle missing values and outliers.
- Standardize numerical variables and encode categorical variables.
- Split the data into training, validation and test sets.

### Feature Engineering
Create variables that capture economic information:
- Lagged values for time‑series forecasting.
- Ratios such as price‑to‑income for affordability measures.
- Text features from job descriptions using natural language processing (TF‑IDF, embeddings).
- Interaction terms or polynomial features if non‑linear relationships are expected.

## Stage 3 — Model Selection and Training

Choose algorithms appropriate to the task and data size:
- **Supervised learning:** linear regression, random forests, gradient boosting (XGBoost), support vector machines, neural networks.
- **Unsupervised learning:** k‑means clustering, hierarchical clustering, principal component analysis.
- **Text analysis:** naive Bayes, logistic regression, transformer‑based models.

Train models on the training set using cross‑validation to tune hyperparameters.  Evaluate using relevant metrics (MSE, R², accuracy, F1‑score, silhouette score).

## Stage 4 — Model Evaluation and Interpretation

### Diagnostics
- Plot predicted vs. actual values and residuals.
- Use cross‑validation scores to assess generalization.
- Check for overfitting using train vs. test performance.

### Interpretability
- Compute feature importance (e.g. Gini importance, SHAP values) to understand which variables drive predictions.
- Analyze model behavior across subgroups or geographic areas.
- Relate findings back to economic theory and policy relevance.

### Robustness
Test sensitivity to different features, algorithms or hyperparameters.  Consider simple models as benchmarks.

## Stage 5 — Deployment and Policy Use

If the model will be used in practice:
- Create dashboards or APIs for stakeholders to access predictions.
- Incorporate results into policy briefs or economic reports.
- Document model limitations, potential biases and data updates.

## Conclusion

Machine learning offers powerful tools for economists, but results must be interpreted carefully and integrated with economic reasoning.  This workflow helps ensure that ML analyses are rigorous, reproducible and aligned with substantive economic questions.

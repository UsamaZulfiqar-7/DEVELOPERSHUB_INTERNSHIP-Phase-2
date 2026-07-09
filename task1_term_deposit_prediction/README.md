# Task 1: Term Deposit Subscription Prediction (Bank Marketing)

## Objective
Predict whether a bank customer will subscribe to a term deposit as a result of a marketing campaign, and explain individual predictions using SHAP.

## Dataset
**Real Bank Marketing Dataset** (UCI Machine Learning Repository / Moro, Cortez & Rita, 2014) — 41,188 real records of a Portuguese bank's phone-call marketing campaigns, with 20 input features (demographics, campaign details, and macroeconomic indicators) plus the target `y`. Loaded from `data/bank-full.csv`.

Source: https://archive.ics.uci.edu/dataset/222/bank+marketing

## Approach
1. Load and explore the dataset (class balance, distributions, subscription rate by job)
2. Encode categorical features (Label Encoding) and scale numeric features
3. Train **Logistic Regression** and **Random Forest** classifiers (class-weighted for imbalance)
4. Evaluate with Confusion Matrix, F1-Score, and ROC Curve/AUC
5. Explain 5 individual predictions (and global feature importance) with **SHAP** `TreeExplainer` on a 500-row sample (for runtime reasons on the full 41k-row dataset)

## Results & Findings
- Random Forest outperforms Logistic Regression on F1-score and AUC, capturing non-linear feature interactions.
- **Call duration** and **previous campaign success (`poutcome`)** are the strongest predictors of subscription — consistent with the original UCI study's findings.
- Macroeconomic indicators (`euribor3m`, `nr.employed`, `emp.var.rate`) also carry meaningful predictive signal, since campaign success correlates with the broader economic cycle.
- SHAP explanations make the model's individual decisions transparent and auditable for the marketing team.
- **Recommendation:** prioritize longer, higher-engagement calls and re-target customers who previously converted.

## How to Run
```bash
pip install -r ../requirements.txt
jupyter notebook task1_term_deposit_prediction.ipynb
```

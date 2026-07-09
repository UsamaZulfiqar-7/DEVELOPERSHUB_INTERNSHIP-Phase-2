# Task 4: Loan Default Risk with Business Cost Optimization

## Objective
Predict the likelihood of a loan default and optimize the decision threshold based on cost-benefit analysis.

## Dataset
**Real German Credit Risk Dataset** (UCI Statlog German Credit Data, Hofmann 1994) — 1,000 real loan applicants labeled `good`/`bad` risk (300 bad / 700 good, a realistic ~30% default rate). Loaded from `data/german_credit_data.csv`.

> **Note on dataset choice:** the assignment references the Kaggle **Home Credit Default Risk** dataset, but that file is ~166MB and requires Kaggle authentication to download, which wasn't accessible in this environment. The German Credit Risk dataset is the standard real-world substitute for the same problem type (binary loan-default classification with cost-sensitive decisioning) — the exact same modeling and cost-optimization pipeline applies unchanged to `application_train.csv` if you have Kaggle access; only the feature list would need updating for that dataset's schema.

## Approach
1. Clean and preprocess the dataset (fill genuinely-missing account fields with `'none'`, encode categoricals, scale numerics)
2. Train **Logistic Regression** and **CatBoost** classifiers
3. Define business costs: false negative (missed default) vs. false positive (rejected good customer)
4. Sweep decision thresholds to find the one minimizing **total business cost**
5. Compare confusion matrices and classification reports at default (0.50) vs. optimal threshold

## Results & Findings
- **Checking account status**, **Credit amount**, and **Duration** are the strongest real-world predictors of default — consistent with standard credit underwriting practice.
- CatBoost outperforms Logistic Regression on AUC by capturing non-linear feature interactions.
- Moving from the naive 0.50 threshold to the cost-optimized threshold meaningfully reduces total business cost by catching more true defaulters.
- **Recommendation:** deploy with the cost-optimized threshold and re-tune periodically as the false-negative/false-positive cost ratio changes.

## How to Run
```bash
pip install -r ../requirements.txt
jupyter notebook task4_loan_default_risk.ipynb
```

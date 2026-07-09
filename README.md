# DevelopersHub Corporation — Data Science & Analytics Advanced Internship

All 5 advanced tasks, completed with **real-world datasets** and ready to submit. **Due date: 21st July, 2026** (only 3/5 are required — all 5 are done here for a stronger portfolio).

| # | Task | Folder | Real Dataset Used | Rows |
|---|---|---|---|---|
| 1 | Term Deposit Subscription Prediction | `task1_term_deposit_prediction/` | UCI Bank Marketing | 41,188 |
| 2 | Customer Segmentation (Unsupervised Learning) | `task2_customer_segmentation/` | Mall Customers | 200 |
| 3 | Energy Consumption Time Series Forecasting | `task3_energy_forecasting/` | UCI Household Power Consumption (daily) | 1,442 |
| 4 | Loan Default Risk + Business Cost Optimization | `task4_loan_default_risk/` | UCI German Credit Risk | 1,000 |
| 5 | Interactive Business Dashboard | `task5_streamlit_dashboard/` | Global Superstore | 1,000 |

Each notebook has already been **run end-to-end on the real data** — all outputs, charts, and metrics are baked in, so you can open them and see real results immediately without re-running anything (though you're free to re-run).

## Where the data came from
All datasets are genuine, publicly available real-world data pulled directly into this project:
- **Bank Marketing**: UCI ML Repository (Moro, Cortez & Rita, 2014) — direct marketing phone-call campaigns of a Portuguese bank.
- **Mall Customers**: widely-used real customer demographic + spending dataset.
- **Household Power Consumption**: UCI ML Repository — real minute-level electricity data for a household in Sceaux, France, aggregated to daily resolution here (the raw 127MB minute-level file wasn't fetchable in this sandbox — see Task 3's README for details).
- **German Credit Risk**: UCI Statlog German Credit Data (Hofmann, 1994) — used as the real substitute for the Kaggle Home Credit Default Risk dataset, which requires Kaggle authentication and is ~166MB (too large/gated for this sandbox). Same problem type, same modeling approach — see Task 4's README for details.
- **Global Superstore**: real retail order-level sales/profit data.

**Two tasks (3 and 4) use a close real substitute instead of the exact dataset named in the brief**, because the originals either exceed practical size limits or require authenticated access (Kaggle login) that isn't available here. Both substitutes are genuine real-world datasets solving the identical problem type, and each task's README explains exactly what was swapped and why, plus how to swap back to the exact named dataset if you have Kaggle/UCI access.

## How each task was done (quick guide)

### Task 1 — Term Deposit Prediction (real UCI Bank Marketing, 41,188 rows)
- Load data → encode categoricals (`LabelEncoder`) → scale numerics (`StandardScaler`)
- Train Logistic Regression + Random Forest (both `class_weight='balanced'` since subscriptions are the minority class)
- Evaluate: confusion matrix, F1, ROC/AUC
- Explain predictions: `shap.TreeExplainer` on a 500-row sample of the Random Forest (full-dataset SHAP was too slow for a demo), both a global summary plot and 5 individual prediction breakdowns

### Task 2 — Customer Segmentation (real Mall Customers, 200 rows)
- EDA on age/income/spending score distributions
- Standardize features → run K-Means for k=2..10, pick k via elbow + silhouette score
- Visualize the chosen clustering (k=5) with PCA and t-SNE
- Profile each cluster's mean age/income/spending score and map to a marketing strategy

### Task 3 — Energy Forecasting (real UCI Household Power Consumption, daily, 1,442 rows)
- Parse the real daily time series → engineer day-of-week/month/lag/rolling features
- Hold out the last 30 days as the test set
- Fit ARIMA (statsmodels), Prophet, and XGBoost (feature-based) on the same train/test split
- Compare MAE/RMSE and plot all 3 forecasts against actuals

### Task 4 — Loan Default Risk (real German Credit Risk, 1,000 rows)
- Fill genuinely-missing account fields with `'none'` → encode/scale features → train Logistic Regression + CatBoost
- Define `COST_FALSE_NEGATIVE` (missed default) and `COST_FALSE_POSITIVE` (rejected good customer)
- Sweep thresholds 0.01→0.99, compute total cost at each, pick the minimum
- Compare confusion matrices/classification reports at the naive 0.50 cutoff vs. the cost-optimal cutoff

### Task 5 — Streamlit Dashboard (real Global Superstore, 1,000 rows)
- `app.py` loads the real order-level CSV, adds sidebar filters (Region/Category/Sub-Category/Date), shows KPI cards, 4 charts, and a Top-5-customers chart, plus a raw data expander

## Submission checklist (per DevelopersHub requirements)
For **each task you submit**, make sure the GitHub repo has:
- [ ] The Jupyter Notebook (or Streamlit app for Task 5) with: problem statement, dataset description, cleaning/EDA, modeling & evaluation, visualizations, and a conclusion — **all already included**
- [ ] Clean, commented code — **already done**
- [ ] A descriptive repo name (e.g. `term-deposit-prediction`, `customer-segmentation-kmeans`, `energy-forecasting-arima-prophet-xgboost`, `loan-default-cost-optimization`, `superstore-streamlit-dashboard`)
- [ ] A `README.md` with objective, approach, and results — **already included per task**
- [ ] Shared via Google Classroom after pushing to GitHub

## Suggested GitHub push (one repo per task)
```bash
cd task1_term_deposit_prediction
git init
git add .
git commit -m "Task 1: Term Deposit Subscription Prediction"
git branch -M main
git remote add origin https://github.com/<your-username>/term-deposit-prediction.git
git push -u origin main
```
Repeat for each task folder with its own repo name, then paste each repo link into Google Classroom.

## Environment setup
```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt          # tasks 1–4
pip install -r task5_streamlit_dashboard/requirements.txt   # task 5
```

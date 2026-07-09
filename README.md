## How Each Task Was Done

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

## Submission Checklist

Per DevelopersHub requirements, for **each task you submit** make sure the GitHub repo has:
- [x] The Jupyter Notebook (or Streamlit app for Task 5) with: problem statement, dataset description, cleaning/EDA, modeling & evaluation, visualizations, and a conclusion
- [x] Clean, commented code
- [ ] A descriptive repo name (e.g. `term-deposit-prediction`, `customer-segmentation-kmeans`, `energy-forecasting-arima-prophet-xgboost`, `loan-default-cost-optimization`, `superstore-streamlit-dashboard`)
- [x] A `README.md` with objective, approach, and results
- [ ] Shared via Google Classroom after pushing to GitHub

## GitHub Push Guide (one repo per task)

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

> 💡 **Tip:** if you'd rather keep everything in a single monorepo instead of 5 separate repos, just push this entire `DevelopersHub_Advanced/` folder as one repository and link it once in Google Classroom — check with your internship supervisor which submission format they expect.

## Environment Setup

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt                              # tasks 1–4
pip install -r task5_streamlit_dashboard/requirements.txt     # task 5
```

## Author

**Usama**
BSCS Graduate — University of Lahore
Software Engineer · Frontend Developer · Data Analyst

- 🌐 GitHub: https://github.com/UsamaZulfiqar-7
- 📧 Email: usamazulfiqar173@gmail.com

## License

This project is licensed under the [MIT License](LICENSE) — free to use, modify, and share with attribution.

---

<div align="center">
⭐ If this project helped you, consider giving it a star on GitHub!
</div>

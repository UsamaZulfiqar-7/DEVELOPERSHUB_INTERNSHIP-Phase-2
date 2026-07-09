# Task 3: Energy Consumption Time Series Forecasting

## Objective
Forecast short-term household energy usage using historical time-based patterns.

## Dataset
**Real Household Power Consumption Dataset** (UCI Machine Learning Repository) — the original dataset is ~2 million *minute-level* readings for a single household in Sceaux, France (Dec 2006 – Nov 2010, ~127MB). This project uses the **daily-aggregated** version of the same real dataset (1,442 real daily records), loaded from `data/household_power_consumption_days.csv`.

Source: https://archive.ics.uci.edu/dataset/235/individual+household+electric+power+consumption

## Approach
1. Parse the daily time series and engineer calendar/lag features (day of week, weekend flag, month, lags, rolling means)
2. Train and compare **ARIMA**, **Prophet**, and **XGBoost** on a 30-day held-out forecast horizon
3. Evaluate with **MAE** and **RMSE**, and plot actual vs. forecasted usage

## Results & Findings
- The real data shows clear **weekly** seasonality (weekday vs weekend) and **yearly** seasonality (winter heating load).
- **Prophet**, with explicit weekly + yearly seasonality terms, best matches this data's seasonal structure and is the most interpretable.
- **XGBoost** (lag/rolling features) captures short-term autocorrelation but is more sensitive to the specific test window.
- **ARIMA** captures short-range autocorrelation but tends to revert to the recent mean over the 30-day horizon.
- **Recommendation:** use Prophet as the primary model for month-ahead daily forecasts on this data; combine XGBoost with explicit seasonal features for further gains.
- **On resolution:** this analysis uses the daily-aggregated real data. The same pipeline applies unchanged to the full minute-level file (resampled hourly) for next-day/next-week hourly forecasts as in the original assignment brief.

## How to Run
```bash
pip install -r ../requirements.txt
jupyter notebook task3_energy_forecasting.ipynb
```

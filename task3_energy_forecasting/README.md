# Task 3 — Energy Consumption Time Series Forecasting

## Objective
Forecast short-term (24-hour) household energy usage from historical time-based patterns,
and compare classical and machine-learning forecasting methods.

## Dataset
**Individual Household Electric Power Consumption** (UCI) — minute-level readings from a
home near Paris over ~4 years (2,075,259 rows, ~127 MB).

> **Data note.** The full UCI file is too large to host on GitHub, and the UCI server is
> blocked in some environments. The notebook therefore **tries the real download first and
> falls back to a realistic synthetic hourly series** (same daily/weekly/yearly seasonality,
> trend, noise and missing values) so it always runs end-to-end. The executed outputs in
> this repo used the synthetic fallback. To reproduce with real data, run the notebook in
> Google Colab or locally where the UCI URL is reachable — no other change is needed.

## Approach
1. **Parse & resample** — combine date/time, handle `?` as missing, resample to hourly means.
2. **Feature engineering** — hour of day, day of week, weekend flag, month, plus lag and
   rolling-mean features for the ML model.
3. **Models compared** — **ARIMA** (SARIMAX with a 24-hour season), **Prophet**, and
   **XGBoost** (lag + calendar features).
4. **Evaluation** — **MAE** and **RMSE** on the last 24 hours, plus an actual-vs-forecast plot.

## Results (this run — synthetic fallback)
| Model | MAE | RMSE |
|-------|:---:|:----:|
| **Prophet** | 0.123 | **0.153** |
| XGBoost | 0.128 | 0.168 |
| ARIMA | 0.266 | 0.301 |

Prophet and XGBoost clearly outperform the ARIMA baseline on this seasonal data.
(Exact numbers depend on the data source used.)

## Key Findings
- Energy use has a strong daily rhythm (morning + evening peaks) and a weekday/weekend split.
- Lag features (especially the 24-hour and weekly lags) dominate the XGBoost importance.
- Gradient boosting and Prophet are both strong, fast choices for short-term forecasting;
  ARIMA is a reasonable classical baseline.

## Files
- `energy_forecasting.ipynb` — full notebook (resample → features → ARIMA/Prophet/XGBoost → comparison)

## How to run
```bash
pip install -r ../requirements.txt
jupyter notebook energy_forecasting.ipynb
```

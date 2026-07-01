# Task 4 — Loan Default Risk with Business Cost Optimization

## Objective
Predict the probability of loan default and **optimize the decision threshold** using a
cost-benefit analysis, since a missed default costs far more than a wrongly rejected
good customer.

## Dataset
**Home Credit Default Risk** (Kaggle) — `application_train.csv` has 307,511 loans and an
imbalanced binary `TARGET` (~8% default).

> **Data note.** The real dataset is ~166 MB across several Kaggle-gated files and cannot
> be downloaded without authentication. This notebook builds a **synthetic dataset using the
> real Home Credit schema and column names** (`EXT_SOURCE_1/2/3`, `AMT_CREDIT`, `DAYS_BIRTH`,
> `CREDIT_INCOME_RATIO`, …) with a realistic ~7–8% default rate and genuine missing-value
> patterns, so every required step runs exactly as on the real data. Section 2 of the
> notebook shows the one-line change to load the real Kaggle CSV instead.

## Approach
1. **Clean & preprocess** — fixed the `DAYS_EMPLOYED` anomaly (365243), converted day counts
   to years, engineered leverage ratios, imputed missing values, one-hot encoded categoricals.
2. **Models** — **Logistic Regression** (balanced) and **CatBoost**, compared by ROC-AUC.
3. **Business cost** — set `COST_FN = 10`, `COST_FP = 1` (a default is ~10× a lost customer).
4. **Threshold optimization** — swept thresholds 0.01–0.99 to find the one that minimises
   total business cost, and compared it to the naive 0.5 cut-off.
5. **Feature importance** — CatBoost importances.

## Results (this run)
| Model | ROC-AUC |
|-------|:-------:|
| Logistic Regression | 0.754 |
| **CatBoost** | **0.759** |

| Threshold | Total cost | False Neg | False Pos |
|-----------|:----------:|:---------:|:---------:|
| 0.50 (default) | 9,052 | 904 | 12 |
| **0.08 (optimal)** | **6,254** | 321 | 3,044 |

Tuning the threshold cut total business cost by **~31%** by catching far more defaulters.

## Key Findings
- **External credit scores** and **leverage ratios** are the strongest default predictors.
- **Threshold tuning matters more than model choice for the bottom line** — because a default
  costs ~10× a lost customer, the optimal threshold sits well below 0.5.
- The cost ratio is a business input; re-run with the lender's real numbers to re-optimize.

## Files
- `loan_default_risk.ipynb` — full notebook (clean → models → cost optimization → importance)

## How to run
```bash
pip install -r ../requirements.txt
jupyter notebook loan_default_risk.ipynb
```

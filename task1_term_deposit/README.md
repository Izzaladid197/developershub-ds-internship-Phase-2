# Task 1 — Term Deposit Subscription Prediction (Bank Marketing)

## Objective
Predict whether a bank customer will subscribe to a **term deposit** as a result of a
phone marketing campaign, so the bank can target the customers most likely to convert.

## Dataset
Bank Marketing dataset (UCI Machine Learning Repository) — the `bank-additional-full`
file with **41,188 records and 20 input features**. Loaded directly from a public
GitHub mirror inside the notebook, so no manual download is needed.

## Approach
1. **EDA** — inspected the class balance (only ~11% subscribe), numeric distributions,
   and the strong seasonal effect of contact month.
2. **Preprocessing** — dropped the `duration` column to avoid target leakage (it is only
   known after a call), one-hot encoded all categorical features, and mapped the target to 0/1.
3. **Modelling** — trained **Logistic Regression** and **Random Forest**, both with
   `class_weight='balanced'` to handle the class imbalance.
4. **Evaluation** — Confusion Matrix, F1-score, and ROC curve / AUC.
5. **Explainable AI** — used **SHAP** (TreeExplainer) for global feature importance and a
   detailed breakdown of 5 individual customer predictions, including a waterfall plot.

## Results
| Model | Accuracy | F1 (subscribe) | ROC-AUC |
|-------|:--------:|:--------------:|:-------:|
| Logistic Regression | 0.84 | 0.47 | 0.805 |
| Random Forest | 0.87 | 0.52 | **0.814** |

Random Forest was the stronger model on both AUC and the F1 of the rare "yes" class.

## Key Findings
- Economic indicators (`euribor3m`, `nr.employed`), the outcome of any previous campaign
  (`poutcome`), the number of contacts (`campaign`), and the contact month are the most
  influential drivers of a subscription.
- Handling class imbalance is essential — otherwise the model just predicts "no" for everyone.
- Excluding `duration` keeps the model honest: results reflect what is knowable *before* a call.

## Files
- `term_deposit_prediction.ipynb` — full notebook (EDA → preprocessing → models → SHAP → conclusion)

## How to run
```bash
pip install -r ../requirements.txt
jupyter notebook term_deposit_prediction.ipynb
```

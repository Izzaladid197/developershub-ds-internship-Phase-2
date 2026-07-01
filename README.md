# DevelopersHub — Data Science & Analytics Advanced Internship (Phase 2)

Advanced task set for the DevelopersHub Corporation Data Science internship. This repository
contains **all five advanced tasks** (the requirement is at least three), each as a
self-contained project with a Jupyter notebook, a per-task README, and reproducible results.

Every notebook loads its data directly from a public source and runs top-to-bottom, so you
can open any of them in Jupyter or Google Colab without downloading anything manually.

## Tasks

| # | Task | Type | Key tools | Headline result |
|---|------|------|-----------|-----------------|
| 1 | [Term Deposit Prediction](task1_term_deposit/) | Classification + XAI | scikit-learn, SHAP | Random Forest ROC-AUC **0.814** |
| 2 | [Customer Segmentation](task2_customer_segmentation/) | Clustering | K-Means, PCA, t-SNE | 5 clear segments + strategies |
| 3 | [Energy Forecasting](task3_energy_forecasting/) | Time series | ARIMA, Prophet, XGBoost | Prophet best (RMSE **0.15**) |
| 4 | [Loan Default Risk](task4_loan_default/) | Classification + cost | CatBoost, LogReg | ~**31%** business-cost reduction |
| 5 | [Superstore Dashboard](task5_streamlit_dashboard/) | BI dashboard | Streamlit, Plotly | Interactive KPI dashboard |

## Data notes (please read)
- **Tasks 1, 2, 5** use the **real** datasets (Bank Marketing, Mall Customers, Global
  Superstore), loaded from public GitHub mirrors.
- **Task 3 (Energy):** the real UCI household-power file is ~127 MB and can't be hosted on
  GitHub. The notebook **tries the real download first and falls back to a realistic
  synthetic hourly series** so it always runs. Run it in Colab/locally to use the real file.
- **Task 4 (Loan Default):** the real Home Credit dataset is ~166 MB and Kaggle-gated. The
  notebook builds a **synthetic dataset using the real Home Credit schema** so every step
  runs; it includes the one-line change to load the real Kaggle CSV.

## Repository structure
```
.
├── task1_term_deposit/            term_deposit_prediction.ipynb + README
├── task2_customer_segmentation/   customer_segmentation.ipynb + README
├── task3_energy_forecasting/      energy_forecasting.ipynb + README
├── task4_loan_default/            loan_default_risk.ipynb + README
├── task5_streamlit_dashboard/     app.py + superstore_eda.ipynb + README
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup
```bash
pip install -r requirements.txt
```
Then open any notebook with `jupyter notebook`, or launch the dashboard with
`streamlit run task5_streamlit_dashboard/app.py`.

## Author
Izzal — Data Science & Analytics Intern, DevelopersHub Corporation.

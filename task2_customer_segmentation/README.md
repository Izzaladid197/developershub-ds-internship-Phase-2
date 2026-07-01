# Task 2 — Customer Segmentation Using Unsupervised Learning

## Objective
Cluster mall customers by their spending habits and propose a tailored marketing
strategy for each segment.

## Dataset
Mall Customers dataset — **200 customers** with Gender, Age, Annual Income (k$), and a
Spending Score (1–100). Loaded directly from a public GitHub mirror inside the notebook.

## Approach
1. **EDA** — distributions of age, income, and spending; income-vs-spending scatter by gender.
2. **Feature scaling** — standardised Income and Spending so both weigh equally.
3. **Choosing k** — used the **Elbow method** and **Silhouette score**; both point to **k = 5**.
4. **K-Means clustering** — fit with 5 clusters and plotted the segments with centroids.
5. **Dimensionality reduction** — visualised the clusters with **PCA** and **t-SNE**.
6. **Strategy** — profiled each segment and mapped it to a concrete marketing action.

## Results
Five clear segments emerged (confirmed by silhouette score and both PCA and t-SNE):

| Archetype | Income | Spending | Strategy |
|-----------|:------:|:--------:|----------|
| Premium / VIP | High | High | Loyalty tiers, early access, concierge — retain & reward |
| Careful high-earners | High | Low | Premium value offers; convert to higher spend |
| Standard | Medium | Medium | Seasonal promos and bundles |
| Young spenders | Low | High | Social-media campaigns, installments, gamified rewards |
| Budget-conscious | Low | Low | Coupons, discounts, essentials |

## Key Findings
- Income and Spending Score are the most informative variables for segmentation.
- The mall should concentrate retention spend on the VIP group, try to convert careful
  high-earners, and use low-cost digital campaigns for young spenders.

## Files
- `customer_segmentation.ipynb` — full notebook (EDA → k selection → K-Means → PCA/t-SNE → strategy)

## How to run
```bash
pip install -r ../requirements.txt
jupyter notebook customer_segmentation.ipynb
```

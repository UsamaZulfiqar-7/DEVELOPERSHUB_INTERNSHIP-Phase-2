# Task 2: Customer Segmentation Using Unsupervised Learning

## Objective
Cluster customers based on spending habits and propose marketing strategies tailored to each segment.

## Dataset
**Real Mall Customers Dataset** — 200 real customer records (`CustomerID`, `Gender`, `Age`, `Annual Income (k$)`, `Spending Score (1-100)`). Loaded from `data/Mall_Customers.csv`.

## Approach
1. Exploratory Data Analysis (distributions, income vs spending scatter)
2. Determine optimal cluster count via Elbow Method and Silhouette Analysis
3. Apply **K-Means** clustering (k=5)
4. Visualize clusters with **PCA** and **t-SNE**
5. Profile each cluster and propose a marketing strategy

## Results & Findings
- Five natural segments emerge, separated mainly along **Annual Income** and **Spending Score**.
- The high-income / high-spending segment is the most valuable — prioritize VIP retention programs.
- The high-income / low-spending segment is an untapped opportunity for value-driven (non-discount) campaigns.
- Both PCA and t-SNE projections confirm well-separated clusters.

## How to Run
```bash
pip install -r ../requirements.txt
jupyter notebook task2_customer_segmentation.ipynb
```

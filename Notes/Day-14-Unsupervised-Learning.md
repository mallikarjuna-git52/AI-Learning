# Day 14 – Unsupervised Learning

## 1. Introduction
Unsupervised Learning is a Machine Learning technique that discovers hidden patterns and structures in unlabeled data.

## 2. Supervised vs Unsupervised Learning
- Supervised Learning uses labelled data.
- Unsupervised Learning uses unlabelled data.
- Supervised Learning predicts known outcomes.
- Unsupervised Learning discovers hidden patterns.

## 3. Types of Unsupervised Learning

### Clustering
Groups similar data points.
- K-Means
- Hierarchical Clustering
- DBSCAN

### Association
Discovers relationships between items.
- Apriori
- Market Basket Analysis

### Dimensionality Reduction
Reduces the number of features while preserving important information.
- PCA (Principal Component Analysis)

## 4. K-Means Clustering
K-Means divides data into a predefined number of clusters.

Important parameters:
- n_clusters: Number of clusters.
- random_state: Controls randomness.
- n_init: Number of initializations.

## 5. Practical Implementation
Created Python/unsupervised_learning.py.

Implemented:
- Customer segmentation.
- K-Means clustering.
- Cluster prediction.
- Cluster centers.

## 6. Feature Scaling

Used StandardScaler from Scikit-learn.

Important methods:
- fit_transform(): Calculates scaling parameters and transforms data.
- inverse_transform(): Converts scaled values back to original units.

Feature scaling prevents features with larger numerical ranges from dominating distance calculations.

## 7. Practical Results
Dataset: 9 customers.

Number of clusters: 3.

Customer groups:
- Cluster 1: Younger customers with lower income.
- Cluster 2: Middle-aged customers with medium income.
- Cluster 3: Older customers with higher income.

Note: Cluster numbers are arbitrary identifiers.

## 8. Algorithms Learned

| Algorithm | Purpose |
|---|---|
| K-Means | Clustering |
| DBSCAN | Density-based clustering |
| Hierarchical Clustering | Hierarchical grouping |
| Apriori | Association |
| PCA | Dimensionality Reduction |

## 9. Key Takeaways
- Unsupervised Learning works with unlabeled data.
- Clustering discovers similar groups.
- Association discovers relationships.
- PCA reduces dimensionality.
- K-Means requires a predefined cluster count.
- Feature scaling is important for distance-based algorithms.

## 10. Files Created
- Python/unsupervised_learning.py
- Notes/Day-14-Unsupervised-Learning.md

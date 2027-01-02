import numpy as np
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Sample customer data
X = np.array([
    [20, 20000],
    [22, 22000],
    [25, 25000],
    [35, 50000],
    [38, 55000],
    [40, 60000],
    [50, 80000],
    [55, 85000],
    [60, 90000]
])

# Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create K-Means model
model = KMeans(n_clusters=3, random_state=42, n_init=10)

# Train model
model.fit(X_scaled)

# Predict clusters
clusters = model.predict(X_scaled)

print("Customer Data and Clusters:")

for customer, cluster in zip(X, clusters):
    print(f"Customer: {customer}, Cluster: {cluster}")

print("\nScaled Cluster Centers:")
print(model.cluster_centers_)

# Convert centers back to original scale
original_centers = scaler.inverse_transform(model.cluster_centers_)

print("\nOriginal Cluster Centers:")
print(original_centers)

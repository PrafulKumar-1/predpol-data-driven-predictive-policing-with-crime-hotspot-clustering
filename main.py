import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.datasets import make_blobs

# Generate synthetic crime data
np.random.seed(42)
n_samples = 300
crime_data = make_blobs(n_samples=n_samples, centers=5, cluster_std=1.0, random_state=42)
crime_df = pd.DataFrame(crime_data[0], columns=['latitude', 'longitude'])
crime_df['crime_rate'] = np.random.randint(1, 10, size=n_samples) # Simulate crime rate

# Data preprocessing: Standardize features
scaler = StandardScaler()
scaled_features = scaler.fit_transform(crime_df[['latitude', 'longitude', 'crime_rate']])

# Determine optimal number of clusters using the Elbow Method
inertia = []
range_values = range(1, 11)
for i in range_values:
    kmeans = KMeans(n_clusters=i, random_state=42, n_init=10)
    kmeans.fit(scaled_features)
    inertia.append(kmeans.inertia_)

# Plot the Elbow Method graph
plt.figure(figsize=(8, 6))
plt.plot(range_values, inertia, marker='o')
plt.title('Elbow Method for Optimal k')
plt.xlabel('Number of Clusters (k)')
plt.ylabel('Inertia')
plt.show()

# Apply K-Means clustering
n_clusters = 3  # Choose the optimal number of clusters from the Elbow Method
kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
crime_df['cluster'] = kmeans.fit_predict(scaled_features)

# Visualize the clusters
plt.figure(figsize=(10, 8))
sns.scatterplot(x='latitude', y='longitude', hue='cluster', data=crime_df, palette='viridis', s=50)
plt.title('Crime Hotspot Clusters')
plt.xlabel('Latitude')
plt.ylabel('Longitude')
plt.show()

# Analyze cluster characteristics (e.g., average crime rate per cluster)
cluster_summary = crime_df.groupby('cluster')['crime_rate'].mean().reset_index()
print("\nCluster Summary (Average Crime Rate):")
print(cluster_summary)

# Identify the cluster with the highest average crime rate
highest_crime_cluster = cluster_summary.loc[cluster_summary['crime_rate'].idxmax()]
print("\nCluster with Highest Average Crime Rate:")
print(highest_crime_cluster)
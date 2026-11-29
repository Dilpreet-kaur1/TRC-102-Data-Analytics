
# Day 20 - Unsupervised Learning and Clustering

## Topics Covered

### 1. Introduction to Unsupervised Learning

Unsupervised Learning is a type of Machine Learning in which a model learns patterns and structures from data without using labelled output.

In this technique, the dataset does not contain predefined target labels. The algorithm identifies hidden patterns, similarities, and relationships automatically.

**Example:**

A shopping company has customer information such as:
- Age.
- Income.
- Shopping frequency.
- Total spending.

An unsupervised learning algorithm can group customers according to similar shopping behaviour without being given customer group labels in advance.

### 2. Characteristics of Unsupervised Learning

1. Uses unlabelled datasets.
2. Does not require predefined output labels.
3. Identifies hidden patterns in data.
4. Groups similar observations together.
5. Helps discover relationships and structures.
6. Commonly used for clustering and dimensionality reduction.

### 3. Difference Between Supervised and Unsupervised Learning

| Supervised Learning | Unsupervised Learning |
|---|---|
| Uses labelled data. | Uses unlabelled data. |
| Target variable is available. | Target variable is not provided. |
| Learns from known input-output examples. | Discovers patterns from data. |
| Used for classification and regression. | Used for clustering and dimensionality reduction. |
| Example: Spam detection. | Example: Customer segmentation. |
| Algorithms: Linear Regression, Decision Tree, SVM. | Algorithms: K-Means, DBSCAN, Hierarchical Clustering. |

### 4. Types of Unsupervised Learning

The main types of Unsupervised Learning are:

**A. Clustering**

Clustering is a technique used to divide data points into groups based on their similarities.

Data points within the same cluster are more similar to each other than to data points in other clusters.

Example:
- Grouping customers based on purchasing behaviour.
- Grouping news articles by topic.
- Grouping similar products.

**B. Dimensionality Reduction**

Dimensionality Reduction is a technique used to reduce the number of features in a dataset while preserving important information.

It helps:
- Reduce data complexity.
- Improve visualization.
- Reduce computational requirements.
- Remove redundant features.

Example:
Using Principal Component Analysis (PCA) to reduce a dataset containing many features into two principal components for visualization.

**C. Association Rule Learning**

Association Rule Learning identifies relationships between items in large datasets.

Example:

Customers who purchase bread may also purchase butter.

It is commonly used in market basket analysis.

### 5. Introduction to Clustering

Clustering is an unsupervised learning technique that groups similar data points together.

The objective is to:
- Maximize similarity within a cluster.
- Minimize similarity between different clusters.

**Example:**

A shopping mall wants to divide customers into groups based on their annual income and spending score.

Possible groups:
1. High-income, high-spending customers.
2. High-income, low-spending customers.
3. Low-income, high-spending customers.
4. Low-income, low-spending customers.

This process is known as Customer Segmentation.

### 6. Types of Clustering Algorithms

Important clustering algorithms include:

**A. K-Means Clustering**

K-Means divides data into K predefined clusters based on the distance between data points and cluster centroids.

**B. Hierarchical Clustering**

Hierarchical Clustering creates a hierarchy of clusters by repeatedly merging or splitting groups.

**C. DBSCAN**

DBSCAN stands for Density-Based Spatial Clustering of Applications with Noise.

It groups closely packed data points and identifies isolated points as noise or outliers.

### 7. K-Means Clustering

K-Means is one of the most commonly used unsupervised learning algorithms.

It divides a dataset into K clusters, where K represents the number of clusters selected before training.

**Important Terms:**

- K: Number of clusters.
- Centroid: Centre point of a cluster.
- Cluster: Group of similar data points.
- Inertia: Sum of squared distances between data points and their assigned centroids.

**Working of K-Means:**

1. Select the number of clusters K.
2. Initialize K centroids.
3. Assign each data point to its nearest centroid.
4. Calculate new centroids using the mean of assigned points.
5. Repeat the assignment and centroid update steps.
6. Stop when the centroids or assignments become stable.

### 8. Mathematical Formula of K-Means

K-Means minimizes the Within-Cluster Sum of Squares (WCSS).

Formula:

WCSS = Σ Σ ||xi - μj||²

Where:
- xi = Data point.
- μj = Centroid of cluster j.
- K = Number of clusters.

The algorithm tries to minimize the total squared distance between data points and their assigned cluster centroids.

### 9. Hierarchical Clustering

Hierarchical Clustering is an unsupervised learning algorithm that creates a tree-like structure of clusters.

It is useful when the number of clusters is not known in advance.

**Types of Hierarchical Clustering:**

**A. Agglomerative Clustering**

- Also known as Bottom-Up Clustering.
- Initially, every data point is treated as a separate cluster.
- The closest clusters are repeatedly merged.
- The process continues until the desired number of clusters is obtained.

**B. Divisive Clustering**

- Also known as Top-Down Clustering.
- Initially, all data points belong to one cluster.
- The cluster is repeatedly divided into smaller clusters.

### 10. Dendrogram

A Dendrogram is a tree-like diagram used to represent the merging or splitting process in Hierarchical Clustering.

It helps determine an appropriate number of clusters.

**Important Points:**
- Each leaf represents an individual data point.
- Branches show how clusters are combined.
- The height of a merge represents the distance at which clusters are joined.
- Cutting the dendrogram at a selected height produces clusters.

### 11. DBSCAN Clustering

DBSCAN stands for Density-Based Spatial Clustering of Applications with Noise.

It groups data points based on their density and identifies points that do not belong to dense regions as noise.

**Important Parameters:**

1. Epsilon (eps):
   - Maximum distance between two points to be considered neighbours.

2. MinPts:
   - Minimum number of points required in an epsilon neighbourhood to form a dense region.

**Types of Points:**

- Core Point: A point having at least MinPts points in its neighbourhood, including itself.
- Border Point: A point that is within the neighbourhood of a core point but does not itself have enough neighbours to be a core point.
- Noise Point: A point that is neither a core point nor density-reachable from a core point.

### 12. Difference Between K-Means, Hierarchical Clustering and DBSCAN

| K-Means | Hierarchical | DBSCAN |
|---|---|---|
| Requires K in advance. | Does not require K initially. | Does not require K. |
| Uses centroids. | Uses merging or splitting. | Uses density. |
| Sensitive to outliers. | Can be affected by noise and distance choices. | Can identify noise points. |
| Works well for compact clusters. | Shows cluster hierarchy. | Can identify irregularly shaped clusters. |
| Suitable for large datasets with efficient implementations. | Can be computationally expensive on large datasets. | Performance depends on density and parameter choices. |

### 13. Implementing K-Means Clustering using Python

In this practical, I used the K-Means algorithm to divide customer-like data into three clusters.

**Python Code:**

```python
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Create sample dataset
X = np.array([
    [20, 20000],
    [22, 22000],
    [25, 25000],
    [35, 60000],
    [38, 65000],
    [40, 70000],
    [50, 90000],
    [55, 95000],
    [60, 100000]
])

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Create K-Means model
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train the model
model.fit(X_scaled)

# Get cluster labels
labels = model.labels_

print("Cluster Labels:")
print(labels)

# Visualize clusters
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels,
    s=100
)

plt.xlabel("Age")
plt.ylabel("Annual Income")
plt.title("Customer Segmentation using K-Means")
plt.show()
```

**Explanation:**

- `StandardScaler()` scales the input features.
- `KMeans()` creates the clustering model.
- `n_clusters=3` specifies three clusters.
- `fit()` trains the model and identifies clusters.
- `labels_` returns the assigned cluster for each data point.
- `plt.scatter()` displays the clusters graphically.

### 14. Implementing Hierarchical Clustering using Python

**Python Code:**

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import AgglomerativeClustering
from scipy.cluster.hierarchy import dendrogram, linkage

# Create sample dataset
X = np.array([
    [1, 2],
    [2, 3],
    [3, 3],
    [8, 8],
    [9, 8],
    [8, 9]
])

# Perform hierarchical clustering
model = AgglomerativeClustering(
    n_clusters=2,
    linkage="ward"
)

labels = model.fit_predict(X)

print("Cluster Labels:")
print(labels)

# Create dendrogram
linked = linkage(X, method="ward")

dendrogram(linked)

plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()
```

**Explanation:**

- `AgglomerativeClustering()` creates the clustering model.
- `n_clusters=2` specifies two final clusters.
- `fit_predict()` performs clustering and returns labels.
- `linkage()` calculates the hierarchical merging structure.
- `dendrogram()` displays the cluster hierarchy.

### 15. Implementing DBSCAN using Python

**Python Code:**

```python
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler

# Create sample dataset
X = np.array([
    [1, 2],
    [2, 2],
    [2, 3],
    [8, 8],
    [8, 9],
    [9, 8],
    [20, 20]
])

# Scale the data
X_scaled = StandardScaler().fit_transform(X)

# Create DBSCAN model
model = DBSCAN(
    eps=0.8,
    min_samples=2
)

# Perform clustering
labels = model.fit_predict(X_scaled)

print("Cluster Labels:")
print(labels)

# Visualize clusters
plt.scatter(
    X[:, 0],
    X[:, 1],
    c=labels,
    s=100
)

plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("DBSCAN Clustering")
plt.show()
```

**Explanation:**

- `DBSCAN()` creates the density-based clustering model.
- `eps=0.8` specifies the neighbourhood distance in scaled feature space.
- `min_samples=2` specifies the minimum number of points required for a core point.
- `fit_predict()` identifies clusters and noise points.
- A label of `-1` indicates a noise point.

### 16. Applications of Unsupervised Learning

1. Customer Segmentation:
   - Dividing customers based on their behaviour.

2. Market Basket Analysis:
   - Identifying products frequently purchased together.

3. Anomaly Detection:
   - Identifying unusual activities or transactions.

4. Image Segmentation:
   - Dividing images into meaningful regions.

5. Document Clustering:
   - Grouping similar documents and articles.

6. Recommendation Systems:
   - Finding similarities between users or products.

## Practical Work

1. Studied the concept of Unsupervised Machine Learning.
2. Understood the difference between supervised and unsupervised learning.
3. Learned different types of unsupervised learning.
4. Studied the concept of clustering.
5. Learned K-Means Clustering and its working.
6. Understood centroids, inertia, and WCSS.
7. Studied Hierarchical Clustering.
8. Learned Agglomerative and Divisive Clustering.
9. Understood Dendrograms.
10. Studied DBSCAN and its parameters.
11. Implemented K-Means using Python.
12. Implemented Hierarchical Clustering using Python.
13. Implemented DBSCAN using Python.
14. Visualized clustering results using Matplotlib.

## Key Learnings

- Understood the concept of Unsupervised Learning.
- Learned how algorithms identify hidden patterns.
- Understood the difference between labelled and unlabelled data.
- Learned different clustering techniques.
- Understood how K-Means assigns data points to clusters.
- Learned how Hierarchical Clustering creates a tree-like structure.
- Understood how DBSCAN identifies dense regions and noise.
- Practiced implementing clustering algorithms using Scikit-learn.
- Learned how to visualize clusters using Matplotlib.

## Challenges Faced

- Understanding the difference between supervised and unsupervised learning.
- Selecting the correct number of clusters in K-Means.
- Understanding the role of centroids.
- Interpreting dendrograms.
- Understanding the eps and min_samples parameters in DBSCAN.
- Visualizing clustering results.
- Understanding how different clustering algorithms work.

## Conclusion

Day 20 helped me understand Unsupervised Machine Learning and its important clustering techniques.

I learned how K-Means groups data using centroids, how Hierarchical Clustering creates a hierarchy of clusters, and how DBSCAN identifies dense regions and noise points.

I also implemented all three clustering algorithms using Python and Scikit-learn and visualized their results using Matplotlib.

These techniques are useful in customer segmentation, anomaly detection, market analysis, and discovering hidden patterns in datasets.

## Next Day Goals

- Study K-Means Clustering in greater detail.
- Understand the Elbow Method.
- Learn how to select the optimal number of clusters.
- Study Silhouette Score.
- Perform customer segmentation using K-Means.
- Analyze and visualize clustering results.

---

**Training Diary: Day 20**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

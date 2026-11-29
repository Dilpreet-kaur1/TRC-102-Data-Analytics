
# Day 21 - K-Means Clustering, Elbow Method and Silhouette Score

## Topics Covered

### 1. Introduction to K-Means Clustering

K-Means is an unsupervised Machine Learning algorithm used to divide a dataset into K different clusters.

It groups similar data points together based on their distance from the cluster centroid.

The main objective of K-Means is to:
- Group similar data points.
- Separate dissimilar data points.
- Minimize the distance between data points and their assigned centroids.

**Example:**

A shopping company wants to divide customers into groups based on:
- Annual income.
- Spending score.
- Age.
- Shopping frequency.

K-Means can identify different customer groups automatically.

### 2. Important Terms in K-Means

**A. K (Number of Clusters)**

K represents the number of groups into which the dataset will be divided.

Example:
- K = 2 means two clusters.
- K = 3 means three clusters.
- K = 5 means five clusters.

**B. Centroid**

A centroid is the central point of a cluster. It represents the mean position of all data points assigned to that cluster.

**C. Inertia**

Inertia measures the sum of squared distances between each data point and its assigned cluster centroid.

Lower inertia generally indicates more compact clusters.

**D. Cluster**

A cluster is a group of data points having similar characteristics.

### 3. Working of K-Means Clustering

K-Means follows these steps:

1. Select the number of clusters K.
2. Initialize K centroids.
3. Calculate the distance between each data point and every centroid.
4. Assign each data point to its nearest centroid.
5. Calculate new centroids by taking the mean of assigned points.
6. Repeat the assignment and centroid calculation steps.
7. Stop when the centroids or cluster assignments become stable.

**Working Diagram:**

```text
       Input Dataset
             |
             v
      Select Number K
             |
             v
     Initialize Centroids
             |
             v
    Calculate Distances
             |
             v
     Assign Data Points
             |
             v
     Update Centroids
             |
             v
     Centroids Stable?
          /       \
        No         Yes
        |           |
        +-----------+
                    |
                    v
             Final Clusters
```

### 4. Mathematical Formula of K-Means

K-Means minimizes the Within-Cluster Sum of Squares (WCSS).

Formula:

WCSS = Σ(j=1 to K) Σ(xi ∈ Cj) ||xi - μj||²

Where:

- K = Number of clusters.
- Cj = Cluster j.
- xi = Data point.
- μj = Centroid of cluster j.
- ||xi - μj||² = Squared Euclidean distance.

The algorithm tries to minimize the total squared distance between data points and their assigned centroids.

### 5. Distance Calculation in K-Means

K-Means commonly uses Euclidean Distance to calculate the distance between two points.

Formula:

d = √[(x2 - x1)² + (y2 - y1)²]

**Example:**

Consider two points:

A = (2, 3)

B = (5, 7)

Distance:

d = √[(5 - 2)² + (7 - 3)²]

d = √[9 + 16]

d = √25

d = 5

Therefore, the distance between the two points is 5 units.

### 6. Centroid Initialization

The initial centroids affect how K-Means forms clusters.

Two common initialization approaches are:

**A. Random Initialization**

- Randomly selects initial centroids.
- Different initial positions can produce different results.

**B. K-Means++ Initialization**

- Selects initial centroids more carefully.
- Encourages centroids to be spread apart.
- Often improves convergence and clustering results.

In Scikit-learn, K-Means uses K-Means++ initialization by default.

### 7. Elbow Method

The Elbow Method is used to find a suitable number of clusters (K) in K-Means.

It works by calculating the inertia for different values of K.

**Working:**

1. Select a range of K values, such as 1 to 10.
2. Train a K-Means model for each K.
3. Calculate inertia for every model.
4. Plot K against inertia.
5. Identify the point where the decrease in inertia starts slowing down significantly.

This point resembles an elbow and is considered a possible suitable K value.

**Important Point:**

As K increases, inertia generally decreases because more clusters allow data points to be closer to their centroids.

However, selecting too many clusters can make the model unnecessarily complex.

### 8. Implementing the Elbow Method using Python

**Python Code:**

```python
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler

# Generate sample data
X, y = make_blobs(
    n_samples=200,
    centers=4,
    random_state=42
)

# Scale the data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Store inertia values
inertia_values = []

# Test different K values
for k in range(1, 11):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    model.fit(X_scaled)

    inertia_values.append(model.inertia_)

# Plot Elbow Graph
plt.plot(
    range(1, 11),
    inertia_values,
    marker='o'
)

plt.xlabel("Number of Clusters (K)")
plt.ylabel("Inertia")
plt.title("Elbow Method")
plt.xticks(range(1, 11))
plt.show()
```

**Explanation:**

- `make_blobs()` generates sample clustering data.
- `StandardScaler()` standardizes the features.
- `range(1, 11)` tests K values from 1 to 10.
- `KMeans()` creates the clustering model.
- `inertia_` returns the model's inertia.
- `plt.plot()` displays the Elbow graph.

### 9. Silhouette Score

Silhouette Score is an evaluation metric used to measure how well data points fit into their assigned clusters.

It considers:
- How close a data point is to other points in its own cluster.
- How far it is from points in the nearest neighbouring cluster.

The Silhouette Score ranges from -1 to +1.

**Interpretation:**

| Score | Meaning |
|---|---|
| Close to +1 | Data points are well clustered. |
| Around 0 | Clusters overlap or points lie near cluster boundaries. |
| Close to -1 | Data points may be assigned to the wrong clusters. |

A higher Silhouette Score generally indicates better-separated and more cohesive clusters.

### 10. Mathematical Formula of Silhouette Score

Silhouette Coefficient:

S = (b - a) / max(a, b)

Where:

- a = Average distance between a data point and other points in its own cluster.
- b = Lowest average distance between the data point and points in another cluster.

The score measures how appropriately a data point belongs to its assigned cluster.

### 11. Implementing Silhouette Score using Python

**Python Code:**

```python
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

# Generate sample dataset
X, y = make_blobs(
    n_samples=200,
    centers=4,
    random_state=42
)

# Scale dataset
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply K-Means
model = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=10
)

labels = model.fit_predict(X_scaled)

# Calculate Silhouette Score
score = silhouette_score(
    X_scaled,
    labels
)

print("Silhouette Score:", score)
```

**Explanation:**

- `silhouette_score()` calculates the average Silhouette Score.
- `labels` contains the cluster assigned to each data point.
- A higher score generally indicates better clustering quality.

### 12. Selecting the Optimal Number of Clusters

Both the Elbow Method and Silhouette Score help select the number of clusters.

| Elbow Method | Silhouette Score |
|---|---|
| Uses inertia. | Uses cluster separation and cohesion. |
| Looks for the elbow point. | Looks for a higher score. |
| Measures within-cluster squared distances. | Measures how well points fit their clusters. |
| Helps identify a suitable K. | Helps compare clustering quality for different K values. |

**Important:**

Neither method guarantees the perfect number of clusters. The final choice should also consider the dataset, business objective, and usefulness of the resulting groups.

### 13. Customer Segmentation using K-Means

Customer Segmentation is the process of dividing customers into different groups based on similar characteristics and purchasing behaviour.

**Example Customer Groups:**

1. High-value Customers:
   - High spending.
   - Frequent purchases.

2. Low-value Customers:
   - Low spending.
   - Infrequent purchases.

3. Potential Customers:
   - Moderate spending.
   - Opportunities for increased engagement.

4. Inactive Customers:
   - Low recent activity.
   - May require re-engagement.

**Applications:**
- Personalized marketing.
- Customer retention.
- Product recommendations.
- Targeted advertising.
- Business decision-making.

### 14. Practical Implementation: Customer Segmentation

In this practical, I used sample customer data containing age, annual income, and spending score.

**Python Code:**

```python
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Create customer dataset
data = {
    "Age": [20, 22, 25, 35, 38, 40, 50, 55, 60, 28],
    "Income": [20000, 22000, 25000, 60000, 65000,
               70000, 90000, 95000, 100000, 30000],
    "Spending": [80, 85, 75, 50, 55, 45, 30, 25, 20, 90]
}

df = pd.DataFrame(data)

# Select features
X = df[["Age", "Income", "Spending"]]

# Standardize features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Apply K-Means
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

df["Cluster"] = model.fit_predict(X_scaled)

# Display results
print(df)

# Visualize clusters
plt.scatter(
    df["Income"],
    df["Spending"],
    c=df["Cluster"],
    s=100
)

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segmentation using K-Means")
plt.show()
```

**Explanation:**

- `pd.DataFrame()` creates the customer dataset.
- `StandardScaler()` standardizes the features.
- `KMeans()` creates three customer clusters.
- `fit_predict()` trains the model and assigns cluster labels.
- `df["Cluster"]` stores the assigned cluster for each customer.
- `plt.scatter()` visualizes customer groups.

**Note:** Cluster numbers are arbitrary labels. Cluster 0 is not automatically better or worse than Cluster 1.

## Practical Work

1. Studied the K-Means Clustering algorithm in detail.
2. Understood the concept of clusters and centroids.
3. Learned Euclidean Distance calculation.
4. Studied the K-Means objective function and WCSS.
5. Understood centroid initialization and K-Means++.
6. Learned the Elbow Method.
7. Implemented the Elbow Method using Python.
8. Studied Silhouette Score and its interpretation.
9. Implemented Silhouette Score using Scikit-learn.
10. Compared the Elbow Method and Silhouette Score.
11. Performed customer segmentation using K-Means.
12. Visualized customer clusters using Matplotlib.

## Key Learnings

- Understood how K-Means divides data into clusters.
- Learned the importance of choosing an appropriate K value.
- Understood centroid initialization.
- Learned how Euclidean Distance is calculated.
- Understood the role of inertia and WCSS.
- Learned how the Elbow Method identifies a suitable K.
- Understood Silhouette Score for evaluating clustering quality.
- Practiced customer segmentation using Python.
- Learned the importance of feature scaling in distance-based algorithms.

## Challenges Faced

- Understanding how centroids are updated.
- Calculating Euclidean Distance manually.
- Selecting the optimal number of clusters.
- Interpreting the Elbow graph.
- Understanding positive and negative Silhouette Scores.
- Scaling customer data before clustering.
- Interpreting cluster labels and visualizations.

## Conclusion

Day 21 helped me understand K-Means Clustering in detail. I learned how the algorithm forms clusters using centroids and minimizes within-cluster distances.

I also studied the Elbow Method and Silhouette Score to evaluate clustering quality and select a suitable number of clusters.

Finally, I implemented K-Means using Python and performed customer segmentation based on customer characteristics.

These concepts are useful in customer analysis, market segmentation, and identifying hidden patterns in business data.

## Next Day Goals

- Understand the complete Machine Learning model training process.
- Learn training and testing datasets in detail.
- Study overfitting and underfitting.
- Understand cross-validation.
- Learn how to improve model performance.
- Practice training and testing Machine Learning models.

---

**Training Diary: Day 21**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

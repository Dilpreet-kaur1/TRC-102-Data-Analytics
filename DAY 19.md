
# Day 19 - Decision Trees and Random Forest

## Topics Covered

### 1. Introduction to Decision Trees

A Decision Tree is a supervised Machine Learning algorithm used for both classification and regression problems.

It works by dividing data into smaller groups based on conditions or rules. The final prediction is made at the leaf node.

**Example:**

A Decision Tree can predict whether a student will pass or fail based on:
- Study hours.
- Attendance.
- Previous marks.

### 2. Structure of a Decision Tree

A Decision Tree consists of the following components:

1. Root Node:
   - The first and main node of the tree.
   - Represents the complete dataset.

2. Decision Node:
   - A node where data is divided based on a condition.

3. Branch:
   - Represents the outcome of a decision or condition.

4. Leaf Node:
   - The final output or prediction of the model.

**Example Diagram:**

```text
              Study Hours
                   |
             More than 3?
               /       \
             Yes        No
              |          |
          Attendance   Fail
              |
         Above 75%?
          /      \
        Yes       No
         |         |
       Pass       Fail
```

### 3. Working of Decision Trees

A Decision Tree follows these steps:

1. Start with the complete training dataset.
2. Select the best feature for splitting.
3. Divide the dataset into smaller groups.
4. Repeat the splitting process for each group.
5. Continue until a stopping condition is reached.
6. Generate the final prediction using the leaf node.

The algorithm selects splits that make the resulting groups as pure as possible.

### 4. Splitting Criteria in Decision Trees

Decision Trees use different criteria to select the best feature for splitting.

#### A. Entropy

Entropy measures the impurity or uncertainty in a dataset.

Formula:

Entropy(S) = -Σ pi log2(pi)

Where:
- S = Dataset.
- pi = Probability of a particular class.

**Interpretation:**
- Entropy = 0 means the dataset is completely pure.
- Higher entropy indicates greater uncertainty.

#### B. Information Gain

Information Gain measures the reduction in entropy after splitting a dataset.

Formula:

Information Gain = Entropy(Parent) - Weighted Entropy(Children)

The feature with the highest Information Gain is generally selected for splitting.

#### C. Gini Index

Gini Index measures the impurity of a dataset.

Formula:

Gini = 1 - Σ(pi)²

**Interpretation:**
- Gini = 0 means the node is completely pure.
- Lower Gini indicates better purity.

### 5. Types of Decision Trees

**A. Classification Tree**

Used to predict categorical values.

Examples:
- Pass or Fail.
- Spam or Not Spam.
- Disease Positive or Negative.

**B. Regression Tree**

Used to predict continuous numerical values.

Examples:
- House price prediction.
- Salary prediction.
- Sales prediction.

### 6. Advantages of Decision Trees

1. Easy to understand and interpret.
2. Can handle numerical and categorical features with suitable preprocessing.
3. Requires relatively little feature scaling.
4. Can be used for classification and regression.
5. Captures nonlinear relationships.

### 7. Limitations of Decision Trees

1. Can easily overfit the training data.
2. Small changes in data can produce a different tree.
3. Deep trees can become difficult to interpret.
4. A single tree may have lower predictive performance than ensemble methods.

### 8. Introduction to Random Forest

Random Forest is a supervised Machine Learning algorithm that uses multiple Decision Trees to make predictions.

It is an ensemble learning technique.

Instead of relying on one Decision Tree, Random Forest combines the predictions of several trees to improve accuracy and reduce overfitting.

**Example:**

Suppose five Decision Trees predict whether a customer will purchase a product.

| Tree | Prediction |
|---|---|
| Tree 1 | Yes |
| Tree 2 | Yes |
| Tree 3 | No |
| Tree 4 | Yes |
| Tree 5 | No |

Final prediction = Yes

The majority voting method selects the final class.

For regression, Random Forest generally averages the predictions of its trees.

### 9. Working of Random Forest

Random Forest follows these steps:

1. Select random samples from the original training dataset using bootstrap sampling.
2. Build multiple Decision Trees using these samples.
3. At each split, consider a random subset of features.
4. Allow each tree to make its prediction.
5. Combine predictions from all trees.
6. Generate the final output.

**For Classification:**
- Uses majority voting.

**For Regression:**
- Uses the average of predictions.

### 10. Important Concepts of Random Forest

**A. Bootstrap Sampling**

Bootstrap sampling means creating multiple training datasets by randomly selecting observations from the original dataset with replacement.

**B. Feature Randomness**

Each tree considers a random subset of features at each split instead of considering every feature.

**C. Ensemble Learning**

Ensemble learning combines multiple models to produce a stronger prediction.

**D. Majority Voting**

The class predicted by the largest number of trees becomes the final prediction in classification.

### 11. Advantages of Random Forest

1. Reduces overfitting compared with many individual Decision Trees.
2. Provides good prediction performance on many datasets.
3. Handles nonlinear relationships.
4. Can be used for classification and regression.
5. Provides feature importance estimates.
6. Works with many input features.

### 12. Limitations of Random Forest

1. Requires more memory than a single Decision Tree.
2. Training can take longer when many trees are used.
3. Less interpretable than a single Decision Tree.
4. Large forests may require more computational resources.

### 13. Difference Between Decision Tree and Random Forest

| Decision Tree | Random Forest |
|---|---|
| Uses a single tree. | Uses multiple trees. |
| Easier to interpret. | More difficult to interpret. |
| Can overfit easily. | Usually reduces overfitting. |
| Generally faster to train. | Can require more training time. |
| Uses splitting criteria such as Gini and Entropy. | Combines multiple Decision Tree predictions. |
| Uses one tree for prediction. | Uses voting or averaging. |

### 14. Implementing Decision Tree using Python

In this practical, I used the Iris dataset to classify flower species using a Decision Tree Classifier.

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Create Decision Tree model
model = DecisionTreeClassifier(
    criterion="gini",
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
print("Accuracy:", accuracy_score(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))
```

**Explanation:**
- `load_iris()` loads the Iris dataset.
- `DecisionTreeClassifier()` creates a classification model.
- `criterion="gini"` selects Gini impurity for splitting.
- `fit()` trains the model.
- `predict()` predicts flower classes.
- `accuracy_score()` calculates classification accuracy.

### 15. Implementing Random Forest using Python

In this practical, I used the same Iris dataset to classify flower species using Random Forest.

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
print("Accuracy:", accuracy_score(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Display feature importance
print("Feature Importance:")
print(model.feature_importances_)
```

**Explanation:**
- `RandomForestClassifier()` creates the Random Forest model.
- `n_estimators=100` creates 100 Decision Trees.
- `fit()` trains all trees.
- `predict()` combines the predictions of the trees.
- `accuracy_score()` measures classification accuracy.
- `feature_importances_` displays the estimated importance of each feature.

### 16. Applications of Decision Trees and Random Forest

**Decision Tree Applications:**
- Medical diagnosis.
- Loan approval.
- Student performance prediction.
- Customer classification.
- Fraud detection.

**Random Forest Applications:**
- Disease prediction.
- Customer behaviour analysis.
- Credit risk assessment.
- Spam detection.
- Sales prediction.
- Fraud detection.

## Practical Work

1. Studied the concept of Decision Trees.
2. Learned the structure of a Decision Tree.
3. Understood root nodes, decision nodes, branches, and leaf nodes.
4. Studied Entropy, Information Gain, and Gini Index.
5. Learned classification and regression trees.
6. Studied the concept of Random Forest.
7. Understood bootstrap sampling and feature randomness.
8. Learned majority voting and averaging.
9. Implemented Decision Tree Classification using Python.
10. Implemented Random Forest Classification using Python.
11. Compared the performance and working of both algorithms.

## Key Learnings

- Understood how Decision Trees make predictions.
- Learned different splitting criteria.
- Understood the role of Entropy and Gini Index.
- Learned how Random Forest combines multiple Decision Trees.
- Understood the concept of ensemble learning.
- Practiced classification using Scikit-learn.
- Learned how to calculate model accuracy and confusion matrix.
- Understood the advantages and limitations of both algorithms.

## Challenges Faced

- Understanding the structure of Decision Trees.
- Understanding Entropy and Information Gain formulas.
- Differentiating between Gini Index and Entropy.
- Understanding bootstrap sampling.
- Understanding how multiple trees combine predictions.
- Implementing both algorithms using Scikit-learn.

## Conclusion

Day 19 helped me understand two important Machine Learning algorithms: Decision Trees and Random Forest.

I learned how Decision Trees divide data using different splitting criteria and how Random Forest combines multiple Decision Trees to improve prediction performance.

I also implemented both algorithms using Python and Scikit-learn with the Iris dataset. This practical helped me understand classification models and ensemble learning techniques.

## Next Day Goals

- Understand Unsupervised Machine Learning.
- Learn clustering techniques.
- Study K-Means, Hierarchical Clustering, and DBSCAN.
- Understand the difference between supervised and unsupervised learning.
- Explore real-world applications of clustering.

---

**Training Diary: Day 19**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed


# Day 23 - Machine Learning Model Evaluation Metrics

## Topics Covered

### 1. Introduction to Model Evaluation

Model Evaluation is the process of measuring how well a Machine Learning model performs on unseen data.

It helps determine whether a model is making accurate predictions and whether it is suitable for a particular problem.

**Importance of Model Evaluation:**

1. Measures model performance.
2. Helps compare different algorithms.
3. Identifies prediction errors.
4. Helps detect overfitting and underfitting.
5. Helps select the best-performing model.
6. Improves the reliability of predictions.

There are different evaluation metrics for classification and regression problems.

### 2. Types of Evaluation Metrics

**A. Classification Metrics**

Used when the model predicts categories or classes.

Important metrics:
- Accuracy.
- Precision.
- Recall.
- F1-Score.
- Confusion Matrix.

**B. Regression Metrics**

Used when the model predicts continuous numerical values.

Important metrics:
- Mean Absolute Error (MAE).
- Mean Squared Error (MSE).
- Root Mean Squared Error (RMSE).
- R² Score.

### 3. Confusion Matrix

A Confusion Matrix is a table used to evaluate the performance of a classification model.

It compares actual class labels with predicted class labels.

For binary classification, it contains four important values:

**A. True Positive (TP)**

The model correctly predicts the positive class.

Example: A patient has a disease, and the model predicts positive.

**B. True Negative (TN)**

The model correctly predicts the negative class.

Example: A patient does not have a disease, and the model predicts negative.

**C. False Positive (FP)**

The model predicts positive, but the actual class is negative.

Example: A healthy patient is incorrectly classified as having a disease.

**D. False Negative (FN)**

The model predicts negative, but the actual class is positive.

Example: A patient has a disease, but the model predicts negative.

**Confusion Matrix Diagram:**

```text
                   Predicted
                 Positive  Negative
Actual Positive     TP        FN

Actual Negative     FP        TN
```

### 4. Accuracy

Accuracy measures the percentage of total predictions that are correct.

**Formula:**

Accuracy = (TP + TN) / (TP + TN + FP + FN)

**Example:**

Suppose a model makes 100 predictions:

- TP = 40
- TN = 50
- FP = 5
- FN = 5

Accuracy:

= (40 + 50) / (40 + 50 + 5 + 5)

= 90 / 100

= 0.90

Accuracy = 90%

**Advantages:**
- Easy to understand.
- Simple to calculate.
- Useful when classes are reasonably balanced and error costs are similar.

**Limitation:**
Accuracy can be misleading when the dataset is highly imbalanced.

### 5. Precision

Precision measures how many observations predicted as positive are actually positive.

**Formula:**

Precision = TP / (TP + FP)

**Example:**

TP = 40

FP = 10

Precision:

= 40 / (40 + 10)

= 40 / 50

= 0.80

Precision = 80%

**Applications:**
- Spam detection.
- Fraud detection.
- Situations where false positive predictions are costly.

### 6. Recall

Recall measures how many actual positive observations are correctly identified by the model.

It is also known as Sensitivity or True Positive Rate.

**Formula:**

Recall = TP / (TP + FN)

**Example:**

TP = 40

FN = 10

Recall:

= 40 / (40 + 10)

= 40 / 50

= 0.80

Recall = 80%

**Applications:**
- Disease detection.
- Fraud detection.
- Security threat detection.

Recall is especially important when missing a positive case is costly.

### 7. F1-Score

F1-Score is the harmonic mean of Precision and Recall.

It balances both metrics into a single score.

**Formula:**

F1-Score = 2 × (Precision × Recall) / (Precision + Recall)

**Example:**

Precision = 0.80

Recall = 0.80

F1-Score:

= 2 × (0.80 × 0.80) / (0.80 + 0.80)

= 0.80

F1-Score = 80%

**Advantages:**
- Balances precision and recall.
- Useful for imbalanced datasets.
- Helps compare classification models.

### 8. Difference Between Accuracy, Precision, Recall and F1-Score

| Metric | Meaning |
|---|---|
| Accuracy | Measures overall correct predictions. |
| Precision | Measures correctness among predicted positives. |
| Recall | Measures how many actual positives are identified. |
| F1-Score | Balances precision and recall. |

### 9. Implementing Classification Metrics using Python

In this practical, I used a classification model to calculate Accuracy, Precision, Recall, and F1-Score.

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# Create model
model = DecisionTreeClassifier(random_state=42)

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))

print("Precision:", precision_score(
    y_test, y_pred, average="weighted"
))

print("Recall:", recall_score(
    y_test, y_pred, average="weighted"
))

print("F1 Score:", f1_score(
    y_test, y_pred, average="weighted"
))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("Classification Report:")
print(classification_report(y_test, y_pred))
```

**Explanation:**

- `accuracy_score()` calculates overall accuracy.
- `precision_score()` calculates precision.
- `recall_score()` calculates recall.
- `f1_score()` calculates F1-Score.
- `average="weighted"` calculates class-wise metrics and combines them using class support as weights.
- `confusion_matrix()` displays actual and predicted class counts.
- `classification_report()` displays a detailed evaluation report.

### 10. Mean Absolute Error (MAE)

Mean Absolute Error is a regression evaluation metric that calculates the average absolute difference between actual and predicted values.

**Formula:**

MAE = (1/n) Σ |yi - ŷi|

Where:

- n = Number of observations.
- yi = Actual value.
- ŷi = Predicted value.

**Example:**

Actual Values = [10, 20, 30]

Predicted Values = [12, 18, 32]

Absolute Errors:

[2, 2, 2]

MAE:

= (2 + 2 + 2) / 3

= 2

**Interpretation:**

The model's predictions differ from actual values by an average absolute amount of 2 units.

### 11. Mean Squared Error (MSE)

Mean Squared Error calculates the average of squared differences between actual and predicted values.

**Formula:**

MSE = (1/n) Σ (yi - ŷi)²

**Example:**

Actual Values = [10, 20, 30]

Predicted Values = [12, 18, 32]

Squared Errors:

[4, 4, 4]

MSE:

= (4 + 4 + 4) / 3

= 4

**Important Point:**

MSE gives more weight to larger errors because the errors are squared.

### 12. Root Mean Squared Error (RMSE)

RMSE is the square root of Mean Squared Error.

**Formula:**

RMSE = √MSE

**Example:**

MSE = 4

RMSE = √4

RMSE = 2

**Advantages:**
- Easy to interpret in the same units as the target variable.
- Penalizes large prediction errors more strongly than MAE.

### 13. R² Score (Coefficient of Determination)

R² Score measures how much variation in the target variable is explained by a regression model compared with predicting the mean of the target.

**Formula:**

R² = 1 - (SSres / SStot)

Where:

- SSres = Sum of Squared Residuals.
- SStot = Total Sum of Squares.

**Interpretation:**

- R² = 1: Perfect predictions.
- R² = 0: No improvement over predicting the mean on the evaluated data.
- R² < 0: The model performs worse than predicting the mean.

A higher R² generally indicates a better fit, but it should not be used alone to evaluate a model.

### 14. Implementing Regression Metrics using Python

In this practical, I used Linear Regression to predict numerical values and evaluated the model using MAE, MSE, RMSE, and R² Score.

**Python Code:**

```python
from sklearn.datasets import make_regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np

# Generate sample dataset
X, y = make_regression(
    n_samples=100,
    n_features=2,
    noise=10,
    random_state=42
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Evaluation metrics
mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("MAE:", mae)
print("MSE:", mse)
print("RMSE:", rmse)
print("R2 Score:", r2)
```

**Explanation:**

- `make_regression()` generates sample regression data.
- `LinearRegression()` creates the regression model.
- `fit()` trains the model.
- `predict()` generates predictions.
- `mean_absolute_error()` calculates MAE.
- `mean_squared_error()` calculates MSE.
- `np.sqrt()` calculates RMSE.
- `r2_score()` calculates the R² Score.

### 15. Difference Between MAE, MSE, RMSE and R² Score

| Metric | Purpose | Better Result |
|---|---|---|
| MAE | Average absolute error. | Lower |
| MSE | Average squared error. | Lower |
| RMSE | Square root of average squared error. | Lower |
| R² Score | Measures explained variation. | Generally higher |

### 16. Choosing the Correct Evaluation Metric

Different problems require different evaluation metrics.

**For Classification:**

- Accuracy: When classes are reasonably balanced and error costs are similar.
- Precision: When false positives are costly.
- Recall: When false negatives are costly.
- F1-Score: When balancing precision and recall is important.

**For Regression:**

- MAE: When an easy-to-interpret average error is required.
- MSE: When larger errors should receive stronger penalties.
- RMSE: When error should be expressed in the target's original units.
- R² Score: When measuring explained variation is useful.

### 17. Real-World Applications

**Classification Metrics:**
1. Medical diagnosis.
2. Email spam detection.
3. Fraud detection.
4. Customer churn prediction.
5. Loan approval systems.

**Regression Metrics:**
1. House price prediction.
2. Car price prediction.
3. Sales forecasting.
4. Salary prediction.
5. Temperature prediction.

## Practical Work

1. Studied the concept of Machine Learning model evaluation.
2. Learned classification and regression evaluation metrics.
3. Understood the Confusion Matrix.
4. Studied True Positive, True Negative, False Positive, and False Negative.
5. Learned Accuracy, Precision, Recall, and F1-Score.
6. Implemented classification evaluation metrics using Python.
7. Studied Mean Absolute Error.
8. Learned Mean Squared Error.
9. Understood Root Mean Squared Error.
10. Studied R² Score.
11. Implemented regression evaluation metrics using Python.
12. Compared different evaluation metrics.
13. Learned how to select suitable metrics for different problems.

## Key Learnings

- Understood why model evaluation is important.
- Learned the difference between classification and regression metrics.
- Understood the four components of a Confusion Matrix.
- Learned how to calculate Accuracy, Precision, Recall, and F1-Score.
- Understood MAE, MSE, RMSE, and R² Score.
- Practiced evaluating classification models.
- Practiced evaluating regression models.
- Learned how to interpret model performance.
- Understood how to select appropriate evaluation metrics.

## Challenges Faced

- Understanding the Confusion Matrix.
- Differentiating between Precision and Recall.
- Understanding the importance of F1-Score.
- Calculating MAE and MSE manually.
- Understanding the meaning of negative R² values.
- Implementing different evaluation metrics using Scikit-learn.
- Selecting suitable metrics for different Machine Learning problems.

## Conclusion

Day 23 helped me understand the importance of evaluating Machine Learning models using different performance metrics.

I learned how classification models are evaluated using Confusion Matrix, Accuracy, Precision, Recall, and F1-Score. I also studied regression metrics such as MAE, MSE, RMSE, and R² Score.

Finally, I implemented classification and regression evaluation metrics using Python and Scikit-learn.

These evaluation techniques help determine model performance and select suitable Machine Learning algorithms for real-world applications.

## Next Day Goals

- Start a complete Machine Learning project.
- Understand the different stages of project development.
- Perform data collection and preprocessing.
- Conduct Exploratory Data Analysis.
- Train suitable Machine Learning models.
- Evaluate and compare model performance.

---

**Training Diary: Day 23**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

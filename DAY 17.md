
# Day 17 - Supervised Machine Learning: Classification and Regression

## Topics Covered

### 1. Introduction to Supervised Learning

Supervised Learning is a type of Machine Learning in which a model is trained using labelled data.

Labelled data contains input features along with their correct output values. The model learns the relationship between inputs and outputs and uses this knowledge to predict results for new data.

**Example:**

To predict student results, a model can be trained using:
- Study hours.
- Attendance.
- Assignment scores.
- Previous examination marks.
- Final result.

**Main Characteristics:**
- Uses labelled datasets.
- Learns from input-output examples.
- Predicts outcomes for unseen data.
- Used for classification and regression problems.

### 2. Types of Supervised Learning

Supervised Learning is mainly divided into two categories:

**A. Classification**

Classification is a Machine Learning task in which the model predicts a category or class.

Examples:
- Email: Spam or Not Spam.
- Disease: Positive or Negative.
- Customer: Will Buy or Will Not Buy.
- Loan: Approved or Rejected.

**Types of Classification:**

1. Binary Classification:
   - Predicts one of two possible classes.
   - Example: Spam or Not Spam.

2. Multiclass Classification:
   - Predicts one class from more than two categories.
   - Example: Classifying images as Cat, Dog, or Bird.

3. Multilabel Classification:
   - Assigns multiple labels to a single observation.
   - Example: An image containing a person, car, and tree.

**B. Regression**

Regression is a Machine Learning task in which the model predicts a continuous numerical value.

Examples:
- House price prediction.
- Salary prediction.
- Temperature forecasting.
- Sales prediction.
- Car price prediction.

**Types of Regression:**

1. Simple Linear Regression:
   - Uses one independent variable to predict a dependent variable.

2. Multiple Linear Regression:
   - Uses two or more independent variables to predict a dependent variable.

3. Polynomial Regression:
   - Models nonlinear relationships using polynomial features.

### 3. Difference Between Classification and Regression

| Classification | Regression |
|---|---|
| Predicts categories or classes. | Predicts numerical values. |
| Output is discrete. | Output is continuous. |
| Example: Spam detection. | Example: House price prediction. |
| Uses accuracy, precision, recall, etc. | Uses MAE, MSE, RMSE, etc. |
| Algorithms include Logistic Regression and Decision Tree Classifier. | Algorithms include Linear Regression and Decision Tree Regressor. |

### 4. Labelled Dataset

A labelled dataset contains input features and their corresponding target values.

**Example:**

| Study Hours | Attendance | Result |
|---|---|---|
| 2 | 60 | Fail |
| 4 | 70 | Pass |
| 6 | 85 | Pass |
| 1 | 40 | Fail |

In this dataset:
- Study Hours = Input Feature.
- Attendance = Input Feature.
- Result = Target Label.

The model learns from these examples to predict the result of new students.

### 5. Features and Target Variables

**Features (X):**

Features are the input variables used by the model to make predictions.

Example:
- Age.
- Salary.
- Attendance.
- Study hours.

**Target Variable (y):**

The target variable is the output that the model tries to predict.

Example:
- House price.
- Student result.
- Customer purchase status.

### 6. Training and Testing Dataset

A dataset is divided into training and testing sets to evaluate model performance.

**Training Dataset:**
- Used to train the Machine Learning model.
- Helps the model learn patterns from data.

**Testing Dataset:**
- Used to evaluate the trained model.
- Contains data not used during training.

A common division is:
- 80% Training Data.
- 20% Testing Data.

**Python Example:**

```python
from sklearn.model_selection import train_test_split

X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

y = [2, 4, 6, 8, 10,
     12, 14, 16, 18, 20]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))
```

### 7. Introduction to Classification Algorithms

Classification algorithms predict categorical outputs.

Common classification algorithms include:

**A. Logistic Regression**
- Used for classification problems.
- Predicts the probability of a class.
- Commonly used for binary classification.
- Example: Predicting whether an email is spam.

**B. Decision Tree Classifier**
- Uses a tree-like structure to make decisions.
- Splits data based on feature conditions.
- Easy to understand and interpret.

**C. K-Nearest Neighbors (KNN)**
- Classifies a new observation based on its nearest data points.
- Uses a distance measure to identify neighbours.
- Example: Classifying similar customers.

**D. Support Vector Machine (SVM)**
- Finds a decision boundary that separates different classes.
- Can use different kernels for nonlinear classification.
- Example: Image classification.

**E. Random Forest Classifier**
- Combines multiple decision trees.
- Uses voting to determine the final class.
- Often provides better generalization than a single decision tree.

### 8. Introduction to Regression Algorithms

Regression algorithms predict continuous numerical values.

Common regression algorithms include:

**A. Linear Regression**
- Models a linear relationship between input and output.
- Used for predicting numerical values.

**B. Multiple Linear Regression**
- Uses multiple independent variables.
- Example: Predicting house prices using area, bedrooms, and location-related features.

**C. Decision Tree Regressor**
- Uses decision tree rules to predict numerical values.
- Divides data into smaller groups.

**D. Random Forest Regressor**
- Combines predictions from multiple decision trees.
- Can model complex relationships.

### 9. Implementing a Classification Model using Python

In this practical, I used the Logistic Regression algorithm to classify Iris flower species.

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LogisticRegression(max_iter=200)

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
accuracy = accuracy_score(y_test, y_pred)

print("Classification Accuracy:", accuracy)
```

**Explanation:**
- `load_iris()` loads the Iris dataset.
- `train_test_split()` divides the dataset.
- `LogisticRegression()` creates the classification model.
- `fit()` trains the model.
- `predict()` predicts flower categories.
- `accuracy_score()` calculates classification accuracy.

### 10. Implementing a Regression Model using Python

In this practical, I created a Linear Regression model to predict numerical values.

**Python Code:**

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# Input features
X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

# Target values
y = np.array([2, 4, 6, 8, 10,
              12, 14, 16, 18, 20])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict values
y_pred = model.predict(X_test)

# Evaluate model
mae = mean_absolute_error(y_test, y_pred)

print("Predicted Values:", y_pred)
print("Mean Absolute Error:", mae)

# Predict a new value
new_prediction = model.predict([[11]])

print("New Prediction:", new_prediction[0])
```

**Explanation:**
- `LinearRegression()` creates the regression model.
- `fit()` trains the model.
- `predict()` generates numerical predictions.
- `mean_absolute_error()` measures prediction error.

### 11. Model Evaluation Basics

Model evaluation helps measure how well a Machine Learning model performs.

**Classification Metrics:**
- Accuracy: Percentage of correctly predicted observations.
- Precision: Proportion of positive predictions that are actually positive.
- Recall: Proportion of actual positive observations correctly identified.
- F1-Score: Harmonic mean of precision and recall.
- Confusion Matrix: Shows correct and incorrect classification results.

**Regression Metrics:**
- MAE: Mean Absolute Error.
- MSE: Mean Squared Error.
- RMSE: Root Mean Squared Error.
- R² Score: Measures how much variation in the target is explained by the model.

### 12. Applications of Supervised Learning

- Healthcare: Disease classification and prediction.
- Banking: Loan approval and fraud detection.
- Education: Student performance prediction.
- E-commerce: Customer purchase prediction.
- Real Estate: House price prediction.
- Transportation: Travel time estimation.
- Cybersecurity: Spam and malicious activity detection.

## Practical Work

1. Studied the fundamentals of Supervised Learning.
2. Understood the difference between classification and regression.
3. Learned binary, multiclass, and multilabel classification.
4. Studied labelled datasets and target variables.
5. Practiced splitting data into training and testing sets.
6. Explored common classification algorithms.
7. Explored common regression algorithms.
8. Implemented Logistic Regression using the Iris dataset.
9. Implemented Linear Regression using Python.
10. Studied basic classification and regression evaluation metrics.

## Key Learnings

- Understood how Supervised Learning works.
- Learned the importance of labelled datasets.
- Understood classification and regression problems.
- Learned about different supervised learning algorithms.
- Practiced model training and prediction.
- Understood the role of training and testing datasets.
- Learned basic techniques for evaluating ML models.

## Challenges Faced

- Understanding the difference between classification and regression.
- Identifying input features and target variables.
- Understanding how labelled data is used during training.
- Selecting suitable algorithms for different problems.
- Understanding the model training and prediction process.
- Interpreting model evaluation metrics.

## Conclusion

Day 17 helped me understand Supervised Machine Learning and its two major tasks: classification and regression. I explored different supervised learning algorithms and implemented Logistic Regression and Linear Regression using Python and Scikit-learn.

I also learned how to divide datasets into training and testing sets and evaluate model performance. These concepts are important for developing prediction systems using labelled datasets.

## Next Day Goals

- Study Linear Regression in detail.
- Understand simple and multiple linear regression.
- Learn the mathematical equation of Linear Regression.
- Understand Logistic Regression.
- Practice regression and classification using Python.

---

**Training Diary: Day 17**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

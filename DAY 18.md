
# Day 18 - Linear Regression and Logistic Regression

## Topics Covered

### 1. Introduction to Regression
Regression is a supervised Machine Learning technique used to understand relationships between variables and predict outcomes.

It is mainly used when the target variable is numerical or continuous.

**Examples:**
- House price prediction.
- Salary prediction.
- Sales forecasting.
- Temperature prediction.
- Car price prediction.

Two important regression algorithms are:
1. Linear Regression.
2. Logistic Regression.

### 2. Introduction to Linear Regression
Linear Regression is a supervised Machine Learning algorithm used to predict continuous numerical values by establishing a linear relationship between independent and dependent variables.

**Example:**

Predicting a student's marks based on the number of hours studied.

**Important Terms:**

- Independent Variable (X): Input variable used for prediction.
- Dependent Variable (Y): Output variable being predicted.
- Regression Line: A straight line representing the relationship between X and Y.
- Slope (m): Represents the rate of change in Y with respect to X.
- Intercept (c): The predicted value of Y when X is zero.

### 3. Mathematical Equation of Linear Regression

The equation of Simple Linear Regression is:

**Y = mX + c**

Where:
- Y = Predicted output.
- X = Input variable.
- m = Slope of the line.
- c = Y-intercept.

**Example:**

Suppose the equation is:

Y = 5X + 10

If X = 4:

Y = 5(4) + 10

Y = 20 + 10

Y = 30

Therefore, the predicted value is 30.

### 4. Types of Linear Regression

**A. Simple Linear Regression**

Simple Linear Regression uses one independent variable to predict one dependent variable.

Example:
- Predicting marks using study hours.

Equation:

Y = mX + c

**B. Multiple Linear Regression**

Multiple Linear Regression uses two or more independent variables to predict a dependent variable.

Equation:

Y = b0 + b1X1 + b2X2 + ... + bnXn

Where:
- Y = Predicted output.
- b0 = Intercept.
- b1, b2, ... bn = Regression coefficients.
- X1, X2, ... Xn = Independent variables.

Example:
Predicting house prices using:
- House area.
- Number of bedrooms.
- Number of bathrooms.
- House age.

### 5. Working of Linear Regression

Linear Regression works by finding the best-fitting straight line through the training data.

**Main Steps:**

1. Collect the dataset.
2. Identify independent and dependent variables.
3. Divide data into training and testing sets.
4. Train the Linear Regression model.
5. Calculate the best-fitting line.
6. Predict values for new data.
7. Evaluate the model's performance.

The model generally estimates its coefficients by minimizing the sum of squared errors.

**Residual:**

Residual = Actual Value - Predicted Value

**Sum of Squared Errors (SSE):**

SSE = Sum of (Actual Value - Predicted Value)²

### 6. Assumptions of Linear Regression

Linear Regression commonly relies on the following assumptions:

1. Linearity: A linear relationship exists between predictors and the expected target.
2. Independence: Observations or errors are independent.
3. Homoscedasticity: Error variance remains approximately constant.
4. Normality of Residuals: Residuals are approximately normally distributed for certain statistical inference procedures.
5. Low Multicollinearity: Independent variables should not have excessive linear correlation with each other in multiple regression.

### 7. Implementing Linear Regression using Python

In this practical, I created a Linear Regression model to predict student marks based on study hours.

**Python Code:**

```python
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Input data
X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

# Target data
y = np.array([20, 25, 35, 40, 50,
              55, 65, 70, 80, 90])

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate model
print("Predicted Marks:", y_pred)
print("MAE:", mean_absolute_error(y_test, y_pred))
print("R2 Score:", r2_score(y_test, y_pred))

# Predict for 11 study hours
prediction = model.predict([[11]])

print("New Prediction:", prediction[0])
```

**Explanation:**
- `LinearRegression()` creates the model.
- `fit()` trains the model.
- `predict()` generates predictions.
- `mean_absolute_error()` calculates average absolute prediction error.
- `r2_score()` measures the proportion of target variation explained by the model.

### 8. Introduction to Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm mainly used for classification problems.

It predicts the probability that an observation belongs to a particular class.

Although its name contains the word Regression, it is commonly used for classification.

**Examples:**
- Spam or Not Spam.
- Disease Positive or Negative.
- Loan Approved or Rejected.
- Customer Will Buy or Will Not Buy.

### 9. Sigmoid Function

Logistic Regression uses the Sigmoid Function to convert a numerical score into a probability between 0 and 1.

**Mathematical Formula:**

Sigmoid Function:

σ(z) = 1 / (1 + e⁻ᶻ)

Where:
- z = Linear combination of input features.
- e = Euler's number.
- σ(z) = Predicted probability.

**Interpretation:**

- Probability close to 0 indicates a lower likelihood of the positive class.
- Probability close to 1 indicates a higher likelihood of the positive class.
- A threshold such as 0.5 can be used to classify observations.

For example:
- Probability >= 0.5 → Class 1.
- Probability < 0.5 → Class 0.

The classification threshold can be adjusted depending on the problem.

### 10. Working of Logistic Regression

**Main Steps:**

1. Collect labelled data.
2. Identify input features and target labels.
3. Preprocess the dataset.
4. Split the data into training and testing sets.
5. Train the Logistic Regression model.
6. Calculate class probabilities.
7. Apply a classification threshold.
8. Evaluate the model.

### 11. Types of Logistic Regression

**A. Binary Logistic Regression**

Used when there are two possible classes.

Example:
- Yes or No.
- Spam or Not Spam.

**B. Multinomial Logistic Regression**

Used when the target variable contains more than two unordered classes.

Example:
- Classifying fruits as Apple, Mango, or Banana.

**C. Ordinal Logistic Regression**

Used when target categories have a natural order.

Example:
- Customer satisfaction: Low, Medium, High.

### 12. Implementing Logistic Regression using Python

In this practical, I used Logistic Regression to classify Iris flower species.

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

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

# Predict output
y_pred = model.predict(X_test)

# Evaluate model
print("Accuracy:", accuracy_score(y_test, y_pred))

print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("Classification Report:")
print(classification_report(y_test, y_pred))
```

**Explanation:**
- `load_iris()` loads the Iris dataset.
- `train_test_split()` divides the dataset.
- `LogisticRegression()` creates the classification model.
- `fit()` trains the model.
- `predict()` predicts flower classes.
- `accuracy_score()` calculates classification accuracy.
- `confusion_matrix()` summarizes actual and predicted classes.

### 13. Difference Between Linear and Logistic Regression

| Linear Regression | Logistic Regression |
|---|---|
| Used for regression problems. | Mainly used for classification. |
| Predicts continuous values. | Predicts class probabilities. |
| Uses a linear equation. | Uses a linear score with a logistic function. |
| Output can be any real number. | Probability ranges from 0 to 1. |
| Commonly evaluated using MAE, MSE, RMSE, and R². | Commonly evaluated using accuracy, precision, recall, and F1-score. |
| Example: House price prediction. | Example: Spam detection. |

### 14. Evaluation Metrics

**Linear Regression Metrics:**

1. Mean Absolute Error (MAE):
   - Measures the average absolute difference between actual and predicted values.

2. Mean Squared Error (MSE):
   - Calculates the average squared prediction error.

3. Root Mean Squared Error (RMSE):
   - Square root of MSE.

4. R² Score:
   - Measures how much variation in the target is explained by the model.

**Logistic Regression Metrics:**

1. Accuracy:
   - Percentage of correctly classified observations.

2. Precision:
   - Measures how many predicted positive observations are actually positive.

3. Recall:
   - Measures how many actual positive observations are correctly identified.

4. F1-Score:
   - Harmonic mean of precision and recall.

5. Confusion Matrix:
   - Shows correct and incorrect classification results.

### 15. Applications of Linear and Logistic Regression

**Linear Regression Applications:**
- House price prediction.
- Sales forecasting.
- Salary prediction.
- Demand forecasting.
- Temperature prediction.

**Logistic Regression Applications:**
- Email spam detection.
- Disease classification.
- Loan approval prediction.
- Customer churn prediction.
- Fraud detection.

## Practical Work

1. Studied the concept of regression in Machine Learning.
2. Understood Simple Linear Regression.
3. Learned Multiple Linear Regression.
4. Studied the mathematical equation of Linear Regression.
5. Understood slope, intercept, and residuals.
6. Learned the assumptions of Linear Regression.
7. Implemented Linear Regression using Python.
8. Studied Logistic Regression and the Sigmoid Function.
9. Understood binary, multinomial, and ordinal classification.
10. Implemented Logistic Regression using the Iris dataset.
11. Practiced evaluating models using suitable metrics.

## Key Learnings

- Understood the concept of Linear Regression.
- Learned the difference between simple and multiple regression.
- Understood how the best-fitting line is calculated.
- Learned the mathematical equation of Linear Regression.
- Understood the role of the Sigmoid Function.
- Learned how Logistic Regression performs classification.
- Practiced model training and prediction using Scikit-learn.
- Understood different model evaluation metrics.

## Challenges Faced

- Understanding the mathematical equations of regression.
- Identifying independent and dependent variables.
- Understanding the difference between Linear and Logistic Regression.
- Understanding how the Sigmoid Function works.
- Implementing regression models using Python.
- Interpreting model evaluation results.

## Conclusion

Day 18 helped me understand two important supervised Machine Learning algorithms: Linear Regression and Logistic Regression. I learned how Linear Regression predicts continuous numerical values and how Logistic Regression predicts class probabilities for classification tasks.

I also practiced implementing both algorithms using Python and Scikit-learn and explored different evaluation metrics. These algorithms are widely used in prediction and classification problems.

## Next Day Goals

- Learn Decision Tree algorithms.
- Understand the structure of Decision Trees.
- Study splitting criteria such as Gini Index and Entropy.
- Learn Random Forest algorithms.
- Practice classification using Decision Trees and Random Forest.

---

**Training Diary: Day 18**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

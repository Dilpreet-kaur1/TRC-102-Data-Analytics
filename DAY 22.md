
# Day 22 - Model Training and Testing

## Topics Covered

### 1. Introduction to Model Training and Testing

Model Training and Testing is an important stage in Machine Learning in which a model learns patterns from available data and is evaluated using unseen data.

The main objective is to build a model that performs well not only on training data but also on new data.

**Two Important Stages:**

1. Training:
   - The model learns patterns from the training dataset.
   - It identifies relationships between input features and target variables.

2. Testing:
   - The trained model is evaluated using unseen data.
   - It helps measure how well the model performs on new observations.

### 2. Machine Learning Workflow

A typical Machine Learning workflow consists of the following steps:

1. Data Collection.
2. Data Cleaning.
3. Data Preprocessing.
4. Exploratory Data Analysis.
5. Feature Selection.
6. Splitting Data into Training and Testing Sets.
7. Model Selection.
8. Model Training.
9. Model Testing.
10. Model Evaluation.
11. Model Improvement.
12. Final Prediction.

**Workflow Diagram:**

```text
       Data Collection
              |
              v
        Data Cleaning
              |
              v
      Data Preprocessing
              |
              v
       Feature Selection
              |
              v
      Train-Test Split
          /       \
         v         v
   Training Data  Testing Data
         |         |
         v         |
    Model Training |
         |         |
         v         |
    Trained Model  |
         |         |
         +---------+
              |
              v
       Model Evaluation
              |
              v
        Final Prediction
```

### 3. Training Dataset

A Training Dataset is the portion of data used to teach a Machine Learning algorithm.

The model uses training examples to learn patterns and relationships.

**Example:**

Suppose a dataset contains 1,000 student records.

If 80% of the data is used for training:

Training Data = 800 Records

The model learns from these 800 records.

### 4. Testing Dataset

A Testing Dataset is the portion of data used to evaluate the performance of a trained Machine Learning model.

The model has not used this data during training.

**Example:**

If a dataset contains 1,000 records and 20% is reserved for testing:

Testing Data = 200 Records

The trained model predicts results for these 200 records.

### 5. Train-Test Split

Train-Test Split is a technique used to divide a dataset into separate training and testing sets.

Common splitting ratios include:

| Training Data | Testing Data |
|---|---|
| 80% | 20% |
| 70% | 30% |
| 75% | 25% |
| 90% | 10% |

The 80:20 ratio is commonly used, but the best ratio depends on dataset size and the problem.

**Important Parameters:**

- `test_size`: Specifies the proportion of data used for testing.
- `random_state`: Controls random splitting so results can be reproduced.
- `shuffle`: Controls whether data is shuffled before splitting.
- `stratify`: Helps preserve class proportions in classification datasets.

### 6. Implementing Train-Test Split using Python

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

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

# Display dataset sizes
print("Training Data:", X_train.shape)
print("Testing Data:", X_test.shape)

print("Training Labels:", y_train.shape)
print("Testing Labels:", y_test.shape)
```

**Explanation:**

- `load_iris()` loads the Iris dataset.
- `X` contains input features.
- `y` contains target labels.
- `train_test_split()` divides the dataset.
- `test_size=0.2` reserves 20% for testing.
- `random_state=42` makes the split reproducible.
- `stratify=y` preserves class proportions.

### 7. Model Training

Model Training is the process in which a Machine Learning algorithm learns from the training dataset.

During training, the algorithm identifies patterns and adjusts its internal parameters to minimize prediction errors.

**Steps:**

1. Select a Machine Learning algorithm.
2. Provide training data.
3. Use the `fit()` method.
4. Allow the algorithm to learn patterns.
5. Obtain the trained model.

**Example:**

```python
from sklearn.tree import DecisionTreeClassifier

# Create model
model = DecisionTreeClassifier(random_state=42)

# Train model
model.fit(X_train, y_train)

print("Model Training Completed")
```

### 8. Model Testing

Model Testing is the process of checking a trained model using unseen testing data.

The model generates predictions for the testing dataset.

These predictions are compared with actual values to measure performance.

**Python Code:**

```python
# Predict using testing data
y_pred = model.predict(X_test)

print("Actual Values:")
print(y_test)

print("Predicted Values:")
print(y_pred)
```

### 9. Overfitting

Overfitting occurs when a Machine Learning model learns the training data too closely, including noise and unnecessary details.

As a result, the model performs very well on training data but poorly on unseen testing data.

**Characteristics:**

- Very high training accuracy.
- Lower testing accuracy.
- Learns unnecessary details from training data.
- Poor generalization.

**Example:**

A Decision Tree with excessive depth may memorize training examples instead of learning general patterns.

**Methods to Reduce Overfitting:**

1. Use more training data.
2. Apply cross-validation.
3. Reduce model complexity.
4. Use regularization.
5. Apply pruning in Decision Trees.
6. Use feature selection.

### 10. Underfitting

Underfitting occurs when a Machine Learning model is too simple to learn the important patterns in the dataset.

As a result, it performs poorly on both training and testing data.

**Characteristics:**

- Low training accuracy.
- Low testing accuracy.
- Fails to identify important relationships.
- Model is too simple.

**Methods to Reduce Underfitting:**

1. Use a more complex model.
2. Add relevant features.
3. Reduce excessive regularization.
4. Train the model appropriately.
5. Improve feature engineering.

### 11. Difference Between Overfitting and Underfitting

| Overfitting | Underfitting |
|---|---|
| Model learns training data too closely. | Model fails to learn important patterns. |
| High training performance. | Low training performance. |
| Poor testing performance. | Poor testing performance. |
| Model is too complex. | Model is too simple. |
| Reduced using regularization and pruning. | Reduced by increasing model complexity. |

### 12. Cross-Validation

Cross-Validation is a model evaluation technique used to check how well a Machine Learning model generalizes to unseen data.

It divides the available training data into multiple parts and evaluates the model across different splits.

It helps reduce dependence on a single train-validation split.

**K-Fold Cross-Validation:**

K-Fold Cross-Validation divides the dataset into K approximately equal parts called folds.

**Working:**

1. Divide the dataset into K folds.
2. Select one fold for validation.
3. Use the remaining K-1 folds for training.
4. Repeat the process until every fold has been used for validation.
5. Calculate the average performance across all folds.

**Example:**

For 5-Fold Cross-Validation:

| Iteration | Training Folds | Validation Fold |
|---|---|---|
| 1 | 2, 3, 4, 5 | 1 |
| 2 | 1, 3, 4, 5 | 2 |
| 3 | 1, 2, 4, 5 | 3 |
| 4 | 1, 2, 3, 5 | 4 |
| 5 | 1, 2, 3, 4 | 5 |

Every fold is used once for validation.

**Average Score Formula:**

Average Score = (Score1 + Score2 + ... + ScoreK) / K

### 13. Implementing K-Fold Cross-Validation using Python

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import cross_val_score, StratifiedKFold

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Create model
model = DecisionTreeClassifier(random_state=42)

# Create 5-fold cross-validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

# Perform cross-validation
scores = cross_val_score(
    model,
    X,
    y,
    cv=cv,
    scoring="accuracy"
)

print("Cross Validation Scores:")
print(scores)

print("Average Accuracy:")
print(scores.mean())
```

**Explanation:**

- `StratifiedKFold()` creates folds while maintaining class proportions.
- `n_splits=5` creates five folds.
- `cross_val_score()` evaluates the model across all folds.
- `scoring="accuracy"` uses classification accuracy.
- `scores.mean()` calculates average accuracy.

### 14. Hyperparameter Tuning

Hyperparameter Tuning is the process of finding suitable model settings to improve performance.

Hyperparameters are settings selected before model training.

**Examples:**

For Decision Tree:
- Maximum depth.
- Minimum samples split.
- Minimum samples leaf.

For Random Forest:
- Number of trees.
- Maximum depth.
- Number of features considered at each split.

**Common Techniques:**

1. Grid Search:
   - Tests all specified combinations of hyperparameters.

2. Random Search:
   - Tests randomly selected combinations from specified ranges or distributions.

### 15. Implementing Grid Search using Python

**Python Code:**

```python
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import GridSearchCV

# Load dataset
iris = load_iris()

X = iris.data
y = iris.target

# Create model
model = DecisionTreeClassifier(random_state=42)

# Define parameters
params = {
    "max_depth": [2, 3, 4, 5],
    "criterion": ["gini", "entropy"]
}

# Apply Grid Search
grid = GridSearchCV(
    model,
    params,
    cv=5,
    scoring="accuracy"
)

# Train and search
grid.fit(X, y)

print("Best Parameters:")
print(grid.best_params_)

print("Best Accuracy:")
print(grid.best_score_)
```

**Explanation:**

- `GridSearchCV()` tests different hyperparameter combinations.
- `params` contains the values to be tested.
- `cv=5` uses five-fold cross-validation.
- `best_params_` returns the best parameter combination.
- `best_score_` returns the highest average cross-validation score.

### 16. Data Leakage

Data Leakage occurs when information from outside the training data is used during model training in a way that would not be available at prediction time.

It can produce misleadingly high model performance.

**Examples:**

- Scaling the complete dataset before splitting into training and testing sets.
- Using future information to predict past outcomes.
- Including target information in input features.

**Prevention:**

1. Split the dataset before fitting preprocessing steps.
2. Fit scalers and encoders only on training data.
3. Use Scikit-learn Pipelines.
4. Keep the test dataset separate until final evaluation.

### 17. Best Practices for Model Training and Testing

1. Understand the dataset before training.
2. Clean missing and duplicate values.
3. Select relevant features.
4. Split data correctly.
5. Avoid data leakage.
6. Apply suitable preprocessing.
7. Train different models when appropriate.
8. Use cross-validation.
9. Tune model hyperparameters.
10. Evaluate the final model on unseen test data.

## Practical Work

1. Studied the Machine Learning model development workflow.
2. Understood the difference between training and testing datasets.
3. Learned different train-test splitting ratios.
4. Implemented Train-Test Split using Scikit-learn.
5. Practiced training a Decision Tree model.
6. Generated predictions using testing data.
7. Studied overfitting and underfitting.
8. Learned K-Fold Cross-Validation.
9. Implemented five-fold cross-validation.
10. Studied hyperparameter tuning.
11. Implemented Grid Search using GridSearchCV.
12. Understood data leakage and its prevention.

## Key Learnings

- Understood the complete Machine Learning training process.
- Learned the importance of training and testing datasets.
- Understood how Train-Test Split works.
- Practiced model training using the fit() method.
- Learned how to generate predictions using predict().
- Understood overfitting and underfitting.
- Learned the importance of cross-validation.
- Understood hyperparameter tuning.
- Learned how to prevent data leakage.
- Understood the importance of evaluating models on unseen data.

## Challenges Faced

- Understanding the difference between training and testing data.
- Selecting an appropriate train-test ratio.
- Understanding overfitting and underfitting.
- Implementing K-Fold Cross-Validation.
- Understanding hyperparameters.
- Using GridSearchCV correctly.
- Understanding how data leakage affects model performance.

## Conclusion

Day 22 helped me understand the complete process of Machine Learning model training and testing.

I learned how datasets are divided into training and testing sets, how models learn patterns, and how their performance is evaluated using unseen data.

I also studied overfitting, underfitting, K-Fold Cross-Validation, and hyperparameter tuning. Finally, I practiced implementing these concepts using Python and Scikit-learn.

These techniques are important for building reliable Machine Learning models that can generalize to new data.

## Next Day Goals

- Study Machine Learning model evaluation metrics.
- Understand confusion matrix.
- Learn accuracy, precision, recall, and F1-score.
- Study MAE, MSE, RMSE, and R² Score.
- Understand classification and regression evaluation.
- Practice evaluating Machine Learning models using Python.

---

**Training Diary: Day 22**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

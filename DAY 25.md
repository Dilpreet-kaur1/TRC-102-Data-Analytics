
# Day 25 - Final Testing, Model Comparison, Project Analysis and Documentation

## Topics Covered

### 1. Introduction to Final Testing

Final Testing is the process of checking whether a trained Machine Learning model is working correctly and producing reliable predictions.

It helps identify errors and verify that the model performs properly on unseen data.

**Objectives of Final Testing:**

- Verify model functionality.
- Check prediction accuracy.
- Identify incorrect predictions.
- Compare different algorithms.
- Analyze model performance.
- Prepare the final project report.

### 2. Testing a Machine Learning Model

Testing is performed using data that was not used during model training.

The purpose is to understand how well the model performs on new observations.

**Types of Testing:**

1. Training Testing:
   - Checks model performance on training data.
   - Helps identify how well the model learned.

2. Testing on Unseen Data:
   - Evaluates model performance on separate testing data.
   - Helps estimate how well the model generalizes.

3. Prediction Testing:
   - Provides new input values to the model.
   - Checks whether the model generates appropriate predictions.

### 3. Model Comparison

Model Comparison is the process of evaluating multiple Machine Learning algorithms to identify which one performs better for a particular problem.

For classification problems, commonly compared algorithms include:

1. Logistic Regression.
2. Decision Tree.
3. Random Forest.
4. K-Nearest Neighbors (KNN).
5. Support Vector Machine (SVM).

**Advantages of Model Comparison:**

- Helps identify suitable algorithms.
- Provides better understanding of model performance.
- Helps avoid selecting a weak model.
- Supports informed model selection.

### 4. Performance Evaluation

Performance Evaluation measures the effectiveness of a Machine Learning model.

Important classification evaluation metrics include:

**1. Accuracy**

Accuracy measures the percentage of correct predictions.

Formula:

Accuracy = (TP + TN) / (TP + TN + FP + FN)

**2. Precision**

Precision measures how many predicted positive results are actually positive.

Formula:

Precision = TP / (TP + FP)

**3. Recall**

Recall measures how many actual positive cases are correctly identified.

Formula:

Recall = TP / (TP + FN)

**4. F1-Score**

F1-Score is the harmonic mean of Precision and Recall.

Formula:

F1-Score = 2 × (Precision × Recall) / (Precision + Recall)

### 5. Confusion Matrix Analysis

A Confusion Matrix is used to evaluate classification models by comparing actual and predicted values.

It contains four important values:

- True Positive (TP): Correctly predicted positive cases.
- True Negative (TN): Correctly predicted negative cases.
- False Positive (FP): Negative cases incorrectly predicted as positive.
- False Negative (FN): Positive cases incorrectly predicted as negative.

**Confusion Matrix:**

| | Predicted Positive | Predicted Negative |
|---|---|---|
| Actual Positive | True Positive | False Negative |
| Actual Negative | False Positive | True Negative |

### 6. Overfitting and Underfitting

**Overfitting:**

Overfitting occurs when a model learns the training data too closely, including noise and unnecessary patterns.

Characteristics:
- Very high training accuracy.
- Low testing accuracy.
- Poor performance on unseen data.

**Underfitting:**

Underfitting occurs when a model is too simple to understand the important patterns in the dataset.

Characteristics:
- Low training accuracy.
- Low testing accuracy.
- Poor learning of data patterns.

**Difference Between Overfitting and Underfitting:**

| Overfitting | Underfitting |
|---|---|
| Model learns too much from training data | Model learns too little |
| High training performance | Low training performance |
| Poor generalization | Poor learning |
| Model is often too complex | Model is often too simple |

### 7. Model Optimization

Model Optimization is the process of improving model performance by adjusting its parameters and training process.

**Common Optimization Techniques:**

1. Hyperparameter Tuning.
2. Feature Selection.
3. Cross-Validation.
4. Regularization.
5. Data Preprocessing.
6. Feature Scaling.
7. Increasing the quality of training data.

### 8. Project Documentation

Project Documentation describes the complete development process of a Machine Learning project.

It helps developers and users understand how the project works.

**Important Sections:**

1. Project Title.
2. Introduction.
3. Problem Statement.
4. Objectives.
5. Dataset Description.
6. Technologies Used.
7. Data Preprocessing.
8. Model Selection.
9. Model Training.
10. Model Evaluation.
11. Results and Analysis.
12. Conclusion.
13. Future Scope.

### 9. GitHub Project Management

GitHub is a platform used to store, manage, and share project code.

It helps developers maintain project versions and collaborate with others.

**Important GitHub Features:**

- Repository: Stores project files.
- README.md: Describes the project.
- Commit: Records changes.
- Push: Uploads local changes.
- Pull: Retrieves remote changes.
- Branch: Supports separate development work.

---

## Practical Work

### 10. Final Testing and Model Comparison

In this practical, I performed final testing of the Student Performance Prediction project developed on Day 24.

The objective was to compare different classification algorithms using the same dataset and evaluate their performance.

**Step 1: Import Required Libraries**

```python
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import accuracy_score
```

**Step 2: Prepare the Dataset**

```python
data = {
    "Study_Hours": [
        1, 2, 3, 4, 5, 6, 7, 8, 2, 3,
        5, 6, 7, 8, 1, 4, 5, 7, 8, 3
    ],

    "Attendance": [
        40, 45, 50, 60, 70, 80, 85, 90, 50, 55,
        75, 80, 90, 95, 35, 65, 72, 88, 92, 58
    ],

    "Previous_Marks": [
        30, 35, 40, 50, 60, 70, 75, 85, 38, 45,
        65, 72, 80, 90, 25, 55, 62, 78, 88, 42
    ],

    "Result": [
        0, 0, 0, 0, 1, 1, 1, 1, 0, 0,
        1, 1, 1, 1, 0, 0, 1, 1, 1, 0
    ]
}

df = pd.DataFrame(data)

print(df.head())
```

**Step 3: Separate Features and Target**

```python
X = df[
    ["Study_Hours", "Attendance", "Previous_Marks"]
]

y = df["Result"]
```

**Step 4: Split the Dataset**

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))
```

**Step 5: Train Different Models**

```python
models = {
    "Logistic Regression": LogisticRegression(),
    "Decision Tree": DecisionTreeClassifier(
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )
}

results = {}

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(
        y_test,
        predictions
    )

    results[name] = accuracy

    print(name)
    print("Accuracy:", accuracy)
    print("----------------------")
```

**Step 6: Compare Model Performance**

```python
results_df = pd.DataFrame(
    list(results.items()),
    columns=["Model", "Accuracy"]
)

print(results_df)

best_model = results_df.loc[
    results_df["Accuracy"].idxmax()
]

print("Best Model:", best_model["Model"])
print("Best Accuracy:", best_model["Accuracy"])
```

**Step 7: Final Prediction**

```python
final_model = models[best_model["Model"]]

new_student = pd.DataFrame(
    [[5, 85, 70]],
    columns=[
        "Study_Hours",
        "Attendance",
        "Previous_Marks"
    ]
)

prediction = final_model.predict(new_student)

if prediction[0] == 1:
    print("Student is predicted to Pass")
else:
    print("Student is predicted to Fail")
```

**Step 8: Save the Final Model**

```python
import joblib

joblib.dump(
    final_model,
    "student_performance_model.pkl"
)

print("Model Saved Successfully")
```

**Step 9: Load the Saved Model**

```python
loaded_model = joblib.load(
    "student_performance_model.pkl"
)

prediction = loaded_model.predict(new_student)

print("Final Prediction:", prediction[0])
```

### 11. Project Folder Structure

The final project files can be organized as follows:

```text
Student-Performance-Prediction/
│
├── dataset/
│   └── student_data.csv
│
├── model/
│   └── student_performance_model.pkl
│
├── main.py
│
├── requirements.txt
│
└── README.md
```

### 12. Final Project Review

After completing the implementation, I reviewed the following points:

- Dataset was loaded successfully.
- Features and target variables were identified.
- Training and testing datasets were created.
- Multiple classification algorithms were trained.
- Model accuracy was calculated.
- Models were compared.
- New student predictions were generated.
- The selected model was saved using Joblib.

**Important Note:** The student dataset is a small synthetic dataset created for educational purposes. Accuracy results may vary and are not suitable for drawing conclusions about real students. The model with the highest accuracy on this small test split is not necessarily the best model in practice.

---

## Key Learnings

- Understood the importance of final model testing.
- Learned how to compare multiple Machine Learning algorithms.
- Practiced evaluating classification models.
- Understood Confusion Matrix and evaluation metrics.
- Learned about overfitting and underfitting.
- Understood different model optimization techniques.
- Learned how to save and load trained models.
- Understood the importance of project documentation.
- Learned how to organize project files on GitHub.

## Challenges Faced

- Comparing multiple Machine Learning algorithms.
- Understanding differences in model performance.
- Interpreting accuracy scores.
- Selecting the most suitable model.
- Saving and loading the trained model.
- Organizing the final project structure.
- Preparing complete project documentation.

## Conclusion

Day 25 marked the completion of my Data Analytics and Machine Learning training diary.

During this training, I learned Python fundamentals, NumPy, Pandas, SQL, Statistics, Data Visualization, Data Preprocessing, Exploratory Data Analysis, and Machine Learning algorithms.

I also developed a Student Performance Prediction project and practiced data preparation, model training, testing, evaluation, prediction, and model comparison.

This training helped me understand the complete workflow of Data Analytics and Machine Learning and improved my practical knowledge of Python and Scikit-learn.

## Future Scope

- Work with larger real-world datasets.
- Explore advanced Machine Learning algorithms.
- Learn Deep Learning.
- Develop interactive Machine Learning applications.
- Deploy trained models using Flask or Streamlit.
- Work on real-world industry projects.
- Improve model performance through hyperparameter tuning.

---

**Training Diary: Day 25**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

**Training Duration:** 25 Days

**Final Outcome:** Completed the planned 25-day learning diary and practiced an end-to-end Machine Learning workflow.

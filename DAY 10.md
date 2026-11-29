
# Day 10 - Exploratory Data Analysis (EDA)

## Topics Covered

### 1. Introduction to Exploratory Data Analysis

Exploratory Data Analysis (EDA) is the process of analyzing and investigating datasets to understand their main characteristics, identify patterns, discover relationships, and detect unusual observations using statistical methods and visualizations.

**Importance of EDA:**
- Helps understand the structure of datasets.
- Identifies missing and duplicate values.
- Detects outliers and unusual observations.
- Finds relationships between different variables.
- Helps in selecting suitable Machine Learning algorithms.
- Improves data quality before model development.

### 2. Understanding Dataset Structure

Before analyzing a dataset, it is important to understand its structure and properties.

**Important Pandas Functions:**

- `head()` – Displays the first five rows.
- `tail()` – Displays the last five rows.
- `shape` – Returns the number of rows and columns.
- `info()` – Provides dataset information.
- `describe()` – Displays statistical summaries.
- `columns` – Returns column names.
- `dtypes` – Displays data types.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran', 'Priya'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 90, 88, 95]
}

df = pd.DataFrame(data)

print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
```

### 3. Descriptive Statistical Analysis

Descriptive statistics summarize and describe the important characteristics of numerical data.

**Important Measures:**

- Mean – Average value of the dataset.
- Median – Middle value of the dataset.
- Mode – Most frequently occurring value.
- Minimum – Smallest value.
- Maximum – Largest value.
- Variance – Measures data dispersion.
- Standard Deviation – Measures how far values spread from the mean.

**Example:**

```python
import pandas as pd

marks = pd.Series([70, 80, 85, 90, 95])

print("Mean:", marks.mean())
print("Median:", marks.median())
print("Mode:", marks.mode()[0])
print("Minimum:", marks.min())
print("Maximum:", marks.max())
print("Standard Deviation:", marks.std())
```

### 4. Types of Exploratory Data Analysis

**1. Univariate Analysis**

Univariate analysis examines one variable at a time to understand its distribution and characteristics.

Examples:
- Mean and median calculation.
- Frequency distribution.
- Histogram.
- Box plot.

**2. Bivariate Analysis**

Bivariate analysis studies the relationship between two variables.

Examples:
- Age vs Salary.
- Study Hours vs Marks.
- Height vs Weight.
- Scatter plots and correlation.

**3. Multivariate Analysis**

Multivariate analysis examines relationships among three or more variables simultaneously.

Examples:
- Correlation matrix.
- Pair plots.
- Multiple-variable comparisons.

### 5. Data Visualization in EDA

Data visualization represents information through graphical formats to make patterns and trends easier to understand.

**Common Visualization Techniques:**

- Histogram – Displays the frequency distribution of numerical data.
- Bar Chart – Compares different categories.
- Pie Chart – Displays proportions of categories.
- Box Plot – Identifies spread and potential outliers.
- Scatter Plot – Shows relationships between two numerical variables.
- Heatmap – Displays values using different colour intensities.

### 6. Correlation Analysis

Correlation measures the strength and direction of the relationship between two numerical variables.

The correlation coefficient ranges from -1 to +1.

**Types of Correlation:**

- Positive Correlation: Both variables move in the same direction.
- Negative Correlation: Variables move in opposite directions.
- Zero Correlation: No linear relationship is observed.

**Example:**

```python
import pandas as pd

data = {
    'Study_Hours': [1, 2, 3, 4, 5],
    'Marks': [40, 50, 60, 75, 90]
}

df = pd.DataFrame(data)

print(df.corr())
```

### 7. Introduction to Matplotlib and Seaborn

Matplotlib and Seaborn are Python libraries used to create visualizations for data analysis.

**Matplotlib:**
- Used to create basic graphs and charts.
- Provides control over graph elements.
- Supports line charts, bar charts, and histograms.

**Seaborn:**
- Built on top of Matplotlib.
- Provides attractive statistical visualizations.
- Supports heatmaps, box plots, and pair plots.

**Example:**

```python
import matplotlib.pyplot as plt

marks = [70, 80, 85, 90, 95]

plt.hist(marks, bins=5)
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
```

### 8. Applications of EDA

- Customer behaviour analysis.
- Sales trend analysis.
- Healthcare data analysis.
- Financial data analysis.
- Student performance analysis.
- Preparing datasets for Machine Learning.

---

## Practical Work

- Created and explored sample datasets using Pandas.
- Examined dataset structure and dimensions.
- Calculated descriptive statistical measures.
- Performed univariate, bivariate, and multivariate analysis.
- Studied different data visualization techniques.
- Calculated correlation between numerical variables.
- Created basic visualizations using Matplotlib.
- Understood how EDA helps identify patterns and trends.

## Key Learnings

- Understood the importance of Exploratory Data Analysis.
- Learned how to explore and summarize datasets.
- Practiced descriptive statistical analysis.
- Understood different types of EDA.
- Learned how to identify relationships between variables.
- Explored visualization techniques.
- Understood how EDA supports better Machine Learning decisions.

## Challenges Faced

- Understanding different types of exploratory analysis.
- Selecting suitable graphs for different datasets.
- Interpreting statistical results.
- Understanding positive and negative correlation.
- Identifying meaningful patterns in datasets.

## Conclusion

Day 10 focused on Exploratory Data Analysis (EDA), an important stage in the Data Analytics workflow. I learned how to examine datasets, calculate statistical measures, identify relationships between variables, and represent information through visualizations.

EDA helps transform raw data into meaningful insights and provides a strong foundation for data-driven decision-making and Machine Learning model development.

## Next Day Goals

- Introduction to Data Visualization using Matplotlib.
- Creating Line Charts and Bar Charts.
- Understanding Histograms and Pie Charts.
- Customizing Graphs and Labels.
- Data Visualization Practical Implementation.

---

**Training Diary: Day 10**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

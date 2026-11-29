
# Day 09 - Data Cleaning and Preprocessing

## Topics Covered

### 1. Introduction to Data Cleaning

Data Cleaning is the process of identifying and correcting errors, inconsistencies, missing values, and duplicate records in a dataset to improve its quality and reliability.

**Importance of Data Cleaning:**
- Improves data accuracy.
- Removes incorrect and duplicate records.
- Handles missing values.
- Improves data consistency.
- Prepares data for analysis and Machine Learning.

### 2. Identifying Missing Values

Missing values occur when some entries in a dataset are empty or unavailable.

Pandas provides different functions to identify missing values.

**Important Functions:**
- `isnull()` – Identifies missing values.
- `notnull()` – Identifies non-missing values.
- `isnull().sum()` – Counts missing values in each column.

**Example:**

```python
import pandas as pd
import numpy as np

data = {
    'Name': ['Aman', 'Rahul', 'Simran', 'Priya'],
    'Age': [21, np.nan, 20, 23],
    'Marks': [85, 90, np.nan, 95]
}

df = pd.DataFrame(data)

print(df.isnull())
print(df.isnull().sum())
```

### 3. Handling Missing Values

Missing values can be handled by removing records or replacing missing entries with suitable values.

**Important Methods:**

- `dropna()` – Removes rows containing missing values.
- `fillna()` – Replaces missing values.
- Mean – Replaces missing numerical values with their average.
- Median – Replaces missing values with the middle value.
- Mode – Replaces missing values with the most frequent value.

**Example:**

```python
import pandas as pd
import numpy as np

data = {
    'Age': [20, 22, np.nan, 24, 26]
}

df = pd.DataFrame(data)

df['Age'] = df['Age'].fillna(df['Age'].mean())

print(df)
```

### 4. Removing Duplicate Records

Duplicate records are repeated entries in a dataset that may affect analysis results.

**Important Functions:**
- `duplicated()` – Identifies duplicate rows.
- `drop_duplicates()` – Removes duplicate rows.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Aman', 'Priya'],
    'Marks': [85, 90, 85, 95]
}

df = pd.DataFrame(data)

print(df.drop_duplicates())
```

### 5. Detecting and Handling Outliers

Outliers are data values that are significantly different from other observations in a dataset.

They can affect statistical analysis and Machine Learning model performance.

**Methods of Outlier Detection:**

- Box Plot Method.
- Interquartile Range (IQR).
- Z-Score Method.

**IQR Method:**

IQR is the difference between the third quartile (Q3) and first quartile (Q1).

Formula:

IQR = Q3 - Q1

Lower Bound = Q1 - 1.5 × IQR

Upper Bound = Q3 + 1.5 × IQR

**Example:**

```python
import pandas as pd

data = [10, 12, 14, 15, 16, 18, 20, 100]

Q1 = pd.Series(data).quantile(0.25)
Q3 = pd.Series(data).quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = [x for x in data if x < lower or x > upper]

print("Outliers:", outliers)
```

### 6. Data Type Conversion

Data type conversion means changing the data type of a column into another suitable type.

**Important Functions:**
- `astype()` – Converts a column into a specified data type.
- `to_datetime()` – Converts values into datetime format.
- `to_numeric()` – Converts values into numeric format.

**Example:**

```python
import pandas as pd

df = pd.DataFrame({
    'Age': ['20', '21', '22']
})

df['Age'] = df['Age'].astype(int)

print(df.dtypes)
```

### 7. Data Standardization and Normalization

These techniques are used to bring numerical features onto comparable scales.

**Normalization:**

Normalization generally scales values into a fixed range, commonly 0 to 1.

Formula:

X' = (X - Xmin) / (Xmax - Xmin)

**Standardization:**

Standardization transforms values so that they have approximately zero mean and unit standard deviation.

Formula:

Z = (X - Mean) / Standard Deviation

**Example:**

```python
from sklearn.preprocessing import MinMaxScaler, StandardScaler
import numpy as np

data = np.array([[10], [20], [30], [40], [50]])

normalizer = MinMaxScaler()
standardizer = StandardScaler()

print(normalizer.fit_transform(data))
print(standardizer.fit_transform(data))
```

### 8. Applications of Data Cleaning

- Preparing datasets for analysis.
- Improving data quality.
- Removing inconsistent records.
- Improving Machine Learning model performance.
- Preparing business and customer datasets.
- Improving the accuracy of statistical results.

---

## Practical Work

- Created datasets containing missing values.
- Identified missing values using Pandas.
- Handled missing values using mean and other methods.
- Removed duplicate records.
- Detected outliers using the IQR method.
- Converted data types using Pandas.
- Practiced normalization and standardization.
- Explored data preprocessing techniques.

## Key Learnings

- Understood the importance of data quality.
- Learned how to identify and handle missing values.
- Practiced removing duplicate records.
- Understood outlier detection techniques.
- Learned data type conversion.
- Understood normalization and standardization.
- Learned how data cleaning prepares datasets for Machine Learning.

## Challenges Faced

- Choosing suitable methods for missing values.
- Identifying unusual values in datasets.
- Understanding the IQR formula.
- Converting columns into appropriate data types.
- Understanding the difference between normalization and standardization.

## Conclusion

Day 09 focused on Data Cleaning and Preprocessing. I learned how to identify missing values, remove duplicate records, detect outliers, convert data types, and apply normalization and standardization techniques.

Data cleaning is an essential step in Data Analytics and Machine Learning because the quality of input data directly affects the reliability of analysis and model performance.

## Next Day Goals

- Introduction to Exploratory Data Analysis (EDA).
- Understanding Dataset Structure.
- Descriptive Statistical Analysis.
- Univariate and Bivariate Analysis.
- Identifying Patterns and Relationships in Data.

---

**Training Diary: Day 09**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

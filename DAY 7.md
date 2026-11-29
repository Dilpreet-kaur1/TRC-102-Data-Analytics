
# Day 07 - Introduction to Pandas

## Topics Covered

### 1. Introduction to Pandas

Pandas is an open-source Python library used for data manipulation, analysis, and handling structured datasets. It provides powerful data structures such as Series and DataFrame to organize and analyze data efficiently.

**Key Features:**
- Handles structured and tabular data.
- Supports data cleaning and preprocessing.
- Provides easy data filtering and manipulation.
- Handles missing values.
- Supports CSV and Excel file operations.
- Works efficiently with NumPy.

### 2. Installing and Importing Pandas

Pandas can be installed using the following command:

```bash
pip install pandas
```

Importing Pandas:

```python
import pandas as pd

print(pd.__version__)
```

### 3. Understanding Pandas Series

A Series is a one-dimensional labelled array capable of storing different types of data.

**Example:**

```python
import pandas as pd

data = [10, 20, 30, 40, 50]

series = pd.Series(data)

print(series)
```

**Output:**

```text
0    10
1    20
2    30
3    40
4    50
dtype: int64
```

### 4. Understanding Pandas DataFrame

A DataFrame is a two-dimensional tabular data structure consisting of rows and columns.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 88]
}

df = pd.DataFrame(data)

print(df)
```

**Output:**

```text
     Name  Age  Marks
0    Aman   21     85
1   Rahul   22     90
2  Simran   20     88
```

### 5. Reading Data from CSV Files

Pandas allows users to read datasets directly from CSV files.

**Example:**

```python
import pandas as pd

df = pd.read_csv("data.csv")

print(df)
```

The `read_csv()` function loads CSV data into a DataFrame.

### 6. Important DataFrame Functions

Some commonly used Pandas functions are:

- `head()` – Displays the first five rows.
- `tail()` – Displays the last five rows.
- `info()` – Provides information about the dataset.
- `describe()` – Displays statistical information.
- `shape` – Returns the number of rows and columns.
- `columns` – Displays column names.
- `dtypes` – Displays data types of columns.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran'],
    'Age': [21, 22, 20],
    'Marks': [85, 90, 88]
}

df = pd.DataFrame(data)

print(df.head())
print(df.shape)
print(df.columns)
print(df.describe())
```

### 7. Selecting Columns and Rows

Pandas provides different methods to access specific rows and columns.

**Selecting a Column:**

```python
print(df['Name'])
```

**Using loc:**

The `loc[]` function selects rows and columns using labels.

```python
print(df.loc[0])
```

**Using iloc:**

The `iloc[]` function selects rows and columns using integer positions.

```python
print(df.iloc[0])
```

### 8. Basic DataFrame Operations

Pandas supports various operations to manipulate datasets.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran'],
    'Marks': [85, 90, 88]
}

df = pd.DataFrame(data)

print(df['Marks'].mean())
print(df['Marks'].max())
print(df['Marks'].min())
```

### 9. Applications of Pandas

- Data cleaning and preprocessing.
- Handling large datasets.
- Data filtering and sorting.
- Exploratory Data Analysis (EDA).
- Statistical analysis.
- Preparing datasets for Machine Learning.

---

## Practical Work

- Installed and imported the Pandas library.
- Created Pandas Series and DataFrames.
- Practiced reading CSV datasets.
- Explored DataFrame properties and functions.
- Accessed specific rows and columns.
- Performed basic statistical operations.
- Understood the importance of Pandas in data analysis.

## Key Learnings

- Understood the fundamentals of Pandas.
- Learned the difference between Series and DataFrame.
- Learned how to create and manipulate DataFrames.
- Practiced loading datasets from CSV files.
- Explored important DataFrame functions.
- Understood how Pandas helps in data analysis.

## Challenges Faced

- Understanding the difference between Series and DataFrame.
- Reading datasets from external files.
- Accessing specific rows and columns.
- Understanding the use of loc[] and iloc[].
- Exploring different DataFrame functions.

## Conclusion

Day 07 focused on the introduction to Pandas and its importance in Data Analytics. I learned how to create Series and DataFrames, read CSV files, access specific data, and perform basic operations.

Pandas is an essential library for handling structured datasets and performing data manipulation, which forms an important foundation for Exploratory Data Analysis and Machine Learning.

## Next Day Goals

- Data Manipulation using Pandas.
- Data Selection and Filtering.
- Sorting and Grouping Data.
- Adding and Removing Columns.
- Handling Missing Values.

---

**Training Diary: Day 07**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

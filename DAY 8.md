
# Day 08 - Data Manipulation using Pandas

## Topics Covered

### 1. Introduction to Data Manipulation

Data manipulation is the process of organizing, modifying, cleaning, and transforming raw data into a structured format for analysis.

Pandas provides several functions to manipulate datasets efficiently.

**Key Operations:**
- Selecting and filtering data.
- Adding and deleting columns.
- Sorting records.
- Grouping data.
- Handling duplicate values.
- Modifying existing data.

### 2. Selecting Data from DataFrames

Pandas provides different methods to select specific rows and columns.

**Selecting a Single Column:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran', 'Priya'],
    'Age': [21, 22, 20, 23],
    'Marks': [85, 90, 88, 95]
}

df = pd.DataFrame(data)

print(df['Name'])
```

**Selecting Multiple Columns:**

```python
print(df[['Name', 'Marks']])
```

### 3. Filtering Data

Filtering is used to extract records that satisfy specific conditions.

**Example:**

```python
import pandas as pd

data = {
    'Name': ['Aman', 'Rahul', 'Simran', 'Priya'],
    'Marks': [85, 90, 88, 95]
}

df = pd.DataFrame(data)

result = df[df['Marks'] > 88]

print(result)
```

**Output:**

```text
    Name  Marks
1  Rahul     90
3  Priya     95
```

### 4. Sorting Data

The `sort_values()` function is used to arrange records in ascending or descending order.

**Example:**

```python
df = df.sort_values(by='Marks', ascending=False)

print(df)
```

- `ascending=True` – Sorts in ascending order.
- `ascending=False` – Sorts in descending order.

### 5. Adding and Removing Columns

Pandas allows users to add new columns and remove unnecessary columns.

**Adding a Column:**

```python
df['Result'] = ['Pass', 'Pass', 'Pass', 'Pass']

print(df)
```

**Removing a Column:**

```python
df = df.drop('Age', axis=1)

print(df)
```

### 6. Grouping Data

The `groupby()` function is used to group records based on common values and perform aggregate operations.

**Example:**

```python
import pandas as pd

data = {
    'Department': ['IT', 'CSE', 'IT', 'CSE'],
    'Salary': [30000, 40000, 35000, 45000]
}

df = pd.DataFrame(data)

result = df.groupby('Department')['Salary'].mean()

print(result)
```

**Output:**

```text
Department
CSE    42500.0
IT     32500.0
```

### 7. Handling Duplicate Values

Duplicate records can affect the accuracy of data analysis. Pandas provides functions to identify and remove duplicates.

**Important Functions:**

- `duplicated()` – Identifies duplicate records.
- `drop_duplicates()` – Removes duplicate records.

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

### 8. Applying Functions to Data

The `apply()` function allows users to apply custom functions to rows or columns.

**Example:**

```python
import pandas as pd

df = pd.DataFrame({
    'Marks': [40, 55, 70, 85]
})

df['Updated_Marks'] = df['Marks'].apply(lambda x: x + 5)

print(df)
```

### 9. Merging and Combining DataFrames

Pandas provides functions to combine information from multiple datasets.

**Important Functions:**

- `merge()` – Combines DataFrames using common columns.
- `concat()` – Combines DataFrames along rows or columns.
- `join()` – Combines DataFrames using their indexes.

**Example:**

```python
import pandas as pd

df1 = pd.DataFrame({
    'ID': [1, 2],
    'Name': ['Aman', 'Rahul']
})

df2 = pd.DataFrame({
    'ID': [1, 2],
    'Marks': [85, 90]
})

result = pd.merge(df1, df2, on='ID')

print(result)
```

### 10. Applications of Data Manipulation

- Organizing raw datasets.
- Preparing data for visualization.
- Removing unnecessary records.
- Summarizing business information.
- Preparing datasets for Machine Learning.
- Analyzing customer and sales data.

---

## Practical Work

- Practiced selecting specific rows and columns.
- Applied conditional filtering to datasets.
- Sorted records in ascending and descending order.
- Added and removed DataFrame columns.
- Grouped data using the groupby() function.
- Identified and removed duplicate records.
- Applied custom functions using apply().
- Combined multiple DataFrames using merge() and concat().

## Key Learnings

- Understood the importance of data manipulation.
- Learned different data selection and filtering techniques.
- Practiced sorting and grouping datasets.
- Learned how to modify DataFrames.
- Understood duplicate removal techniques.
- Explored methods for combining multiple datasets.
- Improved practical knowledge of Pandas.

## Challenges Faced

- Applying multiple filtering conditions.
- Understanding the groupby() function.
- Selecting the correct axis while deleting columns.
- Understanding the difference between merge(), concat(), and join().
- Applying custom functions to DataFrame columns.

## Conclusion

Day 08 focused on Data Manipulation using Pandas. I learned how to select, filter, sort, group, modify, and combine datasets using different Pandas functions.

These operations are essential for preparing clean and structured datasets before performing Exploratory Data Analysis and developing Machine Learning models.

## Next Day Goals

- Introduction to Data Cleaning.
- Handling Missing Values.
- Identifying and Removing Duplicate Records.
- Detecting Outliers.
- Data Type Conversion.
- Data Preprocessing Techniques.

---

**Training Diary: Day 08**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

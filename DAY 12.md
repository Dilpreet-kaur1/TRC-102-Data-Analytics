
# Day 12 - Data Visualization using Seaborn

## Topics Covered

### 1. Introduction to Seaborn
Seaborn is a Python data visualization library built on top of Matplotlib. It is used to create attractive and informative statistical graphs.

It works well with Pandas DataFrames and makes complex visualizations easier to create.

**Features of Seaborn:**
- Provides attractive default styles and color palettes.
- Supports statistical data visualization.
- Works directly with Pandas DataFrames.
- Helps identify patterns and relationships.
- Supports different types of statistical plots.

**Installation:**
```python
pip install seaborn
```

**Importing Libraries:**
```python
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
```

### 2. Loading a Dataset
Seaborn provides built-in datasets that can be used for practicing data visualization.

**Example:**
```python
import seaborn as sns

df = sns.load_dataset("tips")

print(df.head())
```

The Tips dataset contains information about restaurant bills and tips.

### 3. Scatter Plot
A scatter plot is used to show the relationship between two numerical variables.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

sns.scatterplot(data=df, x="total_bill", y="tip")
plt.title("Total Bill vs Tip")
plt.show()
```

**Use:**
- Identifying relationships between variables.
- Understanding data patterns.
- Detecting possible outliers.

### 4. Line Plot
A line plot is used to represent trends and changes in numerical data.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("flights")

sns.lineplot(data=df, x="year", y="passengers")
plt.title("Yearly Passenger Trend")
plt.show()
```

**Use:** To analyze trends over time.

### 5. Bar Plot
A bar plot displays the average or another estimated value of a numerical variable for different categories.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

sns.barplot(data=df, x="day", y="total_bill")
plt.title("Average Bill by Day")
plt.show()
```

**Use:** Comparing numerical values across different categories.

### 6. Count Plot
A count plot displays the number of observations in each category.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

sns.countplot(data=df, x="day")
plt.title("Number of Records by Day")
plt.show()
```

**Use:** Understanding the frequency of categorical values.

### 7. Histogram and KDE Plot
A histogram shows the frequency distribution of numerical data.

A KDE (Kernel Density Estimate) plot shows a smoothed representation of the distribution.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

sns.histplot(data=df, x="total_bill", kde=True)
plt.title("Distribution of Total Bills")
plt.show()
```

**Use:**
- Understanding data distribution.
- Identifying skewness.
- Observing concentration of values.

### 8. Box Plot
A box plot represents the distribution of numerical data using quartiles.

It displays:
- Minimum value (excluding outliers).
- First Quartile (Q1).
- Median (Q2).
- Third Quartile (Q3).
- Maximum value (excluding outliers).
- Possible outliers.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

sns.boxplot(data=df, x="day", y="total_bill")
plt.title("Bill Distribution by Day")
plt.show()
```

**Use:** Identifying outliers and comparing distributions.

### 9. Heatmap
A heatmap represents numerical values using different colors.

It is commonly used to visualize correlation between numerical variables.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("tips")

corr = df.select_dtypes(include="number").corr()

sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()
```

**Use:**
- Understanding correlation between variables.
- Finding strong relationships.
- Supporting feature selection in Machine Learning.

### 10. Pair Plot
A pair plot displays relationships between multiple numerical variables in a dataset.

It creates scatter plots for pairs of variables and distribution plots along the diagonal.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

df = sns.load_dataset("iris")

sns.pairplot(df, hue="species")
plt.show()
```

**Use:**
- Exploring relationships between multiple variables.
- Comparing different categories.
- Understanding patterns in datasets.

### 11. Styling and Color Palettes
Seaborn provides different themes and color palettes to improve graph appearance.

**Example:**
```python
import seaborn as sns
import matplotlib.pyplot as plt

sns.set_theme(style="whitegrid", palette="deep")

df = sns.load_dataset("tips")

sns.barplot(data=df, x="day", y="tip")
plt.title("Tips by Day")
plt.show()
```

Common Seaborn styles:
- `darkgrid`
- `whitegrid`
- `dark`
- `white`
- `ticks`

### 12. Difference Between Matplotlib and Seaborn

| Matplotlib | Seaborn |
|---|---|
| General-purpose plotting library. | Statistical data visualization library. |
| Requires more manual customization. | Provides attractive default styles. |
| Works with different data structures. | Integrates well with Pandas DataFrames. |
| Suitable for detailed plot customization. | Suitable for statistical visualization. |
| Provides low-level plotting control. | Provides high-level plotting functions. |

### 13. Applications of Seaborn
- Exploratory Data Analysis (EDA).
- Statistical data analysis.
- Correlation analysis.
- Identifying outliers.
- Comparing different categories.
- Visualizing Machine Learning datasets.
- Understanding relationships between variables.

## Practical Work

1. Installed and imported the Seaborn library.
2. Loaded built-in datasets using Seaborn.
3. Created scatter plots and line plots.
4. Practiced bar plots and count plots.
5. Created histograms with KDE curves.
6. Used box plots to identify outliers.
7. Created correlation heatmaps.
8. Used pair plots to visualize relationships between multiple variables.
9. Practiced applying different themes and color palettes.

## Key Learnings

- Understood the purpose of the Seaborn library.
- Learned how to create statistical visualizations.
- Practiced different types of plots.
- Understood how to visualize correlation using heatmaps.
- Learned how to identify patterns and outliers.
- Understood the difference between Matplotlib and Seaborn.

## Challenges Faced

- Understanding which plot is suitable for different datasets.
- Interpreting correlation heatmaps.
- Understanding the difference between bar plots and count plots.
- Customizing plots using themes and color palettes.
- Interpreting pair plots with multiple variables.

## Conclusion

Day 12 helped me understand statistical data visualization using Seaborn. I practiced creating scatter plots, line plots, bar plots, histograms, box plots, heatmaps, and pair plots. These visualizations are useful for Exploratory Data Analysis (EDA), understanding relationships between variables, and identifying patterns in datasets.

## Next Day Goals

- Learn SQL fundamentals.
- Understand databases and tables.
- Practice SQL commands.
- Learn how to retrieve and filter data using SQL queries.

---

**Training Diary: Day 12**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

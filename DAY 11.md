
# Day 11 - Data Visualization using Matplotlib

## Topics Covered

### 1. Introduction to Data Visualization
Data Visualization is the process of representing data in graphical or visual formats such as charts, graphs, and plots.

It helps us understand complex datasets, identify patterns, compare values, and communicate insights easily.

**Importance of Data Visualization:**
- Makes complex data easier to understand.
- Helps identify trends and patterns.
- Makes comparison between different values easier.
- Helps detect unusual values and outliers.
- Supports better decision-making.

### 2. Introduction to Matplotlib
Matplotlib is a popular Python library used to create static, animated, and interactive visualizations.

It is mainly used for creating different types of charts and graphs.

**Installation:**
```python
pip install matplotlib
```

**Importing Matplotlib:**
```python
import matplotlib.pyplot as plt
```

Here, `pyplot` is a module of Matplotlib that provides functions for creating graphs.

### 3. Line Chart
A line chart is used to display trends and changes in data over time.

**Example:**
```python
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May"]
sales = [100, 150, 120, 180, 220]

plt.plot(months, sales, marker='o')
plt.title("Monthly Sales")
plt.xlabel("Months")
plt.ylabel("Sales")
plt.show()
```

**Use:** To represent monthly sales, temperature changes, and stock trends.

### 4. Bar Chart
A bar chart is used to compare values across different categories.

**Example:**
```python
import matplotlib.pyplot as plt

subjects = ["Python", "Java", "C++", "SQL"]
marks = [85, 75, 90, 80]

plt.bar(subjects, marks)
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.show()
```

**Use:** Comparing student marks, product sales, and category-wise performance.

### 5. Histogram
A histogram represents the frequency distribution of numerical data.

It divides data into intervals called bins.

**Example:**
```python
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 65, 70, 75, 80, 85, 90]

plt.hist(marks, bins=5, edgecolor='black')
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()
```

**Use:** Understanding the distribution of marks, age groups, and salaries.

### 6. Pie Chart
A pie chart represents data as parts of a whole using circular slices.

**Example:**
```python
import matplotlib.pyplot as plt

labels = ["Python", "Java", "C++", "SQL"]
values = [40, 25, 20, 15]

plt.pie(values, labels=labels, autopct='%1.1f%%')
plt.title("Programming Language Preferences")
plt.show()
```

**Use:** Showing market share, budget distribution, and survey results.

### 7. Scatter Plot
A scatter plot displays the relationship between two numerical variables using points.

**Example:**
```python
import matplotlib.pyplot as plt

hours = [1, 2, 3, 4, 5, 6]
marks = [35, 40, 50, 60, 75, 85]

plt.scatter(hours, marks)
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.show()
```

**Use:** Finding relationships between variables, such as study hours and exam marks.

### 8. Adding Titles, Labels and Legends
Matplotlib provides different functions to make graphs more understandable.

- `plt.title()` – Adds a title to the graph.
- `plt.xlabel()` – Adds a label to the X-axis.
- `plt.ylabel()` – Adds a label to the Y-axis.
- `plt.legend()` – Displays the legend.
- `plt.grid()` – Adds grid lines.
- `plt.show()` – Displays the graph.
- `plt.savefig()` – Saves the graph as an image.

**Example:**
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 30, 25]

plt.plot(x, y, label="Sales", marker='o')
plt.title("Sales Performance")
plt.xlabel("Days")
plt.ylabel("Sales")
plt.legend()
plt.grid()
plt.show()
```

### 9. Subplots in Matplotlib
Subplots allow us to display multiple graphs in a single figure.

**Example:**
```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [10, 20, 15, 25]

plt.subplot(1, 2, 1)
plt.plot(x, y)
plt.title("Line Chart")

plt.subplot(1, 2, 2)
plt.bar(x, y)
plt.title("Bar Chart")

plt.tight_layout()
plt.show()
```

### 10. Applications of Matplotlib
- Sales and business performance analysis.
- Student performance visualization.
- Financial data analysis.
- Scientific research.
- Machine Learning data visualization.
- Understanding trends and patterns in datasets.

## Practical Work

1. Installed and imported the Matplotlib library.
2. Created line charts to represent trends.
3. Created bar charts to compare categories.
4. Created histograms to understand data distribution.
5. Created pie charts to show percentage distribution.
6. Created scatter plots to understand relationships.
7. Added titles, labels, legends, and grid lines.
8. Practiced displaying multiple charts using subplots.

## Key Learnings

- Understood the concept and importance of data visualization.
- Learned how to use Matplotlib in Python.
- Practiced creating different types of charts.
- Learned how to customize graphs using titles and labels.
- Understood how visualization helps in data analysis.

## Challenges Faced

- Understanding which chart is suitable for different types of data.
- Managing axis labels and graph titles.
- Adjusting graph layout and appearance.
- Understanding the difference between histograms and bar charts.

## Conclusion

Day 11 helped me understand how to visualize data using Matplotlib. I learned to create different types of graphs, including line charts, bar charts, histograms, pie charts, and scatter plots. These visualizations help convert raw data into meaningful information and make data analysis easier.

## Next Day Goals

- Learn Seaborn library.
- Understand advanced data visualization.
- Create attractive statistical graphs.
- Practice heatmaps and pair plots.

---

**Training Diary: Day 11**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

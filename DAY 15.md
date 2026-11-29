
# Day 15 - Statistics for Data Analytics

## Topics Covered

### 1. Introduction to Statistics
Statistics is the branch of mathematics that deals with collecting, organizing, analyzing, interpreting, and presenting data.

In Data Analytics and Machine Learning, statistics helps us understand datasets, identify patterns, and make decisions based on data.

**Importance of Statistics:**
- Helps summarize large datasets.
- Identifies trends and patterns.
- Helps understand relationships between variables.
- Supports data-driven decision-making.
- Provides a foundation for Machine Learning algorithms.

### 2. Types of Statistics

Statistics is mainly divided into two types:

**A. Descriptive Statistics**

Descriptive statistics is used to summarize and describe the main features of a dataset.

Examples:
- Mean
- Median
- Mode
- Range
- Variance
- Standard Deviation

**B. Inferential Statistics**

Inferential statistics uses sample data to make conclusions or predictions about a larger population.

Examples:
- Hypothesis testing.
- Confidence intervals.
- Regression analysis.
- Statistical significance testing.

### 3. Population and Sample

**Population:**
A population is the complete group of individuals or observations being studied.

**Sample:**
A sample is a smaller subset selected from the population for analysis.

**Example:**

If a college has 5,000 students:
- Population = All 5,000 students.
- Sample = 500 selected students.

**Difference:**

| Population | Sample |
|---|---|
| Entire group of interest. | Part of the population. |
| Usually larger in size. | Usually smaller in size. |
| Described using parameters. | Described using statistics. |

### 4. Measures of Central Tendency

Measures of central tendency describe the center or typical value of a dataset.

There are three main measures:

**A. Mean**

Mean is the average of all observations.

Formula:

Mean = Sum of all observations / Number of observations

Example:

Data = 10, 20, 30, 40, 50

Mean = (10 + 20 + 30 + 40 + 50) / 5

Mean = 150 / 5 = 30

Python Example:
```python
import numpy as np

data = [10, 20, 30, 40, 50]

print("Mean:", np.mean(data))
```

**Output:**
```text
Mean: 30.0
```

**B. Median**

Median is the middle value of a dataset after arranging the observations in ascending or descending order.

Example:

Data = 10, 20, 30, 40, 50

Median = 30

For an even number of observations, the median is the average of the two middle values.

Python Example:
```python
import numpy as np

data = [10, 20, 30, 40, 50]

print("Median:", np.median(data))
```

**Output:**
```text
Median: 30.0
```

**C. Mode**

Mode is the value that occurs most frequently in a dataset.

Example:

Data = 10, 20, 20, 30, 40

Mode = 20

Python Example:
```python
from scipy import stats

data = [10, 20, 20, 30, 40]

print("Mode:", stats.mode(data, keepdims=False).mode)
```

**Output:**
```text
Mode: 20
```

### 5. Measures of Dispersion

Measures of dispersion describe how spread out or scattered the data values are.

**A. Range**

Range is the difference between the maximum and minimum values.

Formula:

Range = Maximum Value - Minimum Value

Example:

Data = 10, 20, 30, 40, 50

Range = 50 - 10 = 40

**B. Variance**

Variance measures how far the observations are spread from the mean.

Population Variance Formula:

Variance = Sum of squared deviations from mean / Number of observations

**C. Standard Deviation**

Standard deviation measures the amount of variation or spread in a dataset.

Formula:

Standard Deviation = Square Root of Variance

A low standard deviation indicates that values are close to the mean, while a high standard deviation indicates greater spread.

Python Example:
```python
import numpy as np

data = [10, 20, 30, 40, 50]

print("Range:", np.max(data) - np.min(data))
print("Variance:", np.var(data))
print("Standard Deviation:", np.std(data))
```

**Output:**
```text
Range: 40
Variance: 200.0
Standard Deviation: 14.1421356237
```

Note: NumPy uses population variance and standard deviation by default (`ddof=0`).

### 6. Quartiles and Percentiles

**Quartiles:**

Quartiles divide an ordered dataset into four equal parts.

- Q1: First quartile (25th percentile).
- Q2: Second quartile (50th percentile or median).
- Q3: Third quartile (75th percentile).

**Interquartile Range (IQR):**

IQR measures the spread of the middle 50% of the data.

Formula:

IQR = Q3 - Q1

**Percentiles:**

Percentiles divide data into 100 equal parts.

For example, the 90th percentile indicates the value below which approximately 90% of observations fall.

Python Example:
```python
import numpy as np

data = [10, 20, 30, 40, 50, 60, 70]

print("Q1:", np.percentile(data, 25))
print("Q2:", np.percentile(data, 50))
print("Q3:", np.percentile(data, 75))
```

### 7. Introduction to Probability

Probability is the branch of mathematics that measures the likelihood of an event occurring.

Its value ranges from 0 to 1.

- 0 = Impossible event.
- 1 = Certain event.
- 0.5 = Equal chance of occurrence and non-occurrence.

**Formula:**

Probability of Event A = Number of Favorable Outcomes / Total Number of Possible Outcomes

Example:

When a fair dice is rolled, the probability of getting 4 is:

P(4) = 1/6

### 8. Types of Probability

**A. Theoretical Probability**

Calculated using the possible outcomes of an experiment.

Example:

Probability of getting heads when tossing a fair coin = 1/2.

**B. Experimental Probability**

Calculated using actual observations or repeated experiments.

Formula:

Experimental Probability = Number of times an event occurs / Total number of trials

**C. Conditional Probability**

Conditional probability is the probability of an event occurring when another event has already occurred.

Formula:

P(A|B) = P(A ∩ B) / P(B), where P(B) > 0.

### 9. Types of Data Distribution

A probability distribution describes how values of a random variable are distributed.

**A. Normal Distribution**

A normal distribution is a continuous probability distribution that has a bell-shaped curve.

Characteristics:
- Symmetrical around the mean.
- Mean, median, and mode are equal.
- Most values are concentrated around the mean.

**B. Binomial Distribution**

A binomial distribution represents the number of successes in a fixed number of independent trials, each having two possible outcomes.

Example: Number of heads in 10 coin tosses.

**C. Uniform Distribution**

In a uniform distribution, all possible outcomes have equal probability over the specified range.

Example: Rolling a fair dice.

### 10. Correlation

Correlation measures the strength and direction of the relationship between two variables.

The correlation coefficient ranges from -1 to +1.

**Types of Correlation:**

- Positive Correlation: Both variables increase or decrease together.
- Negative Correlation: One variable increases while the other decreases.
- Zero Correlation: No linear relationship is observed.

**Examples:**
- Positive: Study hours and marks.
- Negative: Product price and demand, in many situations.
- Zero: Two variables with no meaningful linear relationship.

Python Example:
```python
import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5],
    "Marks": [35, 45, 55, 70, 85]
}

df = pd.DataFrame(data)

print(df.corr())
```

### 11. Covariance

Covariance measures how two variables change together.

Types:
- Positive Covariance: Variables tend to move in the same direction.
- Negative Covariance: Variables tend to move in opposite directions.
- Zero Covariance: No linear co-movement is indicated.

**Difference Between Correlation and Covariance:**

| Covariance | Correlation |
|---|---|
| Measures how two variables change together. | Measures strength and direction of a linear relationship. |
| Value is not limited to a fixed range. | Value ranges from -1 to +1. |
| Affected by the scale of variables. | Standardized and unit-free. |

### 12. Hypothesis Testing

Hypothesis testing is a statistical method used to make decisions about a population based on sample data.

**Two Main Hypotheses:**

**A. Null Hypothesis (H0)**

It represents the assumption that there is no significant effect, difference, or relationship.

**B. Alternative Hypothesis (H1)**

It represents the assumption that a significant effect, difference, or relationship exists.

**Important Terms:**

- Significance Level (α): The threshold for deciding whether a result is statistically significant.
- P-value: The probability, assuming the null hypothesis is true, of obtaining a result at least as extreme as the observed result.
- Type I Error: Rejecting a true null hypothesis.
- Type II Error: Failing to reject a false null hypothesis.

A common significance level is 0.05.

### 13. Statistical Analysis using Pandas

Pandas provides useful functions for calculating statistical values.

**Example:**
```python
import pandas as pd

data = {
    "Marks": [75, 80, 85, 90, 95]
}

df = pd.DataFrame(data)

print("Mean:", df["Marks"].mean())
print("Median:", df["Marks"].median())
print("Minimum:", df["Marks"].min())
print("Maximum:", df["Marks"].max())
print("Standard Deviation:", df["Marks"].std())
print("Variance:", df["Marks"].var())
```

**Use:** Summarizing and analyzing numerical datasets.

### 14. Applications of Statistics in Data Analytics and Machine Learning

- Understanding and summarizing datasets.
- Detecting unusual values and outliers.
- Analyzing relationships between variables.
- Supporting feature selection.
- Evaluating Machine Learning models.
- Making predictions using statistical methods.
- Supporting business decision-making.

## Practical Work

1. Studied the fundamentals of Statistics.
2. Understood descriptive and inferential statistics.
3. Practiced mean, median, and mode calculations.
4. Calculated range, variance, and standard deviation.
5. Studied quartiles, percentiles, and IQR.
6. Understood basic probability concepts.
7. Learned different types of probability distributions.
8. Practiced correlation and covariance analysis.
9. Studied hypothesis testing and its important terms.
10. Performed statistical calculations using NumPy and Pandas.

## Key Learnings

- Understood the importance of statistics in data analysis.
- Learned measures of central tendency.
- Understood measures of dispersion.
- Learned how probability works.
- Studied different probability distributions.
- Understood correlation and covariance.
- Learned the basics of hypothesis testing.
- Practiced statistical calculations using Python libraries.

## Challenges Faced

- Understanding the difference between mean, median, and mode.
- Calculating variance and standard deviation.
- Understanding probability distributions.
- Interpreting positive and negative correlation.
- Understanding null and alternative hypotheses.
- Applying statistical formulas to real datasets.

## Conclusion

Day 15 helped me understand the fundamental concepts of Statistics used in Data Analytics and Machine Learning. I learned measures of central tendency, dispersion, probability, distributions, correlation, covariance, and hypothesis testing. I also practiced statistical calculations using Python libraries such as NumPy, Pandas, and SciPy.

These statistical concepts provide a strong foundation for analyzing datasets and building Machine Learning models.

## Next Day Goals

- Learn the fundamentals of Machine Learning.
- Understand the working of Machine Learning.
- Study different types of Machine Learning.
- Understand the Machine Learning workflow.
- Explore real-world applications of Machine Learning.

---

**Training Diary: Day 15**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed


# Day 06 - NumPy Arrays and Operations

## Topics Covered

### 1. NumPy Array Indexing

Array indexing is used to access individual elements from a NumPy array using their positions.

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[2])
print(arr[-1])
```

**Output:**
```text
10
30
50
```

### 2. Array Slicing

Array slicing is used to extract a specific portion of an array.

**Syntax:**

```python
array[start:stop:step]
```

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4])
print(arr[:3])
print(arr[::2])
```

**Output:**
```text
[20 30 40]
[10 20 30]
[10 30 50]
```

### 3. Two-Dimensional Array Indexing

Two-dimensional arrays use row and column indexing to access elements.

**Example:**

```python
import numpy as np

arr = np.array([[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]])

print(arr[0, 1])
print(arr[1, 2])
```

**Output:**
```text
2
6
```

### 4. Array Reshaping

Reshaping changes the dimensions of an array without changing its elements.

**Example:**

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6])

new_arr = arr.reshape(2, 3)

print(new_arr)
```

**Output:**
```text
[[1 2 3]
 [4 5 6]]
```

### 5. Array Joining

Joining combines two or more arrays into a single array.

**Example:**

```python
import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

result = np.concatenate((a, b))

print(result)
```

**Output:**
```text
[1 2 3 4 5 6]
```

### 6. Array Splitting

Splitting divides an array into multiple smaller arrays.

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50, 60])

result = np.split(arr, 3)

print(result)
```

**Output:**
```text
[array([10, 20]), array([30, 40]), array([50, 60])]
```

### 7. Mathematical and Statistical Operations

NumPy provides built-in functions to perform mathematical and statistical calculations.

**Important Functions:**

- `np.sum()` – Calculates the sum of elements.
- `np.mean()` – Calculates the average.
- `np.median()` – Finds the middle value.
- `np.min()` – Returns the minimum value.
- `np.max()` – Returns the maximum value.
- `np.std()` – Calculates standard deviation.
- `np.var()` – Calculates variance.

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print("Sum:", np.sum(arr))
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Minimum:", np.min(arr))
print("Maximum:", np.max(arr))
```

### 8. Broadcasting in NumPy

Broadcasting allows NumPy to perform operations between arrays of different shapes when their dimensions are compatible.

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30])

result = arr + 5

print(result)
```

**Output:**
```text
[15 25 35]
```

### 9. Applications of NumPy

- Data manipulation and preprocessing.
- Statistical calculations.
- Scientific computing.
- Matrix operations.
- Machine Learning algorithms.
- Handling large numerical datasets.

---

## Practical Work

- Practiced NumPy array indexing and slicing.
- Accessed elements from one-dimensional and two-dimensional arrays.
- Performed array reshaping operations.
- Combined arrays using concatenation.
- Divided arrays using splitting functions.
- Performed mathematical and statistical calculations.
- Explored broadcasting in NumPy.

## Key Learnings

- Learned how to access and extract array elements.
- Understood array slicing techniques.
- Learned how to reshape arrays into different dimensions.
- Understood array joining and splitting.
- Practiced statistical operations using NumPy.
- Understood the concept of broadcasting.

## Challenges Faced

- Understanding indexing in multidimensional arrays.
- Applying correct slicing ranges.
- Reshaping arrays with compatible dimensions.
- Understanding broadcasting rules.
- Performing operations on multidimensional arrays.

## Conclusion

Day 06 focused on advanced NumPy array operations. I learned indexing, slicing, reshaping, joining, splitting, and statistical calculations.

These operations are important for efficient data manipulation and preprocessing, which are essential steps in Data Analytics and Machine Learning.

## Next Day Goals

- Introduction to Pandas.
- Understanding Series and DataFrames.
- Creating Pandas objects.
- Reading datasets using Pandas.
- Exploring basic DataFrame operations.

---

**Training Diary: Day 06**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

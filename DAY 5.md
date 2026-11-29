
# Day 05 - Introduction to NumPy

## Topics Covered

### 1. Introduction to NumPy

NumPy (Numerical Python) is a Python library used for numerical computing. It provides support for large, multidimensional arrays and matrices along with mathematical functions to perform operations on them.

**Key Features:**
- Supports multidimensional arrays.
- Performs fast mathematical operations.
- Provides memory-efficient data storage.
- Supports linear algebra operations.
- Useful for scientific computing and data analysis.

### 2. Installing and Importing NumPy

NumPy can be installed using the following command:

```bash
pip install numpy
```

Importing NumPy into Python:

```python
import numpy as np

print(np.__version__)
```

### 3. Creating NumPy Arrays

NumPy arrays are used to store multiple values of the same data type.

**Example:**

```python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])

print(arr)
```

**Output:**
```text
[10 20 30 40 50]
```

### 4. Types of NumPy Arrays

**1. One-Dimensional Array**

```python
arr = np.array([1, 2, 3, 4])
print(arr)
```

**2. Two-Dimensional Array**

```python
arr = np.array([[1, 2], [3, 4]])
print(arr)
```

**3. Three-Dimensional Array**

```python
arr = np.array([[[1, 2], [3, 4]]])
print(arr)
```

### 5. Important NumPy Array Functions

- `np.zeros()` – Creates an array filled with zeros.
- `np.ones()` – Creates an array filled with ones.
- `np.arange()` – Creates an array with a specified range.
- `np.linspace()` – Creates evenly spaced values.
- `np.eye()` – Creates an identity matrix.

**Example:**

```python
import numpy as np

print(np.zeros(5))
print(np.ones(5))
print(np.arange(1, 6))
print(np.linspace(1, 10, 5))
```

### 6. Array Attributes

NumPy provides several attributes to understand array properties.

- `ndim` – Returns the number of dimensions.
- `shape` – Returns the dimensions of an array.
- `size` – Returns the total number of elements.
- `dtype` – Returns the data type of elements.

**Example:**

```python
import numpy as np

arr = np.array([[1, 2, 3], [4, 5, 6]])

print("Dimensions:", arr.ndim)
print("Shape:", arr.shape)
print("Size:", arr.size)
print("Data Type:", arr.dtype)
```

### 7. Basic Mathematical Operations

NumPy supports mathematical operations directly on arrays.

```python
import numpy as np

a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print(a + b)
print(a - b)
print(a * b)
print(a / b)
```

### 8. Applications of NumPy

- Numerical calculations.
- Scientific computing.
- Data analysis.
- Statistical operations.
- Machine Learning.
- Matrix and linear algebra operations.

---

## Practical Work

- Installed and imported the NumPy library.
- Created one-dimensional and multidimensional arrays.
- Practiced array creation functions.
- Explored NumPy array attributes.
- Performed basic arithmetic operations.
- Understood the importance of NumPy in data analysis.

## Key Learnings

- Understood the fundamentals of NumPy.
- Learned how to create and manipulate arrays.
- Explored different array dimensions.
- Learned important NumPy functions and attributes.
- Performed mathematical operations on arrays.
- Understood how NumPy supports data analytics and machine learning.

## Challenges Faced

- Understanding the difference between Python lists and NumPy arrays.
- Understanding multidimensional array structures.
- Learning different NumPy array creation functions.
- Understanding array dimensions and shapes.

## Conclusion

Day 05 focused on the introduction to NumPy and its importance in numerical computing. I learned how to create arrays, perform mathematical operations, and explore different array attributes.

NumPy provides an efficient foundation for data manipulation, statistical analysis, and machine learning applications.

## Next Day Goals

- NumPy Array Indexing and Slicing.
- Array Reshaping and Joining.
- Array Splitting.
- Advanced Mathematical Operations.

---

**Training Diary: Day 05**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

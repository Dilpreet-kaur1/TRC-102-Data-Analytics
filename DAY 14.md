
# Day 14 - Advanced SQL and Data Analysis

## Topics Covered

### 1. Introduction to Advanced SQL
Advanced SQL is used to perform complex database operations and analyze data from multiple tables.

It helps users combine information, perform calculations, filter records, and extract meaningful insights from large datasets.

**Importance of Advanced SQL:**
- Combines data from multiple tables.
- Helps perform complex queries.
- Supports business and statistical analysis.
- Reduces data duplication.
- Makes data retrieval more efficient.

### 2. Introduction to SQL JOIN
A JOIN operation is used to combine records from two or more tables based on a related column.

Consider two tables:

**Students Table**

| Student_ID | Name | Department_ID |
|---|---|---|
| 1 | Aman | 101 |
| 2 | Rahul | 102 |
| 3 | Simran | 103 |
| 4 | Neha | 101 |

**Departments Table**

| Department_ID | Department_Name |
|---|---|
| 101 | CSE |
| 102 | IT |
| 103 | ECE |

### 3. INNER JOIN
INNER JOIN returns only the records that have matching values in both tables.

**Example:**
```sql
SELECT Students.Name, Departments.Department_Name
FROM Students
INNER JOIN Departments
ON Students.Department_ID = Departments.Department_ID;
```

**Result:**

| Name | Department_Name |
|---|---|
| Aman | CSE |
| Rahul | IT |
| Simran | ECE |
| Neha | CSE |

**Use:** When only matching records from both tables are required.

### 4. LEFT JOIN
LEFT JOIN returns all records from the left table and matching records from the right table.

If there is no match, NULL values are returned for columns from the right table.

**Example:**
```sql
SELECT Students.Name, Departments.Department_Name
FROM Students
LEFT JOIN Departments
ON Students.Department_ID = Departments.Department_ID;
```

**Use:** When all records from the first table are required, even if there is no matching record in the second table.

### 5. RIGHT JOIN
RIGHT JOIN returns all records from the right table and matching records from the left table.

If there is no match, NULL values are returned for columns from the left table.

**Example:**
```sql
SELECT Students.Name, Departments.Department_Name
FROM Students
RIGHT JOIN Departments
ON Students.Department_ID = Departments.Department_ID;
```

**Use:** When all records from the second table are required.

### 6. FULL OUTER JOIN
FULL OUTER JOIN returns all records from both tables.

Matching records are combined, while non-matching records contain NULL values for missing columns.

**Example:**
```sql
SELECT Students.Name, Departments.Department_Name
FROM Students
FULL OUTER JOIN Departments
ON Students.Department_ID = Departments.Department_ID;
```

**Note:** MySQL does not directly support FULL OUTER JOIN. It can be implemented using LEFT JOIN and RIGHT JOIN with UNION.

### 7. CROSS JOIN
CROSS JOIN returns the Cartesian product of two tables.

Each row of the first table is combined with every row of the second table.

**Example:**
```sql
SELECT Students.Name, Departments.Department_Name
FROM Students
CROSS JOIN Departments;
```

**Use:** Generating all possible combinations of records.

### 8. SELF JOIN
A SELF JOIN joins a table with itself.

It is useful when records in the same table are related to each other.

**Example:**
```sql
SELECT A.Name AS Student1,
       B.Name AS Student2
FROM Students A
JOIN Students B
ON A.Department_ID = B.Department_ID
WHERE A.Student_ID < B.Student_ID;
```

**Use:** Comparing records within the same table.

### 9. Subqueries
A subquery is a query written inside another SQL query.

It is also called a nested query.

**Example:**
```sql
SELECT Name, Marks
FROM Students
WHERE Marks > (
    SELECT AVG(Marks)
    FROM Students
);
```

This query displays students whose marks are greater than the average marks.

**Types of Subqueries:**
- Single-row subquery.
- Multiple-row subquery.
- Multiple-column subquery.
- Correlated subquery.

### 10. IN and BETWEEN Operators

**IN Operator:**

Used to match a value with any value in a given list.

```sql
SELECT * FROM Students
WHERE Department_ID IN (101, 103);
```

**BETWEEN Operator:**

Used to select values within a specified range, including both boundary values.

```sql
SELECT * FROM Students
WHERE Marks BETWEEN 70 AND 90;
```

### 11. LIKE Operator
The LIKE operator is used to search for a specific pattern in a column.

Wildcards:
- `%` – Represents zero or more characters.
- `_` – Represents exactly one character.

**Example 1: Names starting with A**
```sql
SELECT * FROM Students
WHERE Name LIKE 'A%';
```

**Example 2: Names ending with a**
```sql
SELECT * FROM Students
WHERE Name LIKE '%a';
```

**Example 3: Names containing 'an'**
```sql
SELECT * FROM Students
WHERE Name LIKE '%an%';
```

### 12. CASE Statement
The CASE statement is used to apply conditional logic in SQL queries.

It works like an IF-ELSE statement.

**Example:**
```sql
SELECT Name, Marks,
CASE
    WHEN Marks >= 90 THEN 'Excellent'
    WHEN Marks >= 75 THEN 'Good'
    WHEN Marks >= 60 THEN 'Average'
    ELSE 'Needs Improvement'
END AS Performance
FROM Students;
```

**Use:** Categorizing records based on conditions.

### 13. SQL String Functions
String functions are used to manipulate text values.

Common functions:

- `UPPER()` – Converts text into uppercase.
- `LOWER()` – Converts text into lowercase.
- `LENGTH()` – Returns the length of a string.
- `CONCAT()` – Combines two or more strings.
- `SUBSTRING()` – Extracts part of a string.
- `TRIM()` – Removes leading and trailing spaces.

**Examples:**
```sql
SELECT UPPER(Name) FROM Students;
```

```sql
SELECT LOWER(Name) FROM Students;
```

```sql
SELECT LENGTH(Name) FROM Students;
```

```sql
SELECT CONCAT(Name, ' - ', Department_ID)
FROM Students;
```

### 14. SQL Date Functions
Date functions are used to work with date and time values.

Common functions in MySQL:

- `NOW()` – Returns current date and time.
- `CURDATE()` – Returns current date.
- `CURTIME()` – Returns current time.
- `YEAR()` – Extracts the year.
- `MONTH()` – Extracts the month.
- `DAY()` – Extracts the day.

**Example:**
```sql
SELECT CURDATE();
```

```sql
SELECT NOW();
```

```sql
SELECT YEAR('2026-11-29');
```

### 15. UNION and UNION ALL
UNION combines the results of two or more SELECT queries and removes duplicate records.

**Example:**
```sql
SELECT Name FROM Students
UNION
SELECT Name FROM Alumni;
```

UNION ALL combines results but keeps duplicate records.

**Example:**
```sql
SELECT Name FROM Students
UNION ALL
SELECT Name FROM Alumni;
```

**Difference:**

| UNION | UNION ALL |
|---|---|
| Removes duplicate records. | Keeps duplicate records. |
| Performs duplicate elimination. | Does not eliminate duplicates. |
| May require more processing. | Generally requires less processing. |

### 16. Views in SQL
A VIEW is a virtual table based on the result of an SQL query.

It helps simplify complex queries and control access to selected data.

**Example:**
```sql
CREATE VIEW HighScorers AS
SELECT Name, Marks
FROM Students
WHERE Marks >= 80;
```

To access the view:

```sql
SELECT * FROM HighScorers;
```

### 17. Indexes in SQL
An INDEX is used to improve the speed of data retrieval from a database table.

**Example:**
```sql
CREATE INDEX idx_student_name
ON Students(Name);
```

To remove an index in MySQL:

```sql
DROP INDEX idx_student_name
ON Students;
```

**Use:** Improving search performance on frequently queried columns.

## Practical Work

1. Practiced combining multiple tables using JOIN operations.
2. Implemented INNER JOIN, LEFT JOIN, RIGHT JOIN, and CROSS JOIN.
3. Understood the concept of FULL OUTER JOIN and SELF JOIN.
4. Practiced nested queries using subqueries.
5. Used IN, BETWEEN, and LIKE operators.
6. Applied conditional logic using CASE statements.
7. Practiced string and date functions.
8. Combined query results using UNION and UNION ALL.
9. Created and accessed SQL views.
10. Created indexes to understand query performance.

## Key Learnings

- Understood advanced SQL concepts.
- Learned how to combine data from multiple tables.
- Understood different types of JOIN operations.
- Practiced writing subqueries and nested queries.
- Learned conditional filtering using SQL operators.
- Understood string and date manipulation.
- Learned how views and indexes are used in databases.

## Challenges Faced

- Understanding the differences between various JOIN operations.
- Writing correct JOIN conditions.
- Understanding nested queries.
- Using wildcard characters with the LIKE operator.
- Understanding the difference between UNION and UNION ALL.
- Choosing suitable SQL functions for different tasks.

## Conclusion

Day 14 helped me understand advanced SQL queries and database operations. I practiced JOIN operations, subqueries, conditional statements, string functions, date functions, views, and indexes. These concepts are useful for combining, managing, and analyzing data from multiple database tables in real-world Data Analytics projects.

## Next Day Goals

- Learn the fundamentals of Statistics.
- Understand mean, median, and mode.
- Study variance and standard deviation.
- Learn probability and correlation concepts.
- Practice statistical analysis using Python.

---

**Training Diary: Day 14**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

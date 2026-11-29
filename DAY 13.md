
# Day 13 - Introduction to SQL and Basic Queries

## Topics Covered

### 1. Introduction to SQL
SQL stands for Structured Query Language. It is a standard language used to communicate with relational databases.

SQL helps users store, retrieve, update, and delete data from databases.

**Main Uses of SQL:**
- Creating and managing databases.
- Storing and retrieving information.
- Updating existing records.
- Deleting unwanted records.
- Filtering and sorting data.
- Performing calculations on data.

### 2. Introduction to Database
A database is an organized collection of data that can be easily accessed, managed, and updated.

A Relational Database stores data in tables consisting of rows and columns.

**Important Database Terms:**

- Database: A collection of organized data.
- Table: Stores data in rows and columns.
- Row: Represents one record.
- Column: Represents an attribute or field.
- Primary Key: Uniquely identifies each record.
- Foreign Key: Connects one table with another table.

### 3. Types of SQL Commands
SQL commands are divided into different categories.

**A. DDL (Data Definition Language)**

Used to define and modify database structures.

Commands:
- `CREATE` – Creates a database or table.
- `ALTER` – Modifies an existing table.
- `DROP` – Deletes a database or table.
- `TRUNCATE` – Removes all records from a table.

**B. DML (Data Manipulation Language)**

Used to modify data stored in tables.

Commands:
- `INSERT` – Adds new records.
- `UPDATE` – Modifies existing records.
- `DELETE` – Removes records.

**C. DQL (Data Query Language)**

Used to retrieve data from a database.

Command:
- `SELECT` – Retrieves records from a table.

**D. DCL (Data Control Language)**

Used to control database permissions.

Commands:
- `GRANT` – Gives database permissions.
- `REVOKE` – Removes database permissions.

**E. TCL (Transaction Control Language)**

Used to manage database transactions.

Commands:
- `COMMIT` – Saves transaction changes.
- `ROLLBACK` – Reverses uncommitted changes.
- `SAVEPOINT` – Creates a point to which a transaction can be rolled back.

### 4. Creating a Database
The `CREATE DATABASE` command is used to create a new database.

**Example:**
```sql
CREATE DATABASE College;
```

To select the database:

```sql
USE College;
```

### 5. Creating a Table
The `CREATE TABLE` command creates a table with specified columns and data types.

**Example:**
```sql
CREATE TABLE Students (
    Student_ID INT PRIMARY KEY,
    Name VARCHAR(50),
    Age INT,
    Department VARCHAR(30),
    Marks INT
);
```

**Explanation:**
- `Student_ID` stores student identification numbers.
- `Name` stores student names.
- `Age` stores student ages.
- `Department` stores department names.
- `Marks` stores student marks.
- `PRIMARY KEY` uniquely identifies each student.

### 6. Inserting Data into a Table
The `INSERT INTO` command is used to add records to a table.

**Example:**
```sql
INSERT INTO Students
(Student_ID, Name, Age, Department, Marks)
VALUES
(1, 'Aman', 20, 'CSE', 85),
(2, 'Rahul', 21, 'IT', 78),
(3, 'Simran', 20, 'CSE', 92),
(4, 'Neha', 22, 'ECE', 75);
```

### 7. Retrieving Data using SELECT
The `SELECT` command retrieves information from a table.

**Example 1: Display all records**
```sql
SELECT * FROM Students;
```

**Example 2: Display specific columns**
```sql
SELECT Name, Marks FROM Students;
```

**Example 3: Display unique departments**
```sql
SELECT DISTINCT Department FROM Students;
```

### 8. Filtering Data using WHERE
The `WHERE` clause is used to retrieve records that satisfy a particular condition.

**Example:**
```sql
SELECT * FROM Students
WHERE Marks > 80;
```

Other comparison operators:

- `=` Equal to
- `!=` or `<>` Not equal to
- `>` Greater than
- `<` Less than
- `>=` Greater than or equal to
- `<=` Less than or equal to

### 9. Logical Operators
Logical operators combine multiple conditions in SQL.

**AND Operator:**
Returns records when all conditions are true.

```sql
SELECT * FROM Students
WHERE Department = 'CSE' AND Marks > 80;
```

**OR Operator:**
Returns records when at least one condition is true.

```sql
SELECT * FROM Students
WHERE Department = 'CSE' OR Department = 'IT';
```

**NOT Operator:**
Reverses a condition.

```sql
SELECT * FROM Students
WHERE NOT Department = 'CSE';
```

### 10. Sorting Data using ORDER BY
The `ORDER BY` clause sorts records in ascending or descending order.

**Ascending Order:**
```sql
SELECT * FROM Students
ORDER BY Marks ASC;
```

**Descending Order:**
```sql
SELECT * FROM Students
ORDER BY Marks DESC;
```

### 11. Using LIMIT
The `LIMIT` clause restricts the number of records returned.

**Example:**
```sql
SELECT * FROM Students
LIMIT 2;
```

This query displays only the first two records.

### 12. Aggregate Functions
Aggregate functions perform calculations on multiple records and return a single result.

Common aggregate functions:

- `COUNT()` – Counts records.
- `SUM()` – Calculates the total.
- `AVG()` – Calculates the average.
- `MIN()` – Finds the minimum value.
- `MAX()` – Finds the maximum value.

**Examples:**

```sql
SELECT COUNT(*) FROM Students;
```

```sql
SELECT AVG(Marks) FROM Students;
```

```sql
SELECT MAX(Marks) FROM Students;
```

```sql
SELECT MIN(Marks) FROM Students;
```

```sql
SELECT SUM(Marks) FROM Students;
```

### 13. GROUP BY Clause
The `GROUP BY` clause groups records that have the same values in specified columns.

**Example:**
```sql
SELECT Department, AVG(Marks)
FROM Students
GROUP BY Department;
```

This query calculates the average marks of students in each department.

### 14. HAVING Clause
The `HAVING` clause filters grouped records based on a condition.

**Example:**
```sql
SELECT Department, AVG(Marks)
FROM Students
GROUP BY Department
HAVING AVG(Marks) > 80;
```

It displays departments whose average marks are greater than 80.

### 15. SQL Constraints
Constraints are rules applied to table columns to maintain data accuracy and integrity.

Common constraints:

- `NOT NULL` – Prevents NULL values.
- `UNIQUE` – Ensures values are unique.
- `PRIMARY KEY` – Uniquely identifies records.
- `FOREIGN KEY` – Creates a relationship between tables.
- `CHECK` – Ensures values satisfy a condition.
- `DEFAULT` – Assigns a default value.

**Example:**
```sql
CREATE TABLE Employee (
    Employee_ID INT PRIMARY KEY,
    Name VARCHAR(50) NOT NULL,
    Age INT CHECK (Age >= 18),
    City VARCHAR(30) DEFAULT 'Ludhiana'
);
```

## Practical Work

1. Studied the basics of SQL and relational databases.
2. Learned different categories of SQL commands.
3. Created a database using SQL.
4. Created tables with different data types.
5. Inserted records into tables.
6. Retrieved records using SELECT.
7. Applied WHERE conditions and logical operators.
8. Sorted records using ORDER BY.
9. Practiced aggregate functions.
10. Used GROUP BY and HAVING clauses.
11. Understood SQL constraints.

## Key Learnings

- Understood the concept of relational databases.
- Learned the basic structure and syntax of SQL.
- Understood DDL, DML, DQL, DCL, and TCL commands.
- Learned to create databases and tables.
- Practiced inserting, retrieving, and filtering records.
- Understood aggregate functions and grouping operations.
- Learned how constraints maintain data integrity.

## Challenges Faced

- Remembering different SQL command categories.
- Understanding the difference between WHERE and HAVING.
- Using correct SQL syntax and data types.
- Understanding the working of GROUP BY.
- Applying multiple conditions using logical operators.

## Conclusion

Day 13 helped me understand the fundamentals of SQL and relational databases. I practiced creating databases and tables, inserting records, retrieving information, filtering data, sorting records, and performing calculations using aggregate functions. These SQL fundamentals are important for handling and analyzing structured datasets in Data Analytics and Machine Learning.

## Next Day Goals

- Learn advanced SQL queries.
- Understand different types of JOIN operations.
- Practice subqueries and nested queries.
- Learn how to combine data from multiple tables.

---

**Training Diary: Day 13**

**Domain:** Data Analytics and Machine Learning

**Status:** ✅ Completed

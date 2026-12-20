# Day 2 – Python Fundamentals

## 1. Python Introduction

Python is a high-level, interpreted programming language widely used in Artificial Intelligence, Machine Learning, Data Science and Automation.

### Why Python for AI?

- Simple and readable syntax.
- Extensive AI and ML libraries.
- Strong community support.
- Easy integration with APIs.
- Excellent ecosystem for AI development.

## 2. Python Environment

- Operating System: Ubuntu Linux
- Python Version: 3.12.3
- Installation Path: `/usr/bin/python3`

## 3. First Python Program

Created `hello.py`.

```python
print("Hello World!")
print("Welcome to Python Programming")
print("My AI Learning Journey Begins!")
```

Execution:

```bash
python3 hello.py
```

## 4. Variables and Data Types

Variables store data values.

Python automatically identifies the data type based on the assigned value.

Example:

```python
name = "Mallikarjuna"
age = 28
salary = 80000.50
learning_ai = True

print(type(name))
print(type(age))
print(type(salary))
print(type(learning_ai))
```

### Important Data Types

| Data Type | Example |
|---|---|
| String (str) | "Mallikarjuna" |
| Integer (int) | 28 |
| Float (float) | 80000.50 |
| Boolean (bool) | True |

Note: Python is case-sensitive. Use `True` and `False`, not `true` and `false`.

## 5. Arithmetic Operators

| Operator | Description |
|---|---|
| + | Addition |
| - | Subtraction |
| * | Multiplication |
| / | Division |
| // | Floor Division |
| % | Modulus |
| ** | Power |

Example:

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
```

## 6. Conditional Statements

Python supports conditional statements to make decisions.

Important keywords:

- `if`
- `elif`
- `else`

Example:

```python
age = 25

if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
```

### Multiple Conditions

```python
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")
```

## 7. User Input

The `input()` function accepts input from the user.

The `int()` function converts input into an integer.

Example:

```python
marks = int(input("Enter your marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")
```

## 8. Python vs Java

| Feature | Java | Python |
|---|---|---|
| Variable declaration | Explicit data types | Dynamic typing |
| Printing output | System.out.println() | print() |
| Code blocks | Curly braces | Indentation |
| Conditional statements | if / else if / else | if / elif / else |
| File extension | .java | .py |

## 9. Practical Exercises Completed

- Created and executed `hello.py`.
- Practised variables and data types in `variables.py`.
- Practised arithmetic operations in `operators.py`.
- Implemented conditional statements in `conditions.py`.
- Created an interactive grading program in `grades.py`.

## 10. Knowledge Assessment

Completed a 5-question MCQ assessment.

**Score: 5/5 (100%)**

## 11. Day 2 Summary

Successfully learned Python fundamentals, executed basic Python programs and understood how Python handles variables, data types, operators and conditional statements.

**Status: Day 2 Completed.**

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

## 10. Knowledge Assessment – Python Basics

Completed a 5-question MCQ assessment.

**Score: 5/5 (100%)**

---

# Part 2 – Python Loops

## 11. Introduction to Loops

Loops allow us to execute a block of code repeatedly without writing the same code multiple times.

Python supports two main types of loops:

- `for` loop
- `while` loop

## 12. For Loop

A `for` loop is used to iterate over a sequence or range of values.

Example:

```python
for i in range(1, 11):
    print(i)
```

Output:

```text
1
2
3
4
5
6
7
8
9
10
```

### Understanding range()

The `range()` function supports three parameters:

`range(start, stop, step)`

- Start: Starting value.
- Stop: Ending boundary (excluded).
- Step: Increment or decrement value.

Example:

```python
for i in range(2, 10, 2):
    print(i)
```

Output:

```text
2
4
6
8
```

## 13. While Loop

A `while` loop executes repeatedly as long as its condition remains True.

Example:

```python
count = 1

while count <= 5:
    print(count)
    count += 1
```

Output:

```text
1
2
3
4
5
```

Important: Update the counter inside the loop to avoid an infinite loop when the condition depends on that counter.

## 14. Break Statement

The `break` statement immediately terminates the loop.

Example:

```python
for num in range(1, 10):
    if num == 5:
        break
    print(num)
```

Output:

```text
1
2
3
4
```

## 15. Continue Statement

The `continue` statement skips the current iteration and moves to the next iteration.

Example:

```python
for num in range(1, 6):
    if num == 3:
        continue
    print(num)
```

Output:

```text
1
2
4
5
```

### Difference Between break and continue

| Statement | Purpose |
|---|---|
| break | Terminates the entire loop |
| continue | Skips the current iteration |

## 16. Nested Loops

A nested loop means placing one loop inside another loop.

Example:

```python
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)
```

Output:

```text
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```

## 17. Pattern Printing

Used nested loops to print a star pattern.

Example:

```python
rows = 5

for i in range(1, rows + 1):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()
```

Output:

```text
*
* *
* * *
* * * *
* * * * *
```

## 18. Multiplication Table

Practised generating multiplication tables using a `for` loop and f-strings.

Example:

```python
num = 7

for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
```

Output:

```text
7 x 1 = 7
7 x 2 = 14
7 x 3 = 21
7 x 4 = 28
7 x 5 = 35
7 x 6 = 42
7 x 7 = 49
7 x 8 = 56
7 x 9 = 63
7 x 10 = 70
```

## 19. Combined Practical Exercise

Created a program combining `for`, `break` and `continue`.

Requirement:
- Iterate from 1 to 20.
- Skip odd numbers.
- Stop when the number reaches 16.
- Print the remaining even numbers.

Solution:

```python
for num in range(1, 21):
    if num == 16:
        break
    if num % 2 != 0

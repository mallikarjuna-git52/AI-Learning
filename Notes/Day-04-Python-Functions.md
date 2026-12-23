Day 4 – Python Functions
Topics Covered
Today I learned about Python functions and how to create reusable blocks of code.
1. Function definition and calling.
2. Parameters and arguments.
3. Return statements.
4. Default arguments.
5. Keyword arguments.
6. Variable-length arguments (*args and **kwargs).

1. Introduction to Functions
A function is a reusable block of code designed to perform a specific task.
Syntax
def function_name():
    # Function body

function_name()
Example
def greet():
    print("Hello!")
    print("Welcome to Python Functions.")

greet()
greet()
Important Keywords
Keyword	Purpose
def	Defines a function
()	Holds parameters
:	Starts the function body
Indentation	Defines the function body
Function call	Executes the function

2. Parameters and Arguments
Parameters allow functions to receive information.
- Parameter: Variable defined in the function declaration.
- Argument: Actual value passed when calling the function.
Example
def student_details(name, course):
    print("Student Name:", name)
    print("Learning:", course)

student_details("Mallikarjuna", "Artificial Intelligence")
student_details("Rahul", "Machine Learning")
Multiple Parameters
def add(a, b):
    result = a + b
    print("Sum:", result)

add(10, 20)
add(50, 30)

3. Return Statement
The return statement sends a value from a function back to the caller.
Example
def add(a, b):
    result = a + b
    return result

total = add(10, 20)

print("Sum:", total)
Practical Example
def calculate_salary(basic_salary, bonus):
    total_salary = basic_salary + bonus
    return total_salary

salary = calculate_salary(30000, 5000)

print("Total Salary:", salary)

annual_salary = salary * 12

print("Annual Salary:", annual_salary)
Difference Between print() and return
print()	return
Displays output on the screen	Sends a value back to the caller
Used to display information	Used for further calculations and processing
Does not provide a result to the caller	Provides a result that can be stored and reused

4. Default Arguments
Default arguments provide values automatically when the caller does not pass them.
Example
def greet(name, message="Welcome to AI Learning"):
    print("Hello", name)
    print(message)

greet("Mallikarjuna")
greet("Rahul", "Keep learning Python!")
If no message is provided, Python uses the default value.

5. Keyword Arguments
Keyword arguments allow values to be passed using parameter names.
Example
def student_details(name, age, course):
    print("Name:", name)
    print("Age:", age)
    print("Course:", course)

student_details(
    course="Artificial Intelligence",
    name="Mallikarjuna",
    age=25
)
Important Point
Keyword arguments allow values to be passed in a different order because Python matches them using parameter names.

6. Variable-Length Arguments
Python provides *args and **kwargs to handle a variable number of arguments.
A. *args – Multiple Positional Arguments
*args collects multiple positional arguments into a tuple.
def calculate_total(*numbers):
    total = sum(numbers)
    print("Total:", total)

calculate_total(10, 20)
calculate_total(10, 20, 30, 40)
B. **kwargs – Multiple Keyword Arguments
**kwargs collects multiple keyword arguments into a dictionary.
def employee_details(**details):
    for key, value in details.items():
        print(key, ":", value)

employee_details(
    name="Mallikarjuna",
    role="DevOps Engineer",
    location="Hyderabad"
)

7. Practical Challenge – Student Performance System
Combined functions, parameters, return statements, *args, and **kwargs in a practical exercise.
Implementation
def calculate_average(*args):
    if not args:
        return 0
    return sum(args) / len(args)


def student_report(name, *marks, course="Python", **details):
    avg = calculate_average(*marks)

    print(f"Student Name: {name}")
    print(f"Course: {course}")

    for key, value in details.items():
        print(f"{key.capitalize()}: {value}")

    print(f"Marks: {marks}")
    print(f"Average Marks: {avg}")


student_report(
    "Mallikarjuna",
    85, 90, 95, 80,
    course="Artificial Intelligence",
    age=25,
    location="Hyderabad"
)
Expected Output
Student Name: Mallikarjuna
Course: Artificial Intelligence
Age: 25
Location: Hyderabad
Marks: (85, 90, 95, 80)
Average Marks: 87.5
Important Concepts Practised
- Handling multiple marks using *args.
- Calculating average using sum() and len().
- Returning calculated values using return.
- Handling additional student information using **kwargs.
- Using default and keyword arguments.

8. Revision Quiz
Completed a 5-question revision quiz.

Score: 5/5

Topics tested:
- Difference between print() and return.
- *args and tuples.
- **kwargs and dictionaries.
- Function execution and default arguments.
- Returning multiple values.
Important Point
Python functions can return multiple values separated by commas. Python packs these values into a tuple, which can be unpacked into separate variables.

🏆 Outcome
Successfully completed Day 4 – Python Functions. Learned how to define reusable functions, pass parameters, return values, use default and keyword arguments, and handle variable-length arguments.

Day 4 Status: COMPLETED ✅

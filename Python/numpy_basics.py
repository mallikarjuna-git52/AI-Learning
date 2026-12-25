import numpy as np

numbers = np.array([10, 20, 30, 40])

print("Array:", numbers)
print("Data type:", numbers.dtype)
print("Dimensions:", numbers.ndim)
print("Shape:", numbers.shape)
print("Size:", numbers.size)
marks = np.array([
    [85, 90, 78],
    [75, 88, 82],
    [92, 95, 89]
])

print("\n2D Array:")
print(marks)

print("Dimensions:", marks.ndim)
print("Shape:", marks.shape)
print("Size:", marks.size)

print("First student marks:", marks[0])
print("Maths marks of all students:", marks[:, 0])
# NumPy Array Operations

numbers = np.array([10, 20, 30, 40])

print("\nArray Operations:")
print("Addition:", numbers + 5)
print("Subtraction:", numbers - 5)
print("Multiplication:", numbers * 2)
print("Division:", numbers / 2)

# Operations between two arrays
a = np.array([10, 20, 30])
b = np.array([1, 2, 3])

print("Array Addition:", a + b)
print("Array Multiplication:", a * b)

# Aggregate operations
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))


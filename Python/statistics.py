# AI Day 5 - Statistics Fundamentals

numbers = [10, 20, 20, 30, 40, 50]

# Mean
mean = sum(numbers) / len(numbers)
print("Mean:", mean)

# Median
sorted_numbers = sorted(numbers)
n = len(sorted_numbers)

if n % 2 == 0:
    median = (sorted_numbers[n//2 - 1] + sorted_numbers[n//2]) / 2
else:
    median = sorted_numbers[n//2]

print("Median:", median)

# Mode
frequency = {}

for num in numbers:
    frequency[num] = frequency.get(num, 0) + 1

mode = max(frequency, key=frequency.get)

print("Mode:", mode)

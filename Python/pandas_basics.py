import pandas as pd

df = pd.read_csv("students.csv")

# Add a new column
df["Bonus_Marks"] = df["Marks"] + 5

print("Dataset with Bonus Marks:")
print(df)

# Sort students by marks (highest first)
sorted_df = df.sort_values(by="Marks", ascending=False)

print("\nStudents Sorted by Marks:")
print(sorted_df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

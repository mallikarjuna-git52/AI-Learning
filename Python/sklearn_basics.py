from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

# Dataset
hours = [[1], [2], [3], [4], [5],
         [6], [7], [8], [9], [10]]

marks = [20, 30, 40, 50, 60,
         70, 80, 90, 95, 100]

# Split dataset into training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    hours, marks,
    test_size=0.2,
    random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Predict test data
predictions = model.predict(X_test)

# Evaluate model
print("Training samples:", len(X_train))
print("Testing samples:", len(X_test))

print("\nActual Marks:", y_test)
print("Predicted Marks:", predictions)

print("\nR2 Score:", r2_score(y_test, predictions))
print("Mean Absolute Error:", mean_absolute_error(y_test, predictions))

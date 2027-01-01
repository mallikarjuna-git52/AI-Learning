# Day 13 - Supervised Learning Practical

from sklearn.datasets import load_iris

# Load labelled dataset
iris = load_iris()

# Separate features and target
X = iris.data
y = iris.target

# Display dataset information
print("Dataset Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFeature Names:")
print(iris.feature_names)

print("\nTarget Names:")
print(iris.target_names)

print("\nFirst 5 Feature Samples:")
print(X[:5])

print("\nFirst 5 Target Values:")
print(y[:5])

from sklearn.model_selection import train_test_split

# Split dataset into training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("Training Labels Shape:", y_train.shape)
print("Testing Labels Shape:", y_test.shape)

from sklearn.tree import DecisionTreeClassifier

# Create Decision Tree model
model = DecisionTreeClassifier(random_state=42)

# Train the model
model.fit(X_train, y_train)

print("\nModel Training Completed!")

# Generate predictions
y_pred = model.predict(X_test)

print("\nActual Values:")
print(y_test)

print("\nPredicted Values:")
print(y_pred)

from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# Calculate model accuracy
accuracy = accuracy_score(y_test, y_pred)

print("\nModel Evaluation Results")

print("Accuracy:", accuracy)
print("Accuracy Percentage:", accuracy * 100, "%")

# Confusion Matrix
print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# Classification Report
print("\nClassification Report:")
print(classification_report(y_test, y_pred, target_names=iris.target_names))

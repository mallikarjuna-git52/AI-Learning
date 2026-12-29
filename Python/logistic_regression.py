# Day 10 - Logistic Regression Classification

import numpy as np

from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report, confusion_matrix

# Generate classification dataset

X, y = make_classification(
    n_samples=1000,
    n_features=5,
    n_informative=3,
    n_redundant=1,
    n_classes=2,
    random_state=42
)

print("Dataset Shape:", X.shape)
print("Target Shape:", y.shape)

print("\nFirst 5 Input Samples:")
print(X[:5])

print("\nFirst 5 Target Values:")
print(y[:5])

# Split dataset into training and testing data

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("\nTraining Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)

print("Training Labels Shape:", y_train.shape)
print("Testing Labels Shape:", y_test.shape)

# Create Logistic Regression model

model = LogisticRegression()

# Train the model

model.fit(X_train, y_train)

print("\nLogistic Regression Model Training Completed!")

# Make predictions using testing data

y_pred = model.predict(X_test)

print("\nActual Values:")
print(y_test[:10])

print("\nPredicted Values:")
print(y_pred[:10])

# Evaluate model performance

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

print("\nModel Evaluation Results")

print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Confusion Matrix

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

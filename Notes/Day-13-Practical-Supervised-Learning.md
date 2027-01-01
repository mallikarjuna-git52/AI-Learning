# Day 13 – Practical Supervised Learning

## Objective
Implement a complete supervised machine learning workflow using Scikit-learn.

## Topics Practised
- Loading the Iris labelled dataset.
- Separating features (X) and target labels (y).
- Splitting data into training and testing datasets.
- Training a Decision Tree Classifier.
- Generating predictions using `model.predict()`.
- Evaluating model performance.

## Dataset
Used the built-in Iris dataset from Scikit-learn.

- Features: 4
- Total samples: 150
- Target classes: Setosa, Versicolor, Virginica

## Train-Test Split
Used `train_test_split()` with:
- `test_size=0.2`
- `random_state=42`
- `stratify=y`

Results:
- Training samples: 120
- Testing samples: 30

## Model Training
Used `DecisionTreeClassifier(random_state=42)`.

Trained the model using:

`model.fit(X_train, y_train)`

Generated predictions using:

`model.predict(X_test)`

## Model Evaluation

- Accuracy: 93.33%
- Correct predictions: 28 out of 30
- Incorrect predictions: 2

Evaluation metrics:
- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-score

All Setosa samples were classified correctly. One Versicolor and one Virginica sample were misclassified.

## Key Learnings
- Supervised learning uses labelled training data.
- Features are the input variables, and target labels are the expected outputs.
- `fit()` trains the model.
- `predict()` generates predictions.
- `stratify=y` helps preserve class proportions during splitting.
- A confusion matrix helps identify correct and incorrect class predictions.

## Practical File
`Python/supervised_learning.py`

## Assessment
Completed the Day 13 knowledge assessment with **5/5 correct answers**.

## Status
Completed.

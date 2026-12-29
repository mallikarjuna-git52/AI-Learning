# Day 10 – Logistic Regression Classification

## Topics Covered

1. **Introduction to Classification**
   - Learned the difference between classification and regression.
   - Understood how classification predicts categories or class labels.
   - Explored binary classification.

2. **Logistic Regression**
   - Learned the fundamentals of Logistic Regression.
   - Understood how Logistic Regression predicts class probabilities.
   - Explored the role of input features (X) and target labels (y).
   - Understood model training using `fit()` and predictions using `predict()`.

3. **Training and Testing**
   - Practised splitting datasets using `train_test_split()`.
   - Understood training data and testing data.
   - Trained a Logistic Regression model using Scikit-learn.

4. **Model Evaluation**
   - Learned Accuracy, Precision, Recall and F1-score.
   - Practised generating a Classification Report.
   - Understood the Confusion Matrix:
     - True Positive (TP)
     - True Negative (TN)
     - False Positive (FP)
     - False Negative (FN)

## Practical Implementation

- Created `Python/logistic_regression.py`.
- Generated a binary classification dataset using `make_classification()`.
- Split 1,000 samples into 800 training samples and 200 testing samples.
- Trained a Logistic Regression model using Scikit-learn.
- Generated predictions and evaluated model performance.
- Generated a Classification Report and Confusion Matrix.

## Model Evaluation Results

- Accuracy: 93%
- Precision: 100%
- Recall: 87.61%
- F1-score: 93%

### Confusion Matrix

```text
[[87  0]
 [14 99]]
```

## Key Learnings

- Understood how Logistic Regression works for classification problems.
- Learned how to train and evaluate a classification model.
- Understood the importance of Precision, Recall and F1-score.
- Learned how to interpret a Confusion Matrix and identify classification errors.

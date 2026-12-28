# Day 9 – Practical Machine Learning with Scikit-learn

## 1. Introduction to Scikit-learn

- Installed Scikit-learn in the Python virtual environment.
- Scikit-learn version: 1.10.0.
- Learned how Scikit-learn helps build Machine Learning models.

## 2. Linear Regression

- Implemented the first Machine Learning model using Linear Regression.
- Used study hours as input features and student marks as target values.
- Created a model using `LinearRegression()`.
- Trained the model using `fit()`.
- Generated predictions using `predict()`.

### Initial Dataset

| Study Hours | Marks |
|---|---:|
| 1 | 20 |
| 2 | 30 |
| 3 | 40 |
| 4 | 50 |
| 5 | 60 |

Predicted marks for 6 study hours: **70.0**

## 3. Model Evaluation

- Used `score()` to evaluate the regression model.
- Understood R² (R-squared) score.
- Learned that an R² score of 1.0 indicates a perfect fit on the evaluated dataset.

## 4. Training and Testing Data

- Learned why datasets must be separated into training and testing data.
- Used `train_test_split()` from `sklearn.model_selection`.
- Split the dataset into 80% training data and 20% testing data.
- Understood `test_size=0.2`.
- Understood `random_state=42` for reproducible dataset splitting.

## 5. Model Evaluation Metrics

Learned two important regression evaluation metrics:

- **R² Score:** Measures how well the model explains variation in the target values.
- **MAE (Mean Absolute Error):** Measures the average absolute difference between actual and predicted values.

### Practical Results

| Metric | Result |
|---|---:|
| Training Samples | 8 |
| Testing Samples | 2 |
| R² Score | 0.99848 |
| Mean Absolute Error | 1.25 |

The model performed well on the testing dataset.

## 6. Important Scikit-learn Functions

| Function | Purpose |
|---|---|
| `LinearRegression()` | Creates a Linear Regression model |
| `fit()` | Trains the model |
| `predict()` | Generates predictions |
| `score()` | Evaluates the regression model |
| `train_test_split()` | Splits data into training and testing datasets |
| `r2_score()` | Calculates the R² score |
| `mean_absolute_error()` | Calculates MAE |

## 7. Practical Implementation

Created:

`Python/sklearn_basics.py`

Implemented:
- Linear Regression.
- Model training.
- Predictions.
- Training and testing split.
- R² score evaluation.
- Mean Absolute Error calculation.

## 8. Knowledge Assessment

- Completed the Day 9 MCQ assessment.
- First assessment: 4/5.
- Second assessment: 5/5.

Final score: **5/5 (100%)**

## Outcome

Successfully implemented and evaluated the first Machine Learning model using Scikit-learn.

Understood the importance of separating training and testing data to evaluate model performance on unseen examples.

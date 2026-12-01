# Task 4 – Advanced AI Technique: MLflow Experiment Tracking

## Objective

The objective of this task was to apply an advanced Artificial Intelligence technique from the programme and demonstrate how it can improve the machine learning lifecycle.

MLflow was selected as the advanced technique because it provides experiment tracking, model management and reproducibility capabilities that are commonly used in modern machine learning operations (MLOps).

The technique was applied to compare multiple traffic-volume prediction models and systematically record their performance metrics.

---

# Selected Technique

## MLflow Experiment Tracking

MLflow is an open-source platform designed to manage the machine learning lifecycle.

It supports:

- Experiment tracking
- Parameter logging
- Metric logging
- Model versioning
- Reproducibility
- Model comparison

MLflow is particularly valuable when multiple machine learning models are evaluated and compared.

---

# Why MLflow Was Selected

MLflow was selected because it naturally aligns with MLOps practices and provides a structured mechanism for tracking model development.

During previous tasks, several machine learning models were developed:

- Linear Regression
- Random Forest Regressor
- LSTM

As the number of experiments increases, managing performance metrics manually becomes difficult and error-prone.

MLflow addresses this challenge by maintaining a central record of model configurations and evaluation results.

---

# Implementation

## Dataset

The engineered dataset from previous tasks was reused:

```text
traffic_features.csv
```

Target variable:

```text
traffic_volume
```

Features:

- Hour
- DayOfWeek
- IsWeekend
- Hour_Sin
- Hour_Cos
- temp_scaled
- clouds_all
- HasPrecipitation

---

## Experiment Setup

MLflow experiment:

```text
Traffic_Volume_Prediction
```

The following machine learning models were tracked:

### Experiment 1

```text
Linear Regression
```

### Experiment 2

```text
Random Forest Regressor
```

For each experiment, MLflow recorded:

- Model type
- Dataset information
- Performance metrics
- Experiment metadata

---

# Metrics Tracked

The following evaluation metrics were logged:

## Mean Absolute Error (MAE)

Measures the average prediction error.

## Root Mean Squared Error (RMSE)

Measures the magnitude of prediction errors while penalising larger mistakes.

## R² Score

Measures the proportion of variance explained by the model.

---

# Results
![alt text](image-15.png)


## Experiment Comparison

![alt text](image-13.png)

| Model | MAE | RMSE | R² |
|----------|---------:|---------:|---------:|
| Random Forest | 253.9690 | 454.7770 | 0.9483 |
| Linear Regression | 821.1687 | 1056.2039 | 0.7210 |

---

# Analysis of Results

## Random Forest

Performance:

```text
MAE  = 253.9690
RMSE = 454.7770
R²   = 0.9483
```

Interpretation:

The Random Forest model achieved the strongest predictive performance.

The model explained approximately 94.8% of the variability in traffic volume and produced the lowest prediction errors.

---

## Linear Regression

Performance:

```text
MAE  = 821.1687
RMSE = 1056.2039
R²   = 0.7210
```

Interpretation:

Linear Regression provided a useful baseline model but was unable to capture the complex non-linear relationships within the traffic data.

Prediction errors were substantially higher than those produced by the Random Forest model.

---

## Best Model

Based on all evaluation metrics:

```text
Random Forest Regressor
```

was identified as the best-performing traditional machine learning model.

---

# MLflow Artifacts Generated

The following artifacts were successfully created:

![alt text](image-14.png)

## MLflow Database

```text
mlflow.db
```

Contains experiment metadata and tracking information.

---

## MLflow Tracking Repository

```text
mlruns/
```

Stores experiment runs and associated artifacts.

---

## Experiment Comparison Output

```text
mlflow_experiment_comparison.csv
```

Contains the consolidated model comparison results.

---

# Value Added by MLflow

MLflow provided several benefits:

## Centralised Experiment Management

All experiments were stored in a single repository rather than being maintained manually.

---

## Reproducibility

Model results can be reproduced because parameters and metrics are recorded systematically.

---

## Easier Model Comparison

Performance metrics across models can be viewed and compared quickly.

---

## MLOps Readiness

MLflow forms the foundation of a production-oriented machine learning workflow and supports future model deployment and governance activities.

---

# Limitations

Although MLflow provides significant benefits, several limitations were observed.

## Additional Infrastructure

MLflow requires additional storage and management of experiment artifacts.

---

## Increased Complexity

For small projects, experiment tracking may introduce overhead compared with simple notebook-based development.

---

## Storage Requirements

Experiment tracking databases and artifact repositories increase disk-space consumption over time.

---

## Limited Benefit for Single Models

If only one model is used, the full capabilities of MLflow may not be fully utilised.

---

# Relationship to Previous Tasks

MLflow complements earlier tasks by providing a framework for tracking and comparing machine learning experiments.

### Task 1

Tracked supervised learning models and demonstrated Random Forest superiority.

### Task 2

Provided a mechanism to manage future clustering and association-rule experiments.

### Task 3

Supports future tracking of deep learning experiments such as LSTM model development.

Together, these capabilities strengthen reproducibility and support long-term machine learning governance.

---

# Conclusion

MLflow was successfully implemented as the selected advanced AI technique for experiment tracking.

Two machine learning models were trained and evaluated:

- Linear Regression
- Random Forest Regressor

MLflow recorded model parameters, evaluation metrics and experiment metadata, enabling systematic comparison of model performance.

The Random Forest model achieved the strongest results:

```text
MAE  = 253.9690

RMSE = 454.7770

R²   = 0.9483
```

demonstrating a substantial improvement over the Linear Regression baseline.

Overall, MLflow added valuable experiment-management capabilities, improved reproducibility and established a strong foundation for future MLOps and deployment activities.
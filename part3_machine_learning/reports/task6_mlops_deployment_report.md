# Task 6 – MLOps and Deployment Simulation

## Objective

The objective of this task was to simulate how a machine learning solution can progress from experimentation to deployment within an MLOps framework.

The simulation demonstrates:

- Model versioning
- Experiment tracking
- Deployment
- Monitoring
- Alerting

The task builds upon the machine learning models developed in previous tasks and applies MLOps concepts commonly used in production AI systems.

---

# Overview of the MLOps Workflow

The simulated workflow follows five stages:

1. Model development
2. Experiment tracking
3. Model versioning
4. Deployment simulation
5. Monitoring and alerting

This process demonstrates how a traffic prediction model could be managed throughout its lifecycle.

---

# 6.1 Model Versioning

## Purpose

Model versioning ensures that machine learning models can be tracked, compared and managed throughout their lifecycle.

Different model versions were documented and evaluated using performance metrics obtained in previous tasks.

---

## Version Comparison
![alt text](image-16.png)

| Version | Model | MAE | RMSE | R² | Status |
|----------|---------|---------:|---------:|---------:|---------|
| v1 | Linear Regression | 821.17 | 1056.20 | 0.7210 | Archived |
| v2 | Random Forest | 253.97 | 454.78 | 0.9483 | Production |
| v3 | LSTM | 416.84 | 644.57 | 0.8927 | Candidate |

---

## Production Model Selection
![alt text](image-17.png)

The Random Forest model was selected as the production model because it achieved the strongest overall predictive performance.

Performance:

```text
MAE  = 253.97

RMSE = 454.78

R²   = 0.9483
```

The model explained approximately 94.8% of the variability in traffic volume while maintaining the lowest prediction error.

---

# 6.2 Experiment Tracking

## MLflow Integration

Experiment tracking was implemented using MLflow.

The following experiment was created:

```text
Traffic_Volume_Prediction
```

MLflow was used to store:

- Model parameters
- Evaluation metrics
- Experiment metadata
- Model comparisons

---

## Tracked Models

The following models were tracked:

### Linear Regression

```text
MAE  = 821.17

RMSE = 1056.20

R²   = 0.7210
```

### Random Forest Regressor

```text
MAE  = 253.97

RMSE = 454.78

R²   = 0.9483
```

---

## Benefits of MLflow

MLflow provided:

- Reproducibility
- Centralised experiment tracking
- Easier model comparison
- MLOps readiness
- Improved governance and traceability

---

# 6.3 Deployment Simulation

## Deployment Objective

The deployment simulation demonstrates how the production model could be exposed as a service for consuming applications.

A Flask API mock-up was generated.

Files created:

```text
deployment/
├── flask_app.py
├── random_forest_model.pkl
├── sample_request.json
└── model_versions.csv
```

---

## API Endpoint

The API provides:

```text
POST /predict
```

Input features:

```text
Hour
DayOfWeek
IsWeekend
Hour_Sin
Hour_Cos
temp_scaled
clouds_all
HasPrecipitation
```

---

## Example Request

```json
{
    "Hour": 10,
    "DayOfWeek": 2,
    "IsWeekend": 0,
    "Hour_Sin": 0.5,
    "Hour_Cos": -0.8,
    "temp_scaled": 0.6,
    "clouds_all": 40,
    "HasPrecipitation": 0
}
```

---

## Example Response

```json
{
    "PredictedTrafficVolume": 3250.14
}
```

The API demonstrates how traffic demand predictions could be delivered to downstream applications.

---

# 6.4 Monitoring

## Purpose

After deployment, models must be monitored to ensure stable behaviour and acceptable predictive performance.

A simple feature-drift monitoring process was simulated.

---

## Monitoring Method

The mean value of the feature:

```text
Hour
```

was compared between:

```text
Training Dataset
```

and

```text
Current Dataset
```

---

## Drift Results
![alt text](image-19.png)


| Feature | Training Mean | Current Mean | Drift Score |
|----------|---------:|---------:|---------:|
| Hour | 11.4109 | 11.3450 | 0.0659 |

---

## Interpretation

The drift score was calculated as:

```text
0.0659
```

This indicates minimal difference between the training and current feature distributions.

The traffic system therefore appears stable and does not currently exhibit significant drift.

---

# 6.5 Alerting

## Alerting Strategy

A threshold-based monitoring mechanism was implemented.

Threshold:

```text
1.0
```

Decision logic:

```text
Drift Score <= 1.0
→ PASS

Drift Score > 1.0
→ ALERT
```

---

## Monitoring Dashboard
![alt text](image-20.png)

| Check | Status | Drift Score |
|----------|----------|---------:|
| Feature Drift | PASS | 0.0659 |

---

## System Status

![alt text](image-21.png)

```text
PASS
```

The monitoring system indicates that the deployed model remains within acceptable operational limits and does not currently require investigation.

---

# Deliverables Generated

## Deployment Artifacts

```text
deployment/
├── flask_app.py
├── random_forest_model.pkl
├── sample_request.json
└── model_versions.csv
```

---

## Monitoring Artifacts

```text
monitoring/
├── drift_results.csv
└── monitoring_dashboard.csv
```

---

## Logging

```text
logs/
└── task6_mlops_deployment_simulation.log
```

---

# Relationship to Previous Tasks

This task integrates outputs developed throughout the project.

### Task 1

Provided supervised learning models and evaluation metrics.

### Task 2

Provided insights into traffic patterns and cluster behaviour.

### Task 3

Provided deep learning forecasting capability and explainability analysis.

### Task 4

Implemented MLflow experiment tracking and model comparison.

### Task 5

Converted analytical insights into actionable travel recommendations.

Task 6 unifies these components into a simplified production-oriented MLOps workflow.

---

# Benefits of the Approach

The MLOps workflow provides:

- Better lifecycle management
- Model traceability
- Easier deployment
- Continuous monitoring
- Risk reduction through alerting
- Improved maintainability

These capabilities are essential for real-world AI systems operating within intelligent transportation environments.

---

# Limitations

Several limitations should be acknowledged.

## Simplified Deployment

The Flask API is a deployment simulation rather than a production-grade deployment.

---

## Simplified Monitoring

Only feature-drift monitoring was implemented.

More advanced deployments would include:

- Prediction error monitoring
- Data quality monitoring
- Model performance monitoring

---

## Limited Alerting Logic

The PASS/ALERT mechanism uses a simple threshold and does not incorporate complex operational rules.

---

## Single-Corridor Dataset

The deployment simulation remains constrained by the single-corridor nature of the available traffic dataset.

---

# Conclusion

A complete MLOps and deployment simulation was successfully developed.

The workflow included:

- Model versioning
- MLflow experiment tracking
- Deployment simulation using Flask
- Feature drift monitoring
- Automated PASS/ALERT reporting

The Random Forest model was selected as the production model due to its superior performance:

```text
MAE  = 253.97

RMSE = 454.78

R²   = 0.9483
```

Monitoring results showed a drift score of:

```text
0.0659
```

which remained below the alert threshold and produced an overall system status of:

```text
PASS
```

The task demonstrates how machine learning solutions can move beyond experimentation and become deployable, monitorable and maintainable AI systems within a smart-city traffic management context.
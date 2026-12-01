# Task 3 – Deep Learning with Explainability Report

## Objective

The objective of this task was to develop a deep learning model capable of learning temporal traffic patterns and predicting future traffic demand.

Because traffic observations are inherently sequential, a Long Short-Term Memory (LSTM) neural network was selected. LSTM networks are specifically designed to model time-dependent relationships and are well suited for transportation forecasting problems.

To improve model transparency and interpretability, SHAP (SHapley Additive exPlanations) was applied to a comparable Random Forest Regressor trained on the same prediction task.

---

# Deep Learning Approach

## Model Selection

An LSTM (Long Short-Term Memory) network was selected because traffic behaviour exhibits strong temporal dependencies.

Examples include:

- Daily commuting patterns
- Peak and off-peak traffic periods
- Weekly travel cycles
- Weather influenced traffic fluctuations

Unlike traditional machine learning models, LSTMs can learn sequential relationships from historical observations and use them to predict future traffic demand.

---

# Dataset and Features

## Target Variable

```text
traffic_volume
```

## Feature Set

The following engineered features were used:

- Hour
- DayOfWeek
- IsWeekend
- Hour_Sin
- Hour_Cos
- holiday_flag
- temp_scaled
- clouds_all
- HasPrecipitation

These features capture temporal, weather and holiday-related influences on traffic volume.

---

# Sequence Construction

Traffic sequences were generated using a sliding window approach.

### Sequence Length

```text
24 time steps
```

This means that the model used information from the previous 24 observations to predict the next traffic volume value.

This approach enables the LSTM to learn recurring traffic patterns and temporal dependencies.

---

# LSTM Architecture

The neural network architecture consisted of:

### Layers

```text
LSTM (50 units)

Dropout (0.2)

Dense (25 units, ReLU)

Dense (1 unit)
```

### Optimiser

```text
Adam
```

### Loss Function

```text
Mean Squared Error (MSE)
```

### Training Configuration

```text
Epochs = 20

Batch Size = 32
```

---

# Model Performance

## Evaluation Metrics

| Metric | Value |
|----------|---------:|
| MAE | 416.84 |
| RMSE | 644.57 |
| R² | 0.8927 |

---

## Interpretation

The LSTM model achieved strong predictive performance.

### MAE

```text
416.84
```

The model's predictions differed from actual traffic volume by approximately 417 vehicles on average.

### RMSE

```text
644.57
```

The RMSE value indicates that larger prediction errors were relatively uncommon and remained within acceptable limits.

### R²

```text
0.8927
```

The model explained approximately 89.3% of the variation in traffic volume.

This demonstrates that the LSTM successfully captured the underlying traffic patterns present within the dataset.

---

# Comparison with Previous Models

A comparison against models developed in Task 1 is shown below.

| Model | MAE | R² |
|----------|---------:|---------:|
| Linear Regression | 820.88 | 0.7215 |
| Random Forest Regressor | 261.34 | 0.9474 |
| LSTM | 416.84 | 0.8927 |

### Interpretation

The LSTM significantly outperformed the baseline Linear Regression model by leveraging temporal information.

Although the Random Forest Regressor achieved the strongest numerical performance, the LSTM offers the advantage of explicitly modelling sequential traffic behaviour, which aligns with the time-series nature of transportation data.

---

# Training Behaviour

## Training History

![alt text](image-9.png)

The training and validation loss curves demonstrated:

- Rapid reduction in error during early epochs
- Stable convergence
- Consistent validation performance
- No significant evidence of overfitting

These observations indicate that the model learned effectively from the training data and generalised well to unseen observations.


---

# Prediction Visualisation

## Actual vs Predicted Traffic Volume

![alt text](image-10.png)

The comparison between actual and predicted traffic volumes showed that:

- Daily traffic cycles were captured successfully
- Traffic peaks and troughs were accurately identified
- Predicted values followed overall traffic trends closely
- Minor smoothing occurred during extreme peak traffic conditions

Overall, the model demonstrated a strong ability to forecast future traffic demand.

---

# Explainability Using SHAP

## Rationale

Directly explaining LSTM models can be computationally expensive and difficult to interpret.

The assignment permits explainability to be applied to a comparable model trained on the same problem.

Therefore, a Random Forest Regressor was trained using the same features and target variable, and SHAP was used to interpret feature contributions.

---

# SHAP Results

![alt text](image-11.png)

## Most Important Features

The SHAP summary plot identified the following key predictors:

1. Hour_Cos
2. Hour
3. DayOfWeek
4. IsWeekend
5. Hour_Sin

Lower-impact features included:

- temp_scaled
- clouds_all
- HasPrecipitation
- holiday_flag

---

## Interpretation

### Time-Based Features

Hour, Hour_Sin and Hour_Cos were consistently the most influential variables.

This indicates that traffic demand is strongly governed by cyclical daily behaviour and recurring travel patterns.

### DayOfWeek and IsWeekend

These variables reflect weekly commuting behaviour and distinguish weekday travel from weekend traffic patterns.

### Weather Variables

Weather-related features contributed useful predictive information but played a secondary role compared with temporal variables.

### Holiday Flag

Holidays affected traffic demand but appeared less frequently and therefore contributed less predictive power than time-based variables.

---

# Relationship to Previous Tasks

The explainability results were consistent with findings from earlier tasks:

### Task 1

Random Forest models identified strong predictive performance using time-related variables.

### Task 2

K-Means clustering separated traffic conditions based primarily on traffic volume and time-of-day characteristics.

### Task 2 Association Rules

High-lift rules consistently linked specific times of day with distinct congestion levels.

Together, these findings provide strong evidence that temporal patterns are the dominant factors influencing traffic demand.

---

# Logging and Reproducibility

The notebook uses Python's logging module for monitoring and reproducibility.

Key logged events include:

- Dataset loading
- LSTM training completion
- Model persistence
- Evaluation metrics
- Random Forest explainability model training
- SHAP analysis completion
- Plot generation

![alt text](image-12.png)

The trained model was saved as:

```text
lstm_traffic_model.keras
```

Evaluation results and visualisations were also exported for future analysis.

---

# Conclusion

An LSTM neural network was successfully developed to predict traffic volume using engineered temporal and weather-based features.

The model achieved:

```text
MAE  = 416.84

RMSE = 644.57

R²   = 0.8927
```

demonstrating strong predictive capability and the ability to capture sequential traffic behaviour.

SHAP explainability analysis revealed that time-based variables such as Hour, Hour_Sin and Hour_Cos were the most influential drivers of traffic demand. These findings aligned closely with previous supervised and unsupervised learning results.

Overall, the deep learning and explainability workflow provided an effective and interpretable solution for traffic demand forecasting and supports the broader intelligent mobility objectives of the project.
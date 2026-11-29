# Task 1 – Supervised Machine Learning Report

## Objective

The objective of this task was to develop and evaluate supervised machine learning models capable of supporting intelligent mobility analysis. Two modelling tasks were completed:

1. **Classification** – Estimate accident-risk likelihood using a proxy accident-risk label.
2. **Regression** – Predict traffic volume using engineered traffic and weather features.

The models were trained using a common feature set derived from the feature engineering pipeline developed in Part 2.

---

# Dataset and Feature Engineering

The feature set included:

### Time-Based Features

- Hour
- DayOfWeek
- IsWeekend

### Cyclical Features

- Hour_Sin
- Hour_Cos

### Weather Features

- Weather_Clear
- Weather_Clouds
- Weather_Rain
- Weather_Snow
- Weather_Thunderstorm
- HasPrecipitation

### Additional Features

- Holiday flag
- Temperature (scaled)
- Cloud coverage

These features were selected because traffic behaviour is strongly influenced by temporal patterns, weather conditions and holiday events.

---

# Classification Task

## Proxy Accident-Risk Label

A real accident dataset was not available. Therefore, a proxy accident-risk label was created following the capstone instructions.

A record was classified as **high risk** when:

- Congestion level was High or Severe
- Weather conditions were severe or low-visibility

The resulting binary target variable was:

```text
high_risk
```

### Class Distribution

![alt text](image.png)

| Class | Count | Percentage |
|---------|---------:|---------:|
| Low Risk (0) | 42,749 | 88.71% |
| High Risk (1) | 5,438 | 11.29% |

The target exhibited moderate class imbalance. Consequently, evaluation considered Precision, Recall, F1-score and ROC AUC in addition to Accuracy.

---

## Classification Models

Two classification algorithms were evaluated:

### Logistic Regression

A Logistic Regression model was used as a baseline classifier.

### Random Forest Classifier

A Random Forest Classifier was used to capture non-linear relationships between traffic, weather and temporal variables.

---

## Classification Results
![alt text](image-1.png)

| Model | Accuracy | Precision | Recall | F1 Score | ROC AUC |
|---------|---------:|---------:|---------:|---------:|---------:|
| Logistic Regression | 0.9543 | 0.8017 | 0.7914 | 0.7965 | 0.9833 |
| Random Forest | 0.9568 | 0.8011 | 0.8217 | 0.8113 | 0.9860 |

### Interpretation

Both models demonstrated excellent classification performance.

The Logistic Regression model achieved strong baseline performance with an ROC AUC above 0.98, indicating excellent class separation.

The Random Forest model achieved the strongest overall results:

- Highest Accuracy
- Highest Recall
- Highest F1 Score
- Highest ROC AUC

Because identifying high-risk traffic situations is the primary objective, Recall is particularly important. The Random Forest model correctly identified a greater proportion of high-risk observations and was therefore selected as the preferred classification model.

---

## Confusion Matrix Analysis

Random Forest Confusion Matrix:

![alt text](image-3.png)

| Actual / Predicted | Low Risk | High Risk |
|---------|---------:|---------:|
| Low Risk | 8,328 | 222 |
| High Risk | 194 | 894 |

### Interpretation

The model correctly classified:

- 8,328 low-risk observations
- 894 high-risk observations

The number of false positives and false negatives was relatively small compared with the overall dataset size, demonstrating effective discrimination between low-risk and high-risk traffic situations.

---

# Regression Task

## Objective

The regression task aimed to predict traffic volume using the same engineered feature set.

Target variable:

```text
traffic_volume
```

---

## Regression Models

Two regression algorithms were evaluated:

### Linear Regression

Used as a baseline regression model.

### Random Forest Regressor

A tree-based ensemble model capable of modelling complex non-linear relationships.

---

## Regression Results
![alt text](image-2.png)

| Model | MAE | R² |
|---------|---------:|---------:|
| Linear Regression | 820.88 | 0.7215 |
| Random Forest Regressor | 261.34 | 0.9474 |

### Interpretation

The Linear Regression model achieved an R² value of 0.72, indicating that it explained approximately 72% of the variability in traffic volume.

The Random Forest Regressor significantly outperformed Linear Regression:

- MAE reduced from 820.88 to 261.34
- R² increased from 0.72 to 0.95

These results indicate that traffic patterns contain non-linear relationships that are better captured by ensemble tree-based methods.

The Random Forest Regressor was selected as the preferred regression model.

---

# Model Persistence

The trained models were saved for reuse in subsequent tasks:

```text
logistic_regression.pkl

random_forest_classifier.pkl

linear_regression.pkl

random_forest_regressor.pkl
```

These saved models will support later tasks involving explainability, deployment simulation, recommendation generation and MLOps workflows.

---

# Conclusion

Four supervised machine learning models were successfully developed and evaluated.

For classification, the Random Forest Classifier achieved the strongest performance with an Accuracy of 95.68%, an F1-score of 0.8113 and an ROC AUC of 0.9860.

For regression, the Random Forest Regressor substantially outperformed Linear Regression, achieving an R² value of 0.9474 and reducing prediction error to approximately 261 traffic-volume units.

Overall, Random Forest models provided the best performance for both prediction tasks and will be used as the primary models in subsequent stages of the intelligent mobility solution.
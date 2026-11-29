# Task 2 – Feature Engineering Report

## Objective

The objective of this task was to transform the cleaned traffic dataset into a machine-learning-ready dataset using Pandas and NumPy. Feature engineering was performed to create meaningful temporal, weather-related and numerical features that can improve future traffic prediction and congestion analysis models.

The resulting dataset was saved as:

```text
data/processed/traffic_features.csv
```

---

# 1. Dataset Overview

The cleaned dataset generated from Task 1 was used as the input for feature engineering.

### Dataset Shape Before Feature Engineering

```text
48,187 rows
10 columns
```

### Dataset Shape After Feature Engineering

```text
48,187 rows
30 columns
```

A total of 20 additional features were created to enhance analytical and machine learning capabilities.

### Logging Evidence

```text
INFO - Dataset before feature engineering: 48187 rows, 10 columns.

INFO - Dataset after feature engineering: 48187 rows, 30 columns.
```

---

# 2. Time Features

Traffic behaviour is highly dependent on temporal patterns. Several time-based features were created from the `date_time` column.

## Hour

Extracted the hour component from each timestamp.

Example:

```text
2023-01-10 15:00:00 → Hour = 15
```

### Purpose

Helps identify peak and off-peak traffic periods.

---

## Day of Week

Extracted the day of the week.

Example:

```text
Monday = 0
Tuesday = 1
...
Sunday = 6
```

### Purpose

Allows models to learn weekday and weekend traffic behaviour.

---

## Weekend Indicator

A binary feature was created:

```text
0 = Weekday
1 = Weekend
```

### Purpose

Traffic volumes often differ significantly between weekdays and weekends.

---

## Cyclical Encoding

Hours are cyclical in nature because:

```text
23:00 → 00:00
```

represent adjacent points in time.

To preserve this relationship, cyclical encoding was applied:

```text
Hour_Sin
Hour_Cos
```

using trigonometric transformations.

### Purpose

Prevents machine learning models from incorrectly treating hour values as linear numbers.

---

# 3. Weather Features

Weather conditions can influence traffic volume and congestion.

## Weather Category Encoding

The `weather_main` variable was converted into machine-learning-friendly indicator variables using one-hot encoding.

Examples:

```text
Weather_Clear
Weather_Clouds
Weather_Rain
Weather_Snow
```

### Purpose

Transforms categorical weather data into numerical format suitable for machine learning algorithms.

---

## Precipitation Indicator

A derived weather feature was created:

```text
HasPrecipitation
```

Definition:

```text
1 = Rain or Snow present
0 = No precipitation
```

### Purpose

Provides a simplified weather feature indicating whether precipitation occurred.

---

# 4. Numerical Features

Continuous variables were normalised using Min-Max Scaling.

## Temperature Scaling

Created:

```text
temp_scaled
```

Formula:

```text
(value − minimum)
-------------------
(maximum − minimum)
```

Resulting values range between:

```text
0 and 1
```

---

## Traffic Volume Scaling

Created:

```text
traffic_scaled
```

using the same Min-Max scaling approach.

### Purpose

Scaling reduces differences in measurement units and improves machine learning model performance.

---

# 5. Traffic Target Variable

A data-driven congestion category was created based on traffic volume.

## Method

Traffic volume quartiles were calculated:

- First Quartile (Q1)
- Third Quartile (Q3)

Classification logic:

```text
Traffic Volume ≤ Q1      → Low
Traffic Volume ≥ Q3      → High
Otherwise                → Medium
```

Generated feature:

```text
CongestionCategory
```

### Categories

```text
Low
Medium
High
```

### Purpose

Provides a target variable suitable for future classification models.

---

# 6. Logging Implementation

Feature engineering activities were recorded using Python's logging module.

### INFO-Level Logging

Recorded:

- Dataset shape before feature engineering
- Dataset shape after feature engineering
- Dataset save operations
- Successful completion status

### DEBUG-Level Logging

Intermediate calculations were implemented using DEBUG-level logging:

- Temperature scaling ranges
- Traffic scaling ranges
- Quartile thresholds (Q1 and Q3)

These messages only appear when the logger is configured to use DEBUG level and therefore do not appear during standard execution.

This approach follows Python logging best practices by separating operational logs from diagnostic information.

---

# 7. Output Dataset

Generated file:

```text
data/processed/traffic_features.csv
```

The resulting dataset contains:

- Original cleaned observations
- Engineered time features
- Weather indicator variables
- Normalised numerical attributes
- Congestion target variable

This dataset is suitable for visualisation, machine learning and predictive traffic analytics.

---

# Conclusion

Feature engineering successfully transformed the cleaned traffic dataset into a machine-learning-ready dataset. New temporal, weather and numerical features were created using Pandas and NumPy, while a data-driven congestion target variable was generated using quartile-based categorisation.

These engineered features provide a strong foundation for the visualisation and machine learning tasks that follow in subsequent stages of the project.
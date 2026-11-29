# Part 2 – Methodology and Findings Report

## Smart City Traffic Analytics Pipeline

### Overview

This project developed a reproducible Python-based traffic analytics pipeline using the Metro Interstate Traffic Volume dataset. The objective was to transform raw traffic data into a clean, analysis-ready and machine-learning-ready dataset while ensuring traceability, reproducibility and usability through logging, visualisation and a command-line analytics application.

The workflow was implemented using Python, Pandas, NumPy and Matplotlib and built upon the findings obtained during Part 1 of the capstone project.

---

## Methodology

### Data Pipeline Construction

A multi-stage data pipeline was developed to load, validate and clean the raw traffic dataset.

Key activities included:

- Loading the CSV dataset using exception handling.
- Validating dataset schema before processing.
- Standardising categorical variables.
- Parsing and validating date and time values.
- Identifying and removing duplicate records.
- Detecting invalid temperature values and rainfall outliers.
- Replacing invalid observations using monthly median imputation.
- Saving a cleaned dataset for downstream analysis.

Comprehensive logging was implemented throughout the pipeline to provide a complete audit trail of processing activities.

---

### Feature Engineering

Several machine-learning-ready features were generated using Pandas and NumPy.

#### Time Features

- Hour
- DayOfWeek
- IsWeekend
- Hour_Sin
- Hour_Cos

#### Weather Features

- One-hot encoded weather categories
- HasPrecipitation indicator

#### Numerical Features

- Scaled temperature values
- Scaled traffic volume values

#### Target Variable

A data-driven congestion category was created using traffic-volume quartiles:

- Low
- Medium
- High

This approach created a balanced target variable suitable for future predictive modelling.

---

### Data Visualisation

Three Matplotlib visualisations were created to explore traffic patterns and relationships:

1. Average Traffic Volume by Hour
2. Weekday vs Weekend Traffic
3. Temperature vs Traffic Volume

All figures were automatically saved to disk and recorded through logging.

---

### Traffic Analytics Application

A command-line Traffic Analytics Application was developed to allow users to interact with the processed dataset.

The application supports:

- Querying traffic information for a specific date and time.
- Identifying peak traffic periods.
- Comparing weekday and weekend traffic.
- Identifying recommended low-traffic travel periods.

Input validation and error handling were implemented to ensure robust operation.

---

## Key Findings

### Hourly Traffic Patterns

Traffic demand exhibits strong daily patterns.

The highest average traffic volume occurs during the afternoon commuting period, with peak traffic observed at approximately 4:00 PM. Traffic volume decreases significantly during late-night and early-morning hours.

This demonstrates that daily travel behaviour is highly predictable and can support proactive congestion management strategies.

---

### Weekday vs Weekend Behaviour

Average traffic volume is substantially higher on weekdays compared with weekends.

This finding indicates that commuting and work-related travel contribute significantly to overall traffic demand across the study area.

---

### Temperature and Traffic Relationship

The temperature versus traffic visualisation revealed considerable variation across all temperature ranges.

Although traffic volume tends to increase slightly during warmer periods, temperature alone appears to be a weak predictor of congestion and should be used alongside temporal and weather-related features.

---

### Benefits of Feature Engineering

The engineered features successfully transformed a raw traffic dataset into a machine-learning-ready dataset by capturing:

- Temporal behaviour
- Weather conditions
- Traffic intensity
- Seasonal and cyclical effects

These features provide a strong foundation for future predictive modelling activities.

---

## Logging and Reproducibility

Logging was implemented across all project components.

Dedicated log files were generated for:

- Data pipeline execution
- Feature engineering
- Visualisation generation
- Application usage

Log records include timestamps, log levels, module names and descriptive messages, providing a clear processing history and supporting reproducibility.

---

## Conclusion

Part 2 successfully transformed the original traffic dataset into a reproducible analytics workflow consisting of data cleaning, feature engineering, visualisation and interactive querying capabilities.

The resulting pipeline provides a reliable foundation for machine learning and traffic prediction tasks in future project stages. The findings confirm that traffic behaviour is strongly influenced by temporal patterns, particularly commuting periods, while weather and temperature play supporting roles. The completed workflow demonstrates sound data engineering practices, effective logging implementation and strong reproducibility principles.
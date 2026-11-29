# Task 1 – Data Pipeline Construction Report

## Objective

The objective of this task was to build a robust and reproducible Python data pipeline capable of loading, validating, cleaning and preparing the Metro Interstate Traffic Volume dataset for subsequent analysis and machine learning tasks.

The pipeline was implemented in `pipeline.py` and incorporates exception handling, schema validation, data cleaning, logging and output generation.

---

# 1. Data Loading

The raw dataset located in:

```text
data/raw/Metro_Interstate_Traffic_Volume.csv
```

was loaded using Pandas.

The pipeline uses structured exception handling to manage potential file-related and parsing errors.

Implemented exceptions include:

- FileNotFoundError
- pandas.errors.ParserError

All loading events are recorded using Python's logging module.

### Logging Evidence

```text
INFO - Dataset loaded successfully. Rows=48204, Columns=9
```

### Outcome

The dataset was successfully loaded with:

- 48,204 rows
- 9 columns

---

# 2. Schema Validation

Before performing any data processing operations, the pipeline validates the expected dataset structure.

Expected columns:

- holiday
- temp
- rain_1h
- snow_1h
- clouds_all
- weather_main
- weather_description
- date_time
- traffic_volume

If any required columns are missing, the pipeline terminates and records an error in the log file.

### Logging Evidence

```text
INFO - Schema validation completed successfully.
```

### Outcome

All expected columns were present and the dataset passed schema validation.

---

# 3. Data Cleaning

Several cleaning operations were performed to improve data quality and consistency.

## 3.1 Standardising Categorical Values

Categorical fields were standardised to ensure consistency.

Examples include:

- Removing leading and trailing whitespace
- Converting weather categories to a consistent title-case format
- Normalising weather descriptions

### Logging Evidence

```text
INFO - Categorical value standardization completed.
```

---

## 3.2 Date and Time Validation

The date_time field was converted to a valid DateTime format using Pandas.

Invalid date values would be identified and removed if encountered.

### Logging Evidence

```text
INFO - DateTime parsing completed successfully.
```

### Outcome

The date field was successfully converted to a standard DateTime format.

---

## 3.3 Duplicate Detection and Removal

Duplicate observations were identified and removed from the dataset.

### Logging Evidence

```text
WARNING - Removed 17 duplicate rows.
```

### Outcome

A total of 17 duplicate records were removed.

---

# 4. Outlier Detection

The pipeline detects impossible or physically implausible observations.

## Temperature Validation

Records with temperature values less than or equal to 0 Kelvin were classified as invalid.

### Logging Evidence

```text
WARNING - Detected 10 invalid temperature values.
```

---

## Rainfall Validation

Records containing rainfall measurements greater than 9,000 mm were classified as rainfall outliers.

### Logging Evidence

```text
WARNING - Detected 1 rainfall outliers.
```

### Outcome

Invalid temperature and rainfall observations were successfully identified.

---

# 5. Median-Based Imputation

To preserve dataset integrity, invalid values were replaced using monthly median values rather than a single global average.

Monthly median imputation was implemented using:

- loops
- conditional logic
- month-specific grouping

This approach preserves seasonal patterns and provides more realistic replacement values.

### Logging Evidence

```text
WARNING - Imputed 10 invalid temperature values using monthly median.

WARNING - Imputed 1 rainfall outliers using monthly median.
```

### Outcome

All identified outliers were successfully imputed using month-specific median values.

---

# 6. Output Generation

The cleaned dataset was saved to:

```text
data/processed/traffic_cleaned.csv
```

### Logging Evidence

```text
INFO - Cleaned dataset saved to ../../data/processed/traffic_cleaned.csv
```

### Outcome

A cleaned and analysis-ready dataset was generated for subsequent feature engineering and visualisation tasks.

---

# 7. Logging and Reproducibility

The pipeline uses Python's logging module throughout execution.

Logging levels used:

- INFO
- WARNING
- ERROR

Benefits include:

- Traceability of all processing steps
- Auditability of data modifications
- Easier debugging and maintenance
- Reproducible execution workflow

Each cleaning action generates a separate log entry to provide a clear processing history.

# 8. Use of Loop and Conditionals
The pipeline explicitly uses loops and conditional logic during the outlier-imputation stage.

A for-loop iterates through each month in the dataset and calculates month-specific median values for temperature and rainfall. Conditional masks are then applied to identify invalid observations within each month and replace them with the corresponding monthly median.

This approach preserves seasonal patterns and avoids the use of a single global replacement value across the entire dataset.
---

# Conclusion

A robust and reproducible data pipeline was successfully developed to load, validate, clean and prepare the Metro Interstate Traffic Volume dataset. The pipeline incorporates schema validation, duplicate removal, outlier detection, median-based imputation and comprehensive logging.

The cleaned dataset generated by this pipeline will serve as the foundation for feature engineering, visualisation and machine learning activities in subsequent stages of the project.


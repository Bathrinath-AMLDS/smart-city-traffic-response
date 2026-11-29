# Smart City Traffic Response

## Project Overview

This capstone project analyses interstate traffic data using SQL, Power BI, Python and machine learning techniques.

The project is divided into multiple phases:

- Part 1 – Data Analytics
- Part 2 – Python Analytics Pipeline
- Part 3 – Machine Learning and AI

---

## Repository Structure

```text
data/
part1_data_analytics/
part2_python_pipeline/
README.md
```

---

## Part 1 Deliverables

- SQL Analysis
- Statistical Analysis
- Probability Analysis
- Power BI Dashboard
- Data Analytics Insights Report

---

## Part 2 Deliverables

### Task 1

Data Pipeline Construction

```bash
python pipeline.py
```

### Task 2

Feature Engineering

```bash
python feature_engineering.py
```

### Task 3

Visualisation

```bash
python visualisations.py
```

### Task 4

Traffic Analytics Application

```bash
python app.py
```

---

## Logging Configuration

The project uses Python's logging module to provide traceable and reproducible execution.

### Log Files

- logs/pipeline.log
- logs/feature_engineering.log
- logs/visualisations.log
- logs/app.log

### Log Format

```text
Timestamp - Log Level - Module Name - Message
```

Example:

```text
2026-11-29 12:05:00,360 - INFO - pipeline - Dataset loaded successfully.
```

### Logging Levels

#### DEBUG

Used for intermediate calculations such as:

- Quartile thresholds
- Scaling ranges

#### INFO

Used for normal execution events such as:

- Data loading
- Feature engineering
- Figure generation
- Application commands

#### WARNING

Used for recoverable issues such as:

- Duplicate rows removed
- Outlier detection
- Data imputation

#### ERROR

Used for failures and invalid user input.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- SQLite
- Power BI
- Git and GitHub

---

## Author

Bathrinath Aravamudhan
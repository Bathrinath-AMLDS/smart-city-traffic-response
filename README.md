# Smart City Traffic Response Capstone

## Overview

The Smart City Traffic Response project applies data analytics, machine learning, MLOps and responsible AI principles to analyse and predict traffic patterns using historical traffic and weather data.

The project follows a complete end-to-end analytics and AI lifecycle:

1. Data Analytics
2. Python Data Processing
3. Machine Learning
4. MLOps and Deployment Simulation
5. Responsible and Sustainable AI

The objective is to demonstrate how data-driven techniques can support intelligent transportation and smart-city decision-making.

---

# Dataset Statement

This project uses the **Metro Interstate Traffic Volume Dataset**.

A dedicated traffic accident dataset was **not used** in this project.

Traffic volume was therefore treated as a **documented proxy** for congestion and traffic-risk conditions when developing:

- Predictive models
- Recommendation systems
- Deployment simulations
- Monitoring workflows

This limitation is discussed within the Responsible and Sustainable AI assessment.

---

# Repository Structure

```text
smart-city-traffic-response/

├── data/
│
├── part1_data_analytics/
│
├── part2_python/
│
├── part3_machine_learning/
│
├── README.md
│
└── .gitignore
```
Part 1 – Data Analytics
Contains SQL analysis, statistics, Power BI dashboards and traffic insights.

Part 2 – Python
Contains feature engineering, data pipelines, visualisations, CLI application and logs.

Part 3 – Machine Learning
Contains supervised learning, unsupervised learning, deep learning, MLflow tracking, recommendation systems, deployment simulation, monitoring and responsible AI documentation.

Key Part 3 Deliverables
Machine Learning Models
MLflow Experiment Tracking
Traffic Recommendation System
Flask Deployment Simulation
Monitoring Dashboard
Responsible AI Report
Final Capstone Report

Location:
part3_machine_learning/
---

# Part 1 – Data Analytics

The data analytics section focuses on exploratory analysis and business understanding.

Contents include:

- SQL analysis
- Statistical analysis
- Power BI dashboards
- Traffic insight reporting

Directory:

```text
part1_data_analytics/
```

---

# Part 2 – Python Development

The Python section focuses on feature engineering and pipeline development.

Contents include:

- Data processing pipelines
- Feature engineering
- Data visualisation
- CLI application
- Logging

Directory:

```text
part2_python/
```

---

# Part 3 – Machine Learning and MLOps

The machine learning section contains all predictive modelling and deployment activities.

Directory:

```text
part3_machine_learning/
```

---

## Task 1 – Supervised Learning

Models implemented:

- Linear Regression
- Random Forest Regressor

Objective:

- Predict traffic volume

---

## Task 2 – Unsupervised Learning

Techniques implemented:

- K-Means Clustering
- Association Rule Mining

Objective:

- Discover hidden traffic patterns

---

## Task 3 – Deep Learning and Explainability

Techniques implemented:

- LSTM Neural Network
- SHAP Explainability

Objective:

- Forecast traffic volume and explain model behaviour

---

## Task 4 – Advanced AI Technique

Technique implemented:

- MLflow Experiment Tracking

Capabilities:

- Experiment management
- Parameter logging
- Metric logging
- Model comparison

---

## Task 5 – Traffic Recommendation System

Features:

- Travel timing recommendations
- Weather-aware recommendations
- Low-traffic period identification

Example:

> "For a weekday journey, consider travelling between 02:00 and 03:00 when traffic volumes are typically lower."

---

## Task 6 – MLOps and Deployment Simulation

Components:

- Model versioning
- Flask deployment mock-up
- Feature drift monitoring
- PASS/ALERT monitoring dashboard

---

## Task 7 – Responsible and Sustainable AI

Topics covered:

- Bias and fairness analysis
- Dataset limitations
- Governance
- Sustainability
- Responsible AI recommendations

---

# Key Results

## Best Traditional Machine Learning Model

Random Forest Regressor

Performance:

```text
MAE  = 253.97

RMSE = 454.78

R²   = 0.9483
```

---

## Deep Learning Model

LSTM Neural Network

Successfully modelled temporal traffic patterns and provided strong predictive performance.

---

## Recommendation System

Generated practical travel recommendations based on:

- Time of day
- Day type
- Weather conditions

---

# MLOps Components

Implemented:

- MLflow experiment tracking
- Model versioning
- Deployment simulation
- Monitoring
- Alerting

The project demonstrates a simplified production-oriented machine learning workflow.

---

# Reports

Project reports can be found in:

```text
part1_data_analytics/
part2_python/
part3_machine_learning/reports/
```

The consolidated Part 3 summary report is available in:

```text
part3_machine_learning/capstone_part3_final_report.md
```



---

# How to Run

## Environment

```bash
conda activate capstone
```

## Execute Notebooks

Run in sequence:

```text
Task 1 – Supervised Learning
Task 2 – Unsupervised Learning
Task 3 – Deep Learning
Task 4 – MLflow Experiment Tracking
Task 5 – Recommendation System
Task 6 – MLOps and Deployment Simulation
Task 7 – Responsible AI
```

---

# Author
Bathrinath Aravamudhan
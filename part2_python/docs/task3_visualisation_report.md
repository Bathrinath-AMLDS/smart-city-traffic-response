# Task 3 – Traffic Pattern Visualisation Report

## Objective

The objective of this task was to explore and communicate meaningful traffic patterns using Matplotlib visualisations. Using the feature-engineered dataset created in Task 2, multiple visualisations were developed to identify trends, relationships and traffic behaviours that may support future predictive analytics and traffic management initiatives.

The visualisations were generated using Python and Matplotlib and saved automatically as image files. Logging was used to confirm successful figure creation and storage.

---

# 1. Traffic Demand by Hour

## Visualisation

**File:**

```text
traffic_by_hour.png
```

* Figure 1: Average Traffic Volume by Hour*
![alt text](traffic_by_hour.png)

## Description

This line chart shows the average traffic volume observed during each hour of the day.

## Interpretation

Several clear traffic patterns can be observed:

- Traffic volume is lowest during the early morning hours between approximately 2:00 AM and 4:00 AM.
- Traffic increases rapidly from approximately 5:00 AM onwards as commuting activity begins.
- A morning peak is visible around 7:00 AM to 8:00 AM.
- Traffic reaches its highest level at approximately 4:00 PM (Hour 16).
- Traffic volume gradually decreases throughout the evening.

These findings indicate strong commuter-driven traffic behaviour and suggest that congestion mitigation efforts should focus on afternoon peak periods.

---

# 2. Weekday vs Weekend Traffic

## Visualisation

**File:**

```text
weekday_vs_weekend.png
```

* Figure 2: Weekday vs Weekend Traffic*
![alt text](weekday_vs_weekend.png)

## Description

This bar chart compares average traffic volume on weekdays and weekends.

## Interpretation

The chart shows a noticeable difference between weekday and weekend traffic volumes.

Key observations include:

- Weekday traffic volume is substantially higher than weekend traffic volume.
- Work-related travel and commuting activity appear to be major contributors to overall traffic demand.
- Weekend traffic remains significant but is generally lower and more dispersed.

This pattern suggests that transportation planning strategies should primarily focus on weekday commuting periods.

---

# 3. Temperature vs Traffic Volume

## Visualisation

**File:**

```text
temperature_vs_traffic.png
```

* Figure 3: Temperature vs Traffic Volume*
![alt text](temperature_vs_traffic.png)
## Description

This scatter plot examines the relationship between temperature and traffic volume.

## Interpretation

The plot indicates substantial variability in traffic volume across all temperature ranges.

Key observations include:

- Traffic occurs under a wide range of temperatures.
- No strong linear relationship is visually apparent.
- Higher temperatures appear to be associated with slightly increased traffic volumes; however, the trend remains weak.
- Considerable variation exists throughout the dataset regardless of temperature.

These observations support the correlation analysis completed in Part 1, which demonstrated only a weak relationship between temperature and traffic volume.

---

# 4. Logging Evidence

Python's logging module was used to record all visualisation activities.

### Log Output

```text
INFO - Loaded dataset with 48187 rows and 30 columns.

INFO - Figure saved: ../output/figures/traffic_by_hour.png

INFO - Figure saved: ../output/figures/weekday_vs_weekend.png

INFO - Figure saved: ../output/figures/temperature_vs_traffic.png

INFO - All visualisations created successfully.
```

### Purpose

Logging provides:

- Verification that each visualisation was successfully generated.
- Confirmation that output files were saved correctly.
- Reproducibility and traceability of the visualisation workflow.

---

# Output Files

Generated visualisations:

```text
output/figures/traffic_by_hour.png

output/figures/weekday_vs_weekend.png

output/figures/temperature_vs_traffic.png
```

---

# Conclusion

Three traffic visualisations were successfully created using Matplotlib to explore temporal and environmental traffic patterns.

The analysis revealed:

- Strong hourly traffic patterns with peak traffic occurring around 4:00 PM.
- Significantly higher traffic volumes during weekdays compared with weekends.
- A weak relationship between temperature and traffic volume.

These visualisations provide useful insights into traffic behaviour and establish a foundation for future predictive modelling and congestion forecasting activities in later stages of the project.
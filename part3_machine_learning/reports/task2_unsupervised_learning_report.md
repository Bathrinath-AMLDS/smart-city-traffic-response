# Task 2 – Unsupervised Machine Learning Report

## Objective

The objective of this task was to apply unsupervised machine learning techniques to identify meaningful traffic patterns and relationships within the Interstate Traffic Volume dataset.

Two approaches were implemented:

1. K-Means Clustering
2. Association Rule Mining (Apriori)

As no labelled target variable is required for unsupervised learning, these techniques were used to discover naturally occurring traffic conditions and identify relationships between traffic, weather and time-related variables.

---

# K-Means Clustering

## Objective

The clustering task aimed to group similar traffic conditions into meaningful categories using traffic volume, temporal information and weather-related features.

### Features Used

The following variables were selected:

- Hour
- Traffic Volume
- Scaled Temperature
- HasPrecipitation
- Cloud Coverage

These variables capture key aspects of traffic behaviour and weather conditions.

---

## Data Preparation

Before clustering, the selected features were standardised using StandardScaler to ensure that variables with larger numerical ranges did not dominate the clustering process.

---

## Determining the Number of Clusters

The Elbow Method was used to determine an appropriate number of clusters.

### Result

The elbow point occurred at approximately:

![alt text](image-4.png)

```text
k = 4
```


Therefore, four clusters were selected for the final K-Means model.

---

## Cluster Quality Evaluation

The Silhouette Score was calculated to evaluate cluster separation and cohesion.

### Result

```text
Silhouette Score = 0.3190
```

### Interpretation

A score of 0.3190 indicates moderate cluster separation.

Given the complexity of real-world traffic and weather patterns, this result demonstrates that the clustering algorithm successfully identified meaningful traffic condition groups while acknowledging some natural overlap between traffic states.

---

## Cluster Summary

![alt text](image-5.png)

| Cluster | Hour | Traffic Volume | Temp (Scaled) | Precipitation | Cloud Coverage |
|----------|------:|--------------:|--------------:|--------------:|--------------:|
| 0 | 14.57 | 4190.62 | 0.53 | 0.00 | 83.06 |
| 1 | 2.98 | 830.45 | 0.52 | 0.00 | 42.35 |
| 2 | 14.86 | 4212.46 | 0.63 | 0.00 | 10.91 |
| 3 | 11.09 | 3282.77 | 0.66 | 1.00 | 69.80 |

---

## Cluster Sizes

| Cluster | Records |
|----------|---------:|
| 0 | 17,363 |
| 1 | 12,495 |
| 2 | 14,804 |
| 3 | 3,525 |

The clusters are reasonably distributed and no cluster contains an excessively small number of observations.

---

## Cluster Interpretation

![alt text](image-6.png)

### Cluster 0 – Cloudy Peak-Traffic Conditions

Characteristics:

- High traffic volume
- Afternoon hours
- Heavy cloud coverage
- No precipitation

Interpretation:

This cluster represents busy daytime traffic occurring under heavily overcast weather conditions.

---

### Cluster 1 – Overnight Low-Traffic Conditions

Characteristics:

- Very low traffic volume
- Early morning hours
- Low congestion

Interpretation:

This cluster represents overnight travel periods with minimal road demand and low congestion.

---

### Cluster 2 – Clear-Weather Peak Traffic

Characteristics:

- High traffic volume
- Afternoon hours
- Clear weather conditions
- Minimal cloud coverage

Interpretation:

This cluster represents typical commuter traffic occurring during favourable weather conditions.

---

### Cluster 3 – Wet-Weather Traffic Conditions

Characteristics:

- Active precipitation
- Moderate traffic volume
- Significant cloud coverage

Interpretation:

This cluster represents traffic conditions occurring during rainfall or adverse weather events that may affect travel behaviour.

---

# Association Rule Mining

## Objective

Association Rule Mining was applied to identify recurring relationships between:

- Time of day
- Weather conditions
- Weekday type
- Congestion level

The Apriori algorithm was used to generate frequent itemsets and association rules.

Rules were ranked using Lift, as Lift measures how much more frequently events occur together than would be expected by chance.

---

![alt text](image-7.png)

## Rule Generation

The following variables were discretised:

### Time Categories

- Morning
- Afternoon
- Evening
- Night

### Day Type

- Weekday
- Weekend

### Weather Category

- Clear
- Clouds
- Rain
- Snow
- Thunderstorm

### Congestion Category

- Low
- Medium
- High
- Severe

The Apriori algorithm generated 88 association rules.

---

# Highest-Lift Rules

## Rule 1

```text
Night
→ Clear Weather + Low Congestion
```

### Lift

```text
3.34
```

### Interpretation

Traffic observed during night-time periods is significantly more likely to occur under clear weather and low-congestion conditions than would be expected by chance.

---

## Rule 2

```text
Night + Weekday
→ Low Congestion
```

### Lift

```text
3.14
```

### Interpretation

Overnight traffic on weekdays is strongly associated with low congestion levels.

---

## Rule 3

```text
Low Congestion
→ Night + Weekday
```

### Lift

```text
3.14
```

### Interpretation

Most low-congestion observations occur during weekday overnight periods.

---

## Rule 4

```text
Night + Clear Weather
→ Low Congestion
```

### Lift

```text
3.13
```

### Interpretation

Clear weather combined with night-time travel substantially increases the likelihood of low congestion conditions.

---

# Key Insights

Several important traffic patterns were identified:

1. Time of day is the strongest driver of congestion patterns.
2. Night-time traffic consistently exhibits lower congestion levels.
3. Clear weather conditions are strongly associated with smoother traffic flow.
4. Rainfall creates a distinct traffic condition cluster and frequently appears in higher-congestion situations.
5. Afternoon and commuter-period traffic forms separate high-volume traffic clusters.

These findings are consistent with observations from Parts 1 and 2 of the capstone project.

---

# Logging and Reproducibility

The notebook uses Python's logging module to record key processing stages.

Logged events include:

- Dataset loading
- Feature scaling
- Elbow Method execution
- K-Means clustering
- Silhouette score calculation
- Cluster summary generation
- Association rule generation
- Rule export

This logging approach improves reproducibility and provides a traceable record of all analytical steps.

![alt text](image-8.png)

---

# Conclusion

K-Means clustering successfully identified four meaningful traffic-condition groups, including overnight low-traffic periods, clear-weather commuter traffic, cloudy peak-traffic conditions and wet-weather traffic states.

Association Rule Mining revealed strong relationships between night-time travel, weekday conditions and low congestion levels. The strongest rules consistently highlighted time of day as the dominant factor influencing traffic behaviour.

Together, clustering and association rule mining provided valuable insight into the structure of traffic conditions and produced actionable findings that support intelligent mobility analysis and future predictive modelling tasks.
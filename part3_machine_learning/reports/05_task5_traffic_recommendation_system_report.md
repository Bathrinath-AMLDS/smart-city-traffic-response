# Task 5 – Traffic Recommendation System

## Objective

The objective of this task was to transform the analytical insights and machine learning outputs developed in previous tasks into a practical traffic recommendation system.

Because the dataset represents a single traffic corridor rather than multiple alternative routes, the recommendation system focuses on identifying optimal travel times rather than route selection.

The system aims to assist travellers by recommending lower-congestion travel periods based on historical traffic patterns.

---

# Problem Context

Traffic congestion significantly affects travel efficiency, journey time reliability and overall transportation system performance.

Analysis performed in previous tasks revealed that traffic volume is strongly influenced by:

- Time of day
- Day type (weekday versus weekend)
- Weather conditions

These findings were used to build a recommendation engine capable of identifying lower-traffic travel windows.

---

# Recommendation Strategy

The recommendation system uses historical traffic observations to identify periods associated with lower traffic demand.

Recommendations are generated using:

- Average hourly traffic volume
- Weekday travel patterns
- Weekend travel patterns
- Wet-weather traffic conditions

The approach provides a practical decision-support mechanism without requiring additional route data.

---

# Dataset Used

The engineered dataset from previous tasks was used:

```text
traffic_features.csv
```

Dataset size:

```text
48,187 observations
30 features
```

Target variable:

```text
traffic_volume
```

Relevant recommendation features:

- Hour
- DayOfWeek
- IsWeekend
- HasPrecipitation
- traffic_volume

---

# Methodology

## Step 1 – Aggregate Traffic Volume

Historical traffic volume was grouped by:

```text
Hour
```

and separated into:

```text
Weekday traffic
Weekend traffic
```

Average traffic volumes were then calculated for each hour of the day.

---

## Step 2 – Identify Low-Traffic Periods

The hours with the lowest average traffic volumes were selected.

The system identified:

- Top 5 weekday travel periods
- Top 5 weekend travel periods
- Top 3 wet-weather travel periods

---

## Step 3 – Generate Recommendations

A recommendation generator converted the analytical results into user-friendly travel advice.

Example:

"For a weekday journey, consider travelling between 02:00 and 03:00. Historical traffic volumes average approximately 302 vehicles, which is lower than peak travel periods."

---

# Weekday Recommendations

The five lowest-traffic weekday periods were identified as:

| Hour | Average Traffic Volume |
|----------|----------:|
| 02:00 – 03:00 | 301.98 |
| 03:00 – 04:00 | 362.29 |
| 01:00 – 02:00 | 396.91 |
| 00:00 – 01:00 | 651.69 |
| 04:00 – 05:00 | 832.66 |

These periods consistently exhibited lower traffic activity compared with daytime commuting hours.

---

# Weekend Recommendations

The five lowest-traffic weekend periods were identified as:

| Hour | Average Traffic Volume |
|----------|----------:|
| 04:00 – 05:00 | 375.42 |
| 03:00 – 04:00 | 393.61 |
| 02:00 – 03:00 | 611.17 |
| 05:00 – 06:00 | 639.24 |
| 01:00 – 02:00 | 805.72 |

Weekend travel patterns differed slightly from weekday behaviour but continued to show lowest traffic volumes during overnight and early-morning periods.

---

# Weather-Aware Recommendations

To incorporate environmental conditions, the recommendation engine analysed periods associated with precipitation.

The three lowest-traffic wet-weather periods were:

| Hour | Average Traffic Volume |
|----------|----------:|
| 03:00 – 04:00 | 372.02 |
| 02:00 – 03:00 | 375.31 |
| 01:00 – 02:00 | 479.60 |

The system uses these observations to generate travel recommendations during adverse weather conditions.

---

# Example Recommendations

## Weekday

"For a weekday journey, consider travelling between 02:00 and 03:00. Historical traffic volumes average approximately 302 vehicles, which is lower than peak travel periods."

## Weekend

"For a weekend journey, consider travelling between 04:00 and 05:00. Historical traffic volumes average approximately 375 vehicles, which is lower than peak travel periods."

## Wet Weather

"For journeys during wet weather, consider travelling between 03:00 and 04:00. Historical traffic volumes are typically lower during this period."

---

# Relationship to Previous Tasks

The recommendation system directly incorporates findings from previous tasks.

### Task 1 – Supervised Learning

Feature importance analysis identified time-related variables as the most influential predictors of traffic demand.

### Task 2 – Unsupervised Learning

Clustering and association-rule mining revealed recurring temporal traffic patterns and congestion behaviours.

### Task 3 – Deep Learning

LSTM forecasting demonstrated that traffic volume follows strong sequential and cyclical daily patterns.

Together, these findings provided the foundation for generating effective travel recommendations.

---

# Benefits of the Recommendation System

The system provides:

- Practical travel guidance
- Reduced congestion exposure
- Improved travel planning
- Interpretable recommendations
- Data-driven decision support

The recommendations can be incorporated into future intelligent mobility and smart-city applications.

---

# Limitations

Several limitations should be considered.

## Single-Corridor Dataset

The dataset represents a single traffic corridor and therefore cannot recommend alternative routes.

## Historical Basis

Recommendations are based on historical observations and may not fully reflect future incidents or special events.

## User Convenience

Although overnight periods typically exhibit the lowest traffic volumes, these periods may not always be practical for travellers.

## External Factors

Unexpected road closures, accidents and major public events are not incorporated into the recommendation process.

---

# Conclusion

A traffic recommendation system was successfully developed using historical traffic demand patterns.

The system identifies lower-congestion travel periods by analysing:

- Time of day
- Day type
- Weather conditions

and converts these insights into plain-language travel recommendations.

Results indicate that overnight and early-morning periods generally experience the lowest traffic volumes and can therefore provide more efficient travel opportunities.

The recommendation system demonstrates how machine learning insights can be transformed into practical decision-support tools for intelligent transportation systems and smart-city environments.
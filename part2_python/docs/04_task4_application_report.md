# Task 4 – Mini Traffic Analytics Application Report

## Objective

The objective of this task was to develop a command-line Traffic Analytics Application that allows users to interact with the processed traffic dataset and retrieve useful traffic insights on demand.

The application uses the feature-engineered dataset generated in Task 2 and provides multiple analytical queries through a menu-driven interface. Logging was implemented to record user commands, input parameters and application errors.

---

# Application Overview

The application was developed using Python and Pandas and provides an interactive command-line interface (CLI) for exploring traffic patterns.

The application loads the processed dataset:

```text
data/processed/traffic_features.csv
```

Users can select menu options to perform various traffic-related analyses without directly accessing the dataset.

---

# Implemented Commands

The application supports four analytical commands.

## 1. Query Traffic for a Specific Date and Time

### Description

Allows users to enter a specific date and time and retrieve the corresponding traffic and weather information.

### Example Input

```text
2016-09-05 14:00:00
```

### Example Output

```text
Traffic Volume : 4134
Weather        : Clouds
Temperature    : 297.78 K
```

### Purpose

Provides quick access to historical traffic and weather conditions for a specific observation.

---

## 2. Identify Peak Traffic Hours

### Description

Calculates the average traffic volume for each hour of the day and displays the highest traffic periods.

### Example Output

```text
Hour 16 : 5663.76
Hour 17 : 5310.08
Hour 15 : 5240.46
Hour 18 : 4264.14
Hour 14 : 4240.85
```

### Purpose

Helps identify recurring congestion periods and peak commuting hours.

---

## 3. Compare Weekday and Weekend Traffic

### Description

Compares average traffic volumes between weekdays and weekends.

### Example Output

```text
Weekday Average Traffic : 3533.29

Weekend Average Traffic : 2570.70
```

### Purpose

Provides insight into behavioural differences between workday and leisure travel patterns.

---

## 4. Recommended Travel Periods

### Description

Identifies the hours with the lowest average traffic volume.

### Example Output

```text
Hour 3 : 373.10
Hour 2 : 399.80
Hour 1 : 491.85
Hour 4 : 695.58
Hour 0 : 802.56
```

### Purpose

Supports travel planning by identifying less congested travel periods.

---

# Input Validation and Error Handling

Input validation was implemented to ensure that users provide correctly formatted values.

For the datetime query function, user input is validated using Pandas datetime parsing.

Invalid inputs are handled gracefully without causing the application to crash.

### Example Invalid Input

```text
abc123
```

### User Output

```text
Invalid date format.
```

### Logged Error

```text
ERROR - traffic_app - Invalid datetime supplied: abc123
```

This approach improves user experience and ensures robust program execution.

---

# Logging Implementation

Python's logging module was used throughout the application.

### Logged Events

The following actions are recorded:

- Command execution
- User-supplied arguments
- Application startup and shutdown
- Input validation failures
- Application errors

### Sample Log Entries

```text
INFO - traffic_app - Command=query_datetime Argument=2016-09-05 14:00:00

INFO - traffic_app - Command=peak_traffic_hours

INFO - traffic_app - Command=weekday_vs_weekend

INFO - traffic_app - Command=recommended_travel_times

INFO - traffic_app - Application closed.

ERROR - traffic_app - Invalid datetime supplied: abc123
```

### Benefits

Logging provides:

- Traceability of user interactions
- Auditable execution history
- Easier debugging and maintenance
- Reproducibility of application behaviour

---

# Screenshots

Include screenshots demonstrating:

### Figure 1

Query traffic for a specific date and time.
![alt text](<traffic for a specific date and time-1.png>)

### Figure 2

Identify peak traffic hours.
![alt text](<peak traffic hours-1.png>)

### Figure 3

Compare weekday and weekend traffic.
![alt text](<weekday and weekend traffic-1.png>)

### Figure 4

Recommended travel periods.
![alt text](<Recommended travel periods-1.png>)

### Figure 5

Invalid date input and error handling.
![alt text](<error handling-1.png>)

### Figure 6

Application log file.
![alt text](<Application log file-1.png>)

---

# Conclusion

A functional command-line Traffic Analytics Application was successfully developed using Python and Pandas. The application provides multiple analytical queries that allow users to investigate traffic patterns, compare traffic behaviours and identify less congested travel periods.

Input validation, structured logging and error handling were implemented to ensure reliability, usability and reproducibility. The application demonstrates how processed traffic data can be transformed into a practical decision-support tool for traffic analysis and planning.
import pandas as pd
import logging
from pathlib import Path

# Configure Logging
LOG_DIR = Path("../logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger("pipeline")

# ==========================================
# Define Expected Schema
# ==========================================
EXPECTED_COLUMNS = [
    "holiday",
    "temp",
    "rain_1h",
    "snow_1h",
    "clouds_all",
    "weather_main",
    "weather_description",
    "date_time",
    "traffic_volume"
]

# ==========================================
#Load CSV With Exception Handling
# ==========================================
def load_data(file_path):
    try:
        df = pd.read_csv(file_path)

        logger.info(
            "Dataset loaded successfully. "
            f"Rows={df.shape[0]}, Columns={df.shape[1]}"
        )

        return df

    except FileNotFoundError:
        logger.error(
            f"File not found: {file_path}",
            exc_info=True
        )
        raise

    except pd.errors.ParserError:
        logger.error(
            "CSV parsing error.",
            exc_info=True
        )
        raise
        
# ==========================================
# Validate Schema
# ==========================================
def validate_schema(df):
    missing_columns = [
        col for col in EXPECTED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:

        logger.error(
            f"Missing columns: {missing_columns}"
        )

        raise ValueError(
            f"Schema validation failed. Missing columns: {missing_columns}"
        )

    logger.info(
        "Schema validation completed successfully."
    )

# ==========================================
# Standardise Categorical Values
# ==========================================

def standardize_categorical_values(df):
    """
    Standardize categorical columns.
    """

    df["weather_main"] = (
        df["weather_main"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df["weather_description"] = (
        df["weather_description"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    df["holiday"] = (
        df["holiday"]
        .astype(str)
        .str.strip()
    )

    logger.info(
        "Categorical value standardization completed."
    )

    return df

# ==========================================
#Parse and Validate DateTime
# ==========================================
def parse_datetime(df):

    df["date_time"] = pd.to_datetime(
        df["date_time"],
        errors="coerce"
    )

    invalid_dates = df["date_time"].isna().sum()

    if invalid_dates > 0:

        logger.warning(
            f"Found {invalid_dates} invalid date values."
        )

        df = df.dropna(subset=["date_time"])

    logger.info(
        "DateTime parsing completed successfully."
    )

    return df

# ==========================================
#Remove Duplicate Rows
# ==========================================
def remove_duplicates(df):

    duplicate_count = df.duplicated().sum()

    if duplicate_count > 0:

        df = df.drop_duplicates()

        logger.warning(
            f"Removed {duplicate_count} duplicate rows."
        )

    else:

        logger.info(
            "No duplicate rows detected."
        )

    return df

# ==========================================
# Detect Impossible Values
# ==========================================
def detect_outliers(df):

    # Invalid temperature
    invalid_temp = df["temp"] <= 0

    invalid_temp_count = invalid_temp.sum()

    # Invalid rainfall
    invalid_rain = df["rain_1h"] > 9000

    invalid_rain_count = invalid_rain.sum()

    logger.warning(
        f"Detected {invalid_temp_count} invalid temperature values."
    )

    logger.warning(
        f"Detected {invalid_rain_count} rainfall outliers."
    )

    return df, invalid_temp, invalid_rain

# ==========================================
# Imputed Values
# ==========================================

def impute_outliers(df, invalid_temp, invalid_rain):

    invalid_temp_count = invalid_temp.sum()
    invalid_rain_count = invalid_rain.sum()

    df["month"] = df["date_time"].dt.month

    for month in df["month"].unique():

        month_mask = df["month"] == month

        temp_median = df.loc[
            month_mask & (~invalid_temp),
            "temp"
        ].median()

        rain_median = df.loc[
            month_mask & (~invalid_rain),
            "rain_1h"
        ].median()

        df.loc[
            month_mask & invalid_temp,
            "temp"
        ] = temp_median

        df.loc[
            month_mask & invalid_rain,
            "rain_1h"
        ] = rain_median

    logger.warning(
        f"Imputed {invalid_temp_count} invalid temperature values using monthly median."
    )

    logger.warning(
        f"Imputed {invalid_rain_count} rainfall outliers using monthly median."
    )

    return df

# ==========================================
# Save Cleaned Dataset
# ==========================================
from pathlib import Path

def save_cleaned_data(df):

    output_dir = Path("../../data/processed")

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = (
        output_dir /
        "traffic_cleaned.csv"
    )

    df.to_csv(
        output_file,
        index=False
    )

    logger.info(
        f"Cleaned dataset saved to {output_file}"
    )


# ==========================================
# Main Function
# ==========================================
def main():

    try:

        data_path = (
            "../../data/raw/"
            "Metro_Interstate_Traffic_Volume.csv"
        )

        # Step 1: Load Data
        df = load_data(data_path)

        # Step 2: Validate Schema
        validate_schema(df)

        # Step 3: Standardise Categories
        df = standardize_categorical_values(df)

        # Step 4: Parse DateTime
        df = parse_datetime(df)

        # Step 5: Remove Duplicates
        df = remove_duplicates(df)

        # Step 6: Detect Outliers
        df, invalid_temp, invalid_rain = detect_outliers(df)

        # Step 7: Impute Outliers
        df = impute_outliers(
            df,
            invalid_temp,
            invalid_rain
        )

        # Step 8: Save Cleaned Data
        save_cleaned_data(df)

        logger.info(
            "Data pipeline completed successfully."
        )

    except Exception:

        logger.error(
            "Pipeline failed.",
            exc_info=True
        )


if __name__ == "__main__":
    main()
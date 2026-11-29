import pandas as pd
import numpy as np
import logging
from pathlib import Path

# ==========================================
# Logging Configuration
# ==========================================

LOG_DIR = Path("../logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "feature_engineering.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger("feature_engineering")

# ==========================================
# Load Cleaned Dataset
# ==========================================

def load_cleaned_data():

    file_path = "../../data/processed/traffic_cleaned.csv"

    df = pd.read_csv(file_path)

    logger.info(
        f"Dataset before feature engineering: "
        f"{df.shape[0]} rows, "
        f"{df.shape[1]} columns."
    )

    return df


# ==========================================
# Feature Engineering
# ==========================================

def create_features(df):

    # Ensure datetime format
    df["date_time"] = pd.to_datetime(df["date_time"])

    # ------------------------------
    # Time Features
    # ------------------------------

    df["Hour"] = df["date_time"].dt.hour

    df["DayOfWeek"] = df["date_time"].dt.dayofweek

    df["IsWeekend"] = np.where(
        df["DayOfWeek"] >= 5,
        1,
        0
    )

    # Cyclical Encoding
    df["Hour_Sin"] = np.sin(
        2 * np.pi * df["Hour"] / 24
    )

    df["Hour_Cos"] = np.cos(
        2 * np.pi * df["Hour"] / 24
    )

    # ------------------------------
    # Weather Features
    # ------------------------------

    weather_encoded = pd.get_dummies(
        df["weather_main"],
        prefix="Weather"
    )

    df = pd.concat(
        [df, weather_encoded],
        axis=1
    )

    # Derived Weather Feature

    df["HasPrecipitation"] = np.where(
        (df["rain_1h"] > 0) |
        (df["snow_1h"] > 0),
        1,
        0
    )

    # ------------------------------
    # Numerical Features
    # ------------------------------

    temp_min = df["temp"].min()
    temp_max = df["temp"].max()

    df["temp_scaled"] = (
        (df["temp"] - temp_min)
        /
        (temp_max - temp_min)
    )

    traffic_min = df["traffic_volume"].min()
    traffic_max = df["traffic_volume"].max()

    df["traffic_scaled"] = (
        (df["traffic_volume"] - traffic_min)
        /
        (traffic_max - traffic_min)
    )

    logger.debug(
        f"Temperature scaling range: "
        f"{temp_min} to {temp_max}"
    )

    logger.debug(
        f"Traffic scaling range: "
        f"{traffic_min} to {traffic_max}"
    )

    # ------------------------------
    # Traffic Target
    # ------------------------------

    q1 = df["traffic_volume"].quantile(0.25)
    q3 = df["traffic_volume"].quantile(0.75)

    logger.debug(
        f"Traffic quartiles: "
        f"Q1={q1}, Q3={q3}"
    )

    conditions = [
        df["traffic_volume"] <= q1,
        df["traffic_volume"] >= q3
    ]

    choices = [
        "Low",
        "High"
    ]

    df["CongestionCategory"] = np.select(
        conditions,
        choices,
        default="Medium"
    )

    return df


# ==========================================
# Save Output
# ==========================================

def save_features(df):

    output_file = "../../data/processed/traffic_features.csv"

    df.to_csv(
        output_file,
        index=False
    )

    logger.info(
        f"Dataset after feature engineering: "
        f"{df.shape[0]} rows, "
        f"{df.shape[1]} columns."
    )

    logger.info(
        "Feature engineered dataset saved successfully."
    )


# ==========================================
# Main Function
# ==========================================

def main():

    try:

        df = load_cleaned_data()

        df = create_features(df)

        save_features(df)

        logger.info(
            "Feature engineering completed successfully."
        )

    except Exception:

        logger.error(
            "Feature engineering failed.",
            exc_info=True
        )


if __name__ == "__main__":
    main()
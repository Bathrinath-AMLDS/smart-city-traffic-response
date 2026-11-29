import logging
from pathlib import Path

LOG_DIR = Path("../logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "app.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger("traffic_app")


# ==========================================
# Load Dataset
# ==========================================
import pandas as pd

def load_dataset():

    file_path = "../../data/processed/traffic_features.csv"

    df = pd.read_csv(file_path)

    df["date_time"] = pd.to_datetime(df["date_time"])

    return df


# ==========================================
# Query Date Time
# ==========================================

def query_datetime(df):

    date_input = input(
        "Enter date and time (YYYY-MM-DD HH:MM:SS): "
    )

    logger.info(
        f"Command=query_datetime "
        f"Argument={date_input}"
    )

    try:

        date_value = pd.to_datetime(date_input)

    except ValueError:

        logger.error(
            f"Invalid datetime supplied: {date_input}"
        )

        print(
            "Invalid date format."
        )

        return

    result = df[
        df["date_time"] == date_value
    ]

    if result.empty:

        print(
            "No matching record found."
        )

    else:

        print(result[
            [
                "traffic_volume",
                "weather_main",
                "temp"
            ]
        ])


# ==========================================
# Peak Traffic Hours
# ==========================================

def peak_traffic_hours(df):

    logger.info(
        "Command=peak_traffic_hours"
    )

    ranking = (
        df.groupby("Hour")
        ["traffic_volume"]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(5)
    )

    print(
        "\nTop 5 Traffic Hours\n"
    )

    print(ranking)


# ==========================================
# Weekday vs Weekend
# ==========================================

def weekday_vs_weekend(df):

    logger.info(
        "Command=weekday_vs_weekend"
    )

    comparison = (
        df.groupby("IsWeekend")
        ["traffic_volume"]
        .mean()
    )

    print(
        f"\nWeekday: {comparison[0]:.2f}"
    )

    print(
        f"Weekend: {comparison[1]:.2f}"
    )

# ==========================================
# Recommended Travel Time
# ==========================================

def recommended_travel_times(df):

    logger.info(
        "Command=recommended_travel_times"
    )

    low_hours = (
        df.groupby("Hour")
        ["traffic_volume"]
        .mean()
        .sort_values()
        .head(5)
    )

    print(
        "\nRecommended Travel Hours\n"
    )

    print(low_hours)

# ==========================================
# Menu
# ==========================================

def main():

    df = load_dataset()

    while True:

        print("\n=== Traffic Analytics App ===")
        print("1. Query DateTime")
        print("2. Peak Traffic Hours")
        print("3. Weekday vs Weekend")
        print("4. Recommended Travel Times")
        print("5. Exit")

        choice = input(
            "Select option: "
        )

        if choice == "1":
            query_datetime(df)

        elif choice == "2":
            peak_traffic_hours(df)

        elif choice == "3":
            weekday_vs_weekend(df)

        elif choice == "4":
            recommended_travel_times(df)

        elif choice == "5":
            logger.info(
                "Application closed."
            )

            break

        else:
            logger.error(
                f"Invalid menu option: {choice}"
            )

            print(
                "Invalid option. Try again."
            )


if __name__ == "__main__":
    main()
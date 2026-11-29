import pandas as pd
import matplotlib.pyplot as plt
import logging
from pathlib import Path

# ==========================================
# Logging Configuration
# ==========================================

LOG_DIR = Path("../logs")
LOG_DIR.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    filename=LOG_DIR / "visualisations.log",
    level=logging.INFO,
    filemode="w", 
   format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)

logger = logging.getLogger("visualisations")

# ==========================================
# Load Dataset
# ==========================================

def load_data():

    file_path = "../../data/processed/traffic_features.csv"

    df = pd.read_csv(file_path)

    logger.info(
        f"Loaded dataset with {df.shape[0]} rows and {df.shape[1]} columns."
    )

    return df

# ==========================================
#  Visualisation 1:
#  Traffic Demand By Hour
# ==========================================
def plot_traffic_by_hour(df):

    hourly = (
        df.groupby("Hour")["traffic_volume"]
        .mean()
    )

    plt.figure(figsize=(10, 5))

    plt.plot(
        hourly.index,
        hourly.values,
        marker="o"
    )

    plt.title("Average Traffic Volume by Hour")

    plt.xlabel("Hour of Day")

    plt.ylabel("Average Traffic Volume")

    plt.grid(True)

    output_file = "../output/figures/traffic_by_hour.png"

    plt.savefig(output_file)

    plt.close()

    logger.info(
        f"Figure saved: {output_file}"
    )


# ==========================================
# Visualisation 2:
# Weekday vs Weekend
# ==========================================
def plot_weekday_weekend(df):

    traffic = (
        df.groupby("IsWeekend")["traffic_volume"]
        .mean()
    )

    plt.figure(figsize=(8, 5))

    plt.bar(
        ["Weekday", "Weekend"],
        traffic.values
    )

    plt.title(
        "Weekday vs Weekend Traffic"
    )

    plt.ylabel(
        "Average Traffic Volume"
    )

    output_file = "../output/figures/weekday_vs_weekend.png"

    plt.savefig(output_file)

    plt.close()

    logger.info(
        f"Figure saved: {output_file}"
    )

# ==========================================
# Visualisation 3:
# Temperature vs Traffic
# ==========================================
def plot_temperature_vs_traffic(df):

    plt.figure(figsize=(10, 5))

    plt.scatter(
        df["temp"],
        df["traffic_volume"],
        alpha=0.3
    )

    plt.title(
        "Temperature vs Traffic Volume"
    )

    plt.xlabel(
        "Temperature (Kelvin)"
    )

    plt.ylabel(
        "Traffic Volume"
    )

    output_file = "../output/figures/temperature_vs_traffic.png"

    plt.savefig(output_file)

    plt.close()

    logger.info(
        f"Figure saved: {output_file}"
    )
    
# ==========================================
# Main Function
# ==========================================

def main():

    try:

        output_dir = Path("../output/figures")

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        df = load_data()

        plot_traffic_by_hour(df)

        plot_weekday_weekend(df)

        plot_temperature_vs_traffic(df)

        logger.info(
            "All visualisations created successfully."
        )

    except Exception:

        logger.error(
            "Visualisation process failed.",
            exc_info=True
        )


if __name__ == "__main__":
    main()
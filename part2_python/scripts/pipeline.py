{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "c5311de1-69a2-4e42-a901-70ae949f78be",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "import logging\n",
    "from pathlib import Path\n",
    "\n",
    "# Configure Logging\n",
    "LOG_DIR = Path(\"../logs\")\n",
    "LOG_DIR.mkdir(parents=True, exist_ok=True)\n",
    "\n",
    "logging.basicConfig(\n",
    "    filename=LOG_DIR / \"pipeline.log\",\n",
    "    level=logging.INFO,\n",
    "    format=\"%(asctime)s - %(levelname)s - %(message)s\"\n",
    ")\n",
    "\n",
    "logger = logging.getLogger(__name__)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "e9bb1b8a-ce3a-494b-b327-18e5eb712af6",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Define Expected Schema\n",
    "EXPECTED_COLUMNS = [\n",
    "    \"holiday\",\n",
    "    \"temp\",\n",
    "    \"rain_1h\",\n",
    "    \"snow_1h\",\n",
    "    \"clouds_all\",\n",
    "    \"weather_main\",\n",
    "    \"weather_description\",\n",
    "    \"date_time\",\n",
    "    \"traffic_volume\"\n",
    "]"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "8f20257f-f629-4f81-b1ed-26935f0e7d70",
   "metadata": {},
   "outputs": [],
   "source": [
    "#Load CSV With Exception Handling \n",
    "def load_data(file_path):\n",
    "    try:\n",
    "        df = pd.read_csv(file_path)\n",
    "\n",
    "        logger.info(\n",
    "            \"Dataset loaded successfully. \"\n",
    "            f\"Rows={df.shape[0]}, Columns={df.shape[1]}\"\n",
    "        )\n",
    "\n",
    "        return df\n",
    "\n",
    "    except FileNotFoundError:\n",
    "        logger.error(\n",
    "            f\"File not found: {file_path}\",\n",
    "            exc_info=True\n",
    "        )\n",
    "        raise\n",
    "\n",
    "    except pd.errors.ParserError:\n",
    "        logger.error(\n",
    "            \"CSV parsing error.\",\n",
    "            exc_info=True\n",
    "        )\n",
    "        raise"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "c0c8ff9a-62c9-4cbd-b656-bd19c5d66878",
   "metadata": {},
   "outputs": [],
   "source": [
    "#Validate Schema\n",
    "def validate_schema(df):\n",
    "    missing_columns = [\n",
    "        col for col in EXPECTED_COLUMNS\n",
    "        if col not in df.columns\n",
    "    ]\n",
    "\n",
    "    if missing_columns:\n",
    "\n",
    "        logger.error(\n",
    "            f\"Missing columns: {missing_columns}\"\n",
    "        )\n",
    "\n",
    "        raise ValueError(\n",
    "            f\"Schema validation failed. Missing columns: {missing_columns}\"\n",
    "        )\n",
    "\n",
    "    logger.info(\n",
    "        \"Schema validation completed successfully.\"\n",
    "    )"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "8982af8c-4acb-41f7-a335-f91782641d27",
   "metadata": {},
   "outputs": [],
   "source": [
    "# Main Function\n",
    "def main():\n",
    "    try:\n",
    "        data_path = (\n",
    "            \"../../data/raw/\"\n",
    "            \"Metro_Interstate_Traffic_Volume.csv\"\n",
    "        )\n",
    "        df = load_data(data_path)\n",
    "        validate_schema(df)\n",
    "\n",
    "        logger.info(\n",
    "            \"Task 1 Step 1 and Step 2 completed.\"\n",
    "        )\n",
    "\n",
    "    except Exception:\n",
    "        logger.error(\n",
    "            \"Pipeline failed.\",\n",
    "            exc_info=True\n",
    "        )\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    main()"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

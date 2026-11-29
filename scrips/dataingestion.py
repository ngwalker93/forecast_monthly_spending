"""Fetch a sample of U.S. Treasury outlays and save it as a CSV.

The script requests CSV data from the U.S. Treasury's public API for
Monthly Treasury Statement Table 5, Outlays of the U.S. Government.
It saves the first page of results in the project's data folder for
later analysis. Each filename includes the retrieval timestamp, and
the script preserves existing files.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime


def ingest_treasury_data():
    url = (
        "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/"
        "v1/accounting/mts/mts_table_5"
    )

    spending = pd.read_csv(url + "?format=csv"
    "&filter=classification_desc:eq:Total--Department%20of%20Veterans%20Affairs"
    "&page[size]=1000")

    if spending.empty:
        print("The API returned an empty dataset. No file was saved.")
        return

    data_folder = Path(__file__).resolve().parent.parent / "data"
    data_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    csv_path = data_folder / f"treasury_outlays_{timestamp}.csv"

    spending.to_csv(csv_path, index=False, mode="x")
    print(f"Saved {len(spending)} rows to {csv_path}.")


ingest_treasury_data()
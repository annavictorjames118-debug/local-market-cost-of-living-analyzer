from pathlib import Path
from datetime import datetime
import pandas as pd

# ==========================================
# PROJECT PATHS AND SOURCE INFORMATION
# ==========================================

PROJECT_FOLDER = Path(__file__).resolve().parents[1]
RAW_FOLDER = PROJECT_FOLDER / "data" / "raw"
REPORT_FOLDER = PROJECT_FOLDER / "outputs" / "reports"

SOURCE = "World Bank Microdata Library - HFCP Nigeria 2024-2025"
SOURCE_URL = "https://microdata.worldbank.org/catalog/8197"

# Original commodity datasets
FILES = {
    "Local Rice": RAW_FOLDER / "level2_price_local_rice.csv",
    "White Beans": RAW_FOLDER / "level2_price_white_beans.csv",
    "Garri": RAW_FOLDER / "level2_price_garri.csv"
}

# Columns required for our analysis
REQUIRED_COLUMNS = [
    "date",
    "statelabel",
    "commodity",
    "price"
]


# ==========================================
# DATA INGESTION AND VALIDATION
# ==========================================

def inspect_dataset(name, file_path):

    print("\n" + "=" * 55)
    print(f"PROCESSING: {name}")
    print("=" * 55)

    if not file_path.exists():
        print(f"ERROR: File not found: {file_path}")
        return {
            "commodity": name,
            "file": file_path.name,
            "status": "Missing file"
        }

    try:
        data = pd.read_csv(file_path)

    except (OSError, pd.errors.EmptyDataError,
            pd.errors.ParserError, UnicodeDecodeError) as error:

        print(f"ERROR: Could not read file: {error}")

        return {
            "commodity": name,
            "file": file_path.name,
            "status": f"Reading error: {error}"
        }

    # Check required columns
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in data.columns
    ]

    if missing_columns:
        print("ERROR: Required columns are missing:")
        print(missing_columns)

        return {
            "commodity": name,
            "file": file_path.name,
            "status": "Missing required columns",
            "missing_columns": ", ".join(missing_columns)
        }

    # Validate dates and prices
    parsed_dates = pd.to_datetime(
        data["date"],
        format="%m/%d/%Y",
        errors="coerce"
    )

    numeric_prices = pd.to_numeric(
        data["price"],
        errors="coerce"
    )

    invalid_dates = parsed_dates.isna().sum()
    invalid_prices = numeric_prices.isna().sum()
    nonpositive_prices = (numeric_prices <= 0).sum()

    # Display inspection results
    print("File loaded successfully!")
    print("Dataset size:", data.shape)

    print("\nColumn names:")
    print(data.columns.tolist())

    print("\nData types:")
    print(data.dtypes)

    print("\nDate validation:")
    print("Invalid dates:", invalid_dates)
    print("Earliest date:", parsed_dates.min())
    print("Latest date:", parsed_dates.max())

    print("\nPrice validation:")
    print("Invalid prices:", invalid_prices)
    print("Non-positive prices:", nonpositive_prices)

    print("\nMissing values:")
    print(data.isnull().sum())

    print("\nDuplicate records:", data.duplicated().sum())

    print("\nState records:")
    print(data["statelabel"].value_counts().head(10))

    print("\nCommodity records:")
    print(data["commodity"].value_counts())

    print("\nPrice information:")
    print(numeric_prices.describe())

    print("\nKANO AND LAGOS PRICE COMPARISON:")

    comparison = data[
        data["statelabel"].isin(["KANO", "LAGOS"])
    ].copy()

    comparison["price"] = pd.to_numeric(
        comparison["price"], errors="coerce"
    )

    print(
        comparison.groupby("statelabel")["price"].agg(
            ["count", "mean", "median", "min", "max"]
        )
    )

    return {
        "commodity": name,
        "file": file_path.name,
        "status": "Successfully inspected",
        "records": len(data),
        "columns": len(data.columns),
        "invalid_dates": int(invalid_dates),
        "invalid_prices": int(invalid_prices),
        "nonpositive_prices": int(nonpositive_prices),
        "duplicates": int(data.duplicated().sum()),
        "earliest_date": str(parsed_dates.min()),
        "latest_date": str(parsed_dates.max()),
        "inspection_time": datetime.now().astimezone().isoformat(
            timespec="seconds"
        )
    }


# ==========================================
# MAIN PROGRAM
# ==========================================

def main():

    print("\nLOCAL MARKET ANALYZER")
    print("DATA INGESTION AND VALIDATION")
    print("Source:", SOURCE)
    print("Source URL:", SOURCE_URL)

    results = []

    for name, file_path in FILES.items():
        result = inspect_dataset(name, file_path)
        results.append(result)

    # Create report folder if necessary
    REPORT_FOLDER.mkdir(parents=True, exist_ok=True)

    # Save ingestion report
    report = pd.DataFrame(results)

    report_path = REPORT_FOLDER / "data_ingestion_report.csv"

    report.to_csv(report_path, index=False)

    print("\n" + "=" * 55)
    print("DATA INGESTION PROCESS COMPLETED")
    print("=" * 55)

    print("\nIngestion report saved to:")
    print(report_path)

    print("\nFinal status:")
    print(report[["commodity", "status"]].to_string(index=False))


if __name__ == "__main__":
    main()
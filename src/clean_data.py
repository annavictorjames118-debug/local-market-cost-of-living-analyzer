from pathlib import Path
import pandas as pd

# Locate project folders
project_folder = Path(__file__).resolve().parents[1]

raw_folder = project_folder / "data" / "raw"
processed_folder = project_folder / "data" / "processed"

processed_folder.mkdir(parents=True, exist_ok=True)

# Original dataset files
files = {
    "Local Rice": "level2_price_local_rice.csv",
    "White Beans": "level2_price_white_beans.csv",
    "Garri": "level2_price_garri.csv"
}

cleaning_report = []

# Clean each commodity dataset
for commodity_name, filename in files.items():

    print("\n" + "=" * 50)
    print("CLEANING:", commodity_name)

    file_path = raw_folder / filename

    data = pd.read_csv(file_path)

    original_count = len(data)

    # Improve column names
    data = data.rename(columns={
        "fid": "id",
        "submissio": "submission"
    })

    # Convert date and price columns
    data["date"] = pd.to_datetime(
        data["date"],
        format="%m/%d/%Y",
        errors="coerce"
    )

    data["price"] = pd.to_numeric(
        data["price"],
        errors="coerce"
    )

    # Identify invalid records
    invalid_dates = data["date"].isna().sum()

    invalid_prices = (
        data["price"].isna() | (data["price"] <= 0)
    ).sum()

    # Remove invalid dates and prices
    data = data.dropna(subset=["date", "price"])

    data = data[data["price"] > 0]

    # Remove duplicate records
    duplicates_removed = data.duplicated().sum()

    data = data.drop_duplicates()

    # Save cleaned dataset
    clean_name = filename.replace(
        "level2_price_",
        "cleaned_"
    )

    data.to_csv(
        processed_folder / clean_name,
        index=False
    )

    # Filter Kano and Lagos
    comparison = data[
        data["statelabel"].isin(["KANO", "LAGOS"])
    ].copy()

    comparison_name = filename.replace(
        "level2_price_",
        "kano_lagos_"
    )

    comparison.to_csv(
        processed_folder / comparison_name,
        index=False
    )

    # Record cleaning results
    cleaning_report.append({
        "Commodity": commodity_name,
        "Original Records": original_count,
        "Invalid Dates": invalid_dates,
        "Invalid Prices": invalid_prices,
        "Duplicates Removed": duplicates_removed,
        "Cleaned Records": len(data),
        "Kano and Lagos Records": len(comparison),
        "Earliest Date": data["date"].min(),
        "Latest Date": data["date"].max()
    })

    print("Original records:", original_count)
    print("Invalid dates:", invalid_dates)
    print("Invalid prices:", invalid_prices)
    print("Duplicates removed:", duplicates_removed)
    print("Cleaned records:", len(data))
    print("Kano and Lagos records:", len(comparison))


# Save cleaning report
report = pd.DataFrame(cleaning_report)

report.to_csv(
    processed_folder / "cleaning_report.csv",
    index=False
)

print("\n" + "=" * 50)
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("=" * 50)

print(report.to_string(index=False))
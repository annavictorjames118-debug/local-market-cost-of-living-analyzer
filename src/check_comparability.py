from pathlib import Path
import pandas as pd

project_folder = Path(__file__).resolve().parents[1]
processed_folder = project_folder / "data" / "processed"

files = {
    "Local Rice": "cleaned_local_rice.csv",
    "White Beans": "cleaned_white_beans.csv",
    "Garri": "cleaned_garri.csv"
}

for commodity, filename in files.items():

    print("\n" + "=" * 45)
    print("COMMODITY:", commodity)

    data = pd.read_csv(processed_folder / filename)

    # Keep only Kano and Lagos
    data = data[
        data["statelabel"].isin(["KANO", "LAGOS"])
    ]

    print("\nMARKET TYPES:")
    print(data.groupby(
        ["statelabel", "market_typ"]
    ).size().to_string())

    print("\nPRICE CATEGORIES:")
    print(data.groupby(
        ["statelabel", "price_cate"]
    ).size().to_string())

    print("\nCOUNT SUMMARY:")
    print(data.groupby("statelabel")["count"].describe().to_string())

    print("\nTOTAL RECORDS:")
    print(data["statelabel"].value_counts().to_string())

print("\nCOMPARABILITY CHECK COMPLETED.")
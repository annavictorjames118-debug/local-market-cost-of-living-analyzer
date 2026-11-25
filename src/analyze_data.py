from pathlib import Path
import pandas as pd

# Locate project folders
project_folder = Path(__file__).resolve().parents[1]
processed_folder = project_folder / "data" / "processed"
reports_folder = project_folder / "outputs" / "reports"

reports_folder.mkdir(parents=True, exist_ok=True)

# Three commodities
files = {
    "Local Rice": "cleaned_local_rice.csv",
    "White Beans": "cleaned_white_beans.csv",
    "Garri": "cleaned_garri.csv"
}

results = []
market_results = []

for commodity, filename in files.items():

    print("\n" + "=" * 50)
    print("ANALYSING:", commodity)

    data = pd.read_csv(processed_folder / filename)

    # Select Kano and Lagos
    data = data[
        data["statelabel"].isin(["KANO", "LAGOS"])
    ]

    # Focus on retail observations
    retail = data[
        data["price_cate"].str.strip().str.lower() == "retail"
    ].copy()

    # Calculate price statistics by state
    summary = retail.groupby("statelabel")["price"].agg(
        ["count", "mean", "median", "min", "max", "std"]
    ).reset_index()

    summary["Commodity"] = commodity
    results.append(summary)

    print("\nRETAIL PRICE COMPARISON:")
    print(summary.to_string(index=False))

    # Compare prices by market type
    market_summary = retail.groupby(
        ["statelabel", "market_typ"]
    )["price"].agg(
        ["count", "mean", "median"]
    ).reset_index()

    market_summary["Commodity"] = commodity
    market_results.append(market_summary)

    print("\nRETAIL PRICES BY MARKET TYPE:")
    print(market_summary.to_string(index=False))

# Combine all three commodities
final_summary = pd.concat(results, ignore_index=True)
final_market_summary = pd.concat(market_results, ignore_index=True)

# Save results
final_summary.to_csv(
    reports_folder / "retail_price_analysis.csv",
    index=False
)

final_market_summary.to_csv(
    reports_folder / "retail_market_analysis.csv",
    index=False
)

print("\n" + "=" * 50)
print("ANALYSIS COMPLETED SUCCESSFULLY")

print("\nFINAL RETAIL PRICE SUMMARY:")
print(final_summary.to_string(index=False))

print("\nResults saved in:", reports_folder)
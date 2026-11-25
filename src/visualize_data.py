from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project folders
project_folder = Path(__file__).resolve().parents[1]
processed_folder = project_folder / "data" / "processed"
reports_folder = project_folder / "outputs" / "reports"
charts_folder = project_folder / "outputs" / "charts"

charts_folder.mkdir(parents=True, exist_ok=True)

files = {
    "Local Rice": "cleaned_local_rice.csv",
    "White Beans": "cleaned_white_beans.csv",
    "Garri": "cleaned_garri.csv"
}

datasets = []

for commodity, filename in files.items():

    data = pd.read_csv(processed_folder / filename)

    data = data[
        data["statelabel"].isin(["KANO", "LAGOS"])
        & (data["price_cate"].str.strip().str.lower() == "retail")
    ].copy()

    data["Commodity"] = commodity
    datasets.append(data)

combined = pd.concat(datasets, ignore_index=True)

# Load summary results
summary = pd.read_csv(
    reports_folder / "retail_price_analysis.csv"
)

# CHART 1: Average price comparison
average = summary.pivot(
    index="Commodity",
    columns="statelabel",
    values="mean"
)

average.plot(kind="bar", figsize=(10, 6))

plt.title("Average Retail Price: Kano vs Lagos")
plt.xlabel("Food Commodity")
plt.ylabel("Average Price (₦ per kgs)")
plt.xticks(rotation=0)
plt.legend(title="State")
plt.tight_layout()
plt.savefig(charts_folder / "average_price_comparison.png")
plt.close()

# CHART 2: Median price comparison
median = summary.pivot(
    index="Commodity",
    columns="statelabel",
    values="median"
)

median.plot(kind="bar", figsize=(10, 6))

plt.title("Median Retail Price: Kano vs Lagos")
plt.xlabel("Food Commodity")
plt.ylabel("Median Price (₦ per kgs)")
plt.xticks(rotation=0)
plt.legend(title="State")
plt.tight_layout()
plt.savefig(charts_folder / "median_price_comparison.png")
plt.close()

# CHART 3: Separate price distribution charts

for commodity in ["Local Rice", "White Beans", "Garri"]:

    commodity_data = combined[
        combined["Commodity"] == commodity
    ]

    kano_prices = commodity_data.loc[
        commodity_data["statelabel"] == "KANO", "price"
    ]

    lagos_prices = commodity_data.loc[
        commodity_data["statelabel"] == "LAGOS", "price"
    ]

    plt.figure(figsize=(9, 6))

    plt.boxplot(
        [kano_prices, lagos_prices],
        showfliers=False
    )

    plt.xticks([1, 2], ["Kano", "Lagos"])
    plt.title(f"Retail Price Distribution: {commodity}")
    plt.xlabel("State")
    plt.ylabel("Price (₦ per kgs)")
    plt.tight_layout()

    filename = commodity.lower().replace(" ", "_")

    plt.savefig(
        charts_folder / f"price_distribution_{filename}.png"
    )

    plt.close()

print("PRICE DISTRIBUTION CHARTS GENERATED SUCCESSFULLY!")
# CHART 4: Separate market type comparisons

market_summary = pd.read_csv(
    reports_folder / "retail_market_analysis.csv"
)

for commodity in ["Local Rice", "White Beans", "Garri"]:

    commodity_data = market_summary[
        market_summary["Commodity"] == commodity
    ]

    market_pivot = commodity_data.pivot(
        index="market_typ",
        columns="statelabel",
        values="mean"
    )

    # Keep market types represented in both states
    market_pivot = market_pivot.dropna(
        subset=["KANO", "LAGOS"]
    )

    market_pivot = market_pivot.sort_values("KANO")

    market_pivot.plot(
        kind="barh",
        figsize=(11, 7)
    )

    plt.title(f"Average Retail Price by Market Type: {commodity}")
    plt.xlabel("Average Price (₦ per kgs)")
    plt.ylabel("Market Type")
    plt.legend(title="State")
    plt.tight_layout()

    filename = commodity.lower().replace(" ", "_")
    plt.savefig(
        charts_folder / f"market_type_{filename}.png"
    )

    plt.close()

print("MARKET TYPE CHARTS GENERATED SUCCESSFULLY!")
print("\nCharts saved in:")
print(charts_folder)

market_pivot = market_summary.pivot_table(
    index="market_typ",
    columns=["Commodity", "statelabel"],
    values="mean"
)

market_pivot.plot(kind="bar", figsize=(14, 7))

plt.title("Average Retail Prices by Market Type")
plt.xlabel("Market Type")
plt.ylabel("Average Price (₦ per kgs)")
plt.xticks(rotation=35, ha="right")
plt.legend(title="Commodity and State", bbox_to_anchor=(1.02, 1))
plt.tight_layout()
plt.savefig(charts_folder / "market_type_comparison.png")
plt.close()

print("FOUR CHARTS GENERATED SUCCESSFULLY!")

print("\nCharts saved in:")
print(charts_folder)
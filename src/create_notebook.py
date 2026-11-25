from pathlib import Path
import nbformat as nbf

# Locate the main project folder
project_folder = Path(__file__).resolve().parents[1]

notebook_folder = project_folder / "notebooks"
notebook_folder.mkdir(parents=True, exist_ok=True)

notebook_path = notebook_folder / "local_market_analysis.ipynb"

cells = []

# INTRODUCTION
cells.append(nbf.v4.new_markdown_cell("""
# Local Market & Cost-of-Living Analyzer

## Comparative Analysis of Household Food Prices in Kano and Lagos States

**Commodities:** Local Rice, White Beans and Garri

**Study period:** December 2024 – June 2025

### Project Overview

This project uses Python to examine and compare retail prices of three
household food commodities in Kano and Lagos States, Nigeria.

The analysis focuses on average prices, median prices, price variation
and differences across market types.

### Research Questions

1. Which state has the higher average retail price for each commodity?
2. How do median retail prices compare between Kano and Lagos?
3. How widely do retail prices vary within each state?
4. How do retail prices differ across market types?
5. Which commodity shows the greatest price difference between the two states?

---
"""))

# IMPORT LIBRARIES AND LOCATE FILES
cells.append(nbf.v4.new_code_cell("""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display, Image

# Locate the project folder
PROJECT_ROOT = Path.cwd()

while not (PROJECT_ROOT / "data").exists():
    if PROJECT_ROOT.parent == PROJECT_ROOT:
        raise FileNotFoundError("Could not locate the project folder.")
    PROJECT_ROOT = PROJECT_ROOT.parent

PROCESSED_FOLDER = PROJECT_ROOT / "data" / "processed"
REPORT_FOLDER = PROJECT_ROOT / "outputs" / "reports"
CHART_FOLDER = PROJECT_ROOT / "outputs" / "charts"

print("Project folder:", PROJECT_ROOT)
print("Processed data folder:", PROCESSED_FOLDER)
print("Charts folder:", CHART_FOLDER)
"""))

# LOAD DATA
cells.append(nbf.v4.new_markdown_cell("""
## 1. Data Preparation

The cleaned datasets are loaded and filtered to include only retail
price observations from Kano and Lagos States.
"""))

cells.append(nbf.v4.new_code_cell("""
files = {
    "Local Rice": "cleaned_local_rice.csv",
    "White Beans": "cleaned_white_beans.csv",
    "Garri": "cleaned_garri.csv"
}

datasets = []

for commodity, filename in files.items():
    file_path = PROCESSED_FOLDER / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Missing dataset: {file_path}")

    data = pd.read_csv(file_path)

    data["statelabel"] = data["statelabel"].str.strip().str.upper()
    data["price_cate"] = data["price_cate"].astype(str).str.strip().str.lower()

    data = data[
        (data["statelabel"].isin(["KANO", "LAGOS"])) &
        (data["price_cate"] == "retail")
    ].copy()

    data["Commodity"] = commodity
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["price"] = pd.to_numeric(data["price"], errors="coerce")

    data = data.dropna(subset=["date", "price"])
    data = data[data["price"] > 0]

    datasets.append(data)

retail_data = pd.concat(datasets, ignore_index=True)

print("Total retail observations:", len(retail_data))
print("States:", sorted(retail_data["statelabel"].unique()))
print("Commodities:", sorted(retail_data["Commodity"].unique()))
print("Earliest observation:", retail_data["date"].min().date())
print("Latest observation:", retail_data["date"].max().date())

display(retail_data.head())
"""))

# QUESTION 1
cells.append(nbf.v4.new_markdown_cell("""
## 2. Research Question One

### Which state has the higher average retail price for each commodity?

This section compares the mean retail prices recorded in Kano and Lagos.
"""))

cells.append(nbf.v4.new_code_cell("""
average_prices = retail_data.pivot_table(
    index="Commodity",
    columns="statelabel",
    values="price",
    aggfunc="mean"
)

print("Average Retail Prices")
display(average_prices.round(2))
"""))

# QUESTION 2
cells.append(nbf.v4.new_markdown_cell("""
## 3. Research Question Two

### How do median retail prices compare between Kano and Lagos?

The median represents the middle observation and helps reduce the
influence of unusually high or low prices.
"""))

cells.append(nbf.v4.new_code_cell("""
median_prices = retail_data.pivot_table(
    index="Commodity",
    columns="statelabel",
    values="price",
    aggfunc="median"
)

print("Median Retail Prices")
display(median_prices.round(2))
"""))

# QUESTION 3
cells.append(nbf.v4.new_markdown_cell("""
## 4. Research Question Three

### How widely do retail prices vary within each state?

Standard deviation, minimum and maximum prices help describe the
variation in observed retail prices.
"""))

cells.append(nbf.v4.new_code_cell("""
price_variation = retail_data.groupby(
    ["Commodity", "statelabel"]
)["price"].agg(
    ["count", "mean", "median", "std", "min", "max"]
).round(2)

display(price_variation)
"""))

cells.append(nbf.v4.new_code_cell("""
# Display the three price distribution charts

distribution_charts = [
    "price_distribution_local_rice.png",
    "price_distribution_white_beans.png",
    "price_distribution_garri.png"
]

for filename in distribution_charts:
    chart_path = CHART_FOLDER / filename

    if chart_path.exists():
        display(Image(filename=str(chart_path)))
    else:
        print("Chart not found:", filename)
"""))

# QUESTION 4
cells.append(nbf.v4.new_markdown_cell("""
## 5. Research Question Four

### How do retail prices differ across market types?

This section examines the available market-type comparison results.
It helps identify whether observed prices vary across different types
of retail markets.
"""))

cells.append(nbf.v4.new_code_cell("""
market_report_path = REPORT_FOLDER / "retail_market_analysis.csv"

if market_report_path.exists():
    market_report = pd.read_csv(market_report_path)
    display(market_report)
else:
    print("The retail market analysis report was not found.")
"""))

cells.append(nbf.v4.new_code_cell("""
# Display market-type charts for the three commodities

market_charts = [
    "market_type_local_rice.png",
    "market_type_white_beans.png",
    "market_type_garri.png"
]

for filename in market_charts:
    chart_path = CHART_FOLDER / filename

    if chart_path.exists():
        display(Image(filename=str(chart_path)))
    else:
        print("Chart not found:", filename)
"""))

# QUESTION 5
cells.append(nbf.v4.new_markdown_cell("""
## 6. Research Question Five

### Which commodity shows the greatest price difference between Kano and Lagos?

The percentage difference is calculated using Lagos as the reference:

**Percentage difference = ((Kano average − Lagos average) / Lagos average) × 100**

A positive result means the average price is higher in Kano.
A negative result means the average price is higher in Lagos.
"""))

cells.append(nbf.v4.new_code_cell("""
comparison = average_prices.copy()

comparison["Price Difference"] = (
    comparison["KANO"] - comparison["LAGOS"]
)

comparison["Percentage Difference (%)"] = (
    comparison["Price Difference"] / comparison["LAGOS"]
) * 100

comparison["Higher Average Price"] = comparison.apply(
    lambda row: "Kano" if row["KANO"] > row["LAGOS"]
    else "Lagos" if row["LAGOS"] > row["KANO"]
    else "Equal",
    axis=1
)

comparison = comparison.sort_values(
    "Percentage Difference (%)",
    key=lambda values: values.abs(),
    ascending=False
)

display(comparison.round(2))

greatest_difference = comparison.iloc[0]

print("Commodity with the greatest percentage difference:",
      greatest_difference.name)
print("Higher average price:", greatest_difference["Higher Average Price"])
"""))

# EXISTING SUMMARY CHARTS
cells.append(nbf.v4.new_markdown_cell("""
## 7. Overall Price Comparison Charts

The following charts provide a visual comparison of average and median
retail prices across the two states.
"""))

cells.append(nbf.v4.new_code_cell("""
summary_charts = [
    "average_price_comparison.png",
    "median_price_comparison.png"
]

for filename in summary_charts:
    chart_path = CHART_FOLDER / filename

    if chart_path.exists():
        display(Image(filename=str(chart_path)))
    else:
        print("Chart not found:", filename)
"""))

# CONCLUSION
cells.append(nbf.v4.new_markdown_cell("""
## 8. Preliminary Findings and Conclusion

The analysis compares observed retail prices of local rice, white beans
and garri in Kano and Lagos States.

The findings should be interpreted as comparisons of the collected
observations, not as proof that every market or household in either
state pays the same prices.

### Limitations

- The analysis covers only three selected food commodities.
- The study period is December 2024 to June 2025.
- Market types and locations may not be equally represented in both states.
- Unusual price observations may influence average prices.
- The dataset represents recorded observations, not every transaction
  or household purchase in either state.

### Recommendations

1. Continue monitoring household food prices across different markets.
2. Collect more observations across additional states and commodities.
3. Compare similar market types to improve the fairness of state comparisons.
4. Update the analysis as new price observations become available.

---

**Project:** Local Market & Cost-of-Living Analyzer  
**Tools:** Python, Pandas, Matplotlib and Jupyter Notebook
"""))

# CREATE NOTEBOOK
notebook = nbf.v4.new_notebook()
notebook.cells = cells
notebook.metadata = {
    "kernelspec": {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3"
    }
}

nbf.write(notebook, notebook_path)

print("=" * 50)
print("JUPYTER NOTEBOOK CREATED SUCCESSFULLY!")
print("Location:", notebook_path)
print("=" * 50)
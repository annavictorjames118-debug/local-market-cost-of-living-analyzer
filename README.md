# Local Market & Cost-of-Living Analyzer

## Comparative Analysis of Household Food Prices in Kano and Lagos States, Nigeria

### 1. Project Overview

This project examines the retail prices of three commonly consumed food commodities in Kano and Lagos States:

- Local Rice
- White Beans
- Garri

The aim is to compare food prices between the two states and identify which commodities have the largest price differences.

Python was used to clean the datasets, analyse the prices and produce charts that make the results easier to understand.

### 2. Research Questions

The project focuses on five questions:

1. Which state has the higher average retail price for each commodity?
2. How do median retail prices compare between Kano and Lagos?
3. How widely do retail prices vary within each state?
4. How do retail prices differ across market types?
5. Which commodity shows the greatest price difference between the two states?

### 3. Data Source

The data was obtained from the World Bank Microdata Library.

**Dataset title:** High Frequency Crowdsourced Prices (HFCP) of Staple Food Commodities at National Scale 2024–2025.

**Reference ID:** NGA_2025_HFCP_v01_M

**DOI:** 10.48529/tgmq-wv80

The dataset contains food price observations collected through crowdsourced submissions and enumerators across Nigerian markets. It covers retail, wholesale and farmgate price categories.

Three commodity datasets were selected for this project:

- `level2_price_local_rice.csv`
- `level2_price_white_beans.csv`
- `level2_price_garri.csv`

The downloaded dataset files are the original source files. They are kept separate from the cleaned versions.

### 4. Study Scope

- **Locations:** Kano and Lagos States.
- **Commodities:** Local rice, white beans and garri.
- **Study period:** 3 December 2024 to 29 June 2025.
- **Price category:** Retail.
- **Currency:** Nigerian naira (₦).
- **Price unit:** Per kilogram (kg).
- **Retail observations analysed:** 46,501.

### 5. Tools and Libraries

The project was developed using Python and the following libraries:

- Pandas – data cleaning and analysis.
- Matplotlib – charts and visualisation.
- Seaborn – data visualisation.
- Requests – HTTP requests.
- BeautifulSoup – HTML parsing.
- Openpyxl – spreadsheet file support.
- Jupyter – interactive data analysis.

### 6. Project Structure

```text
LOCAL MARKET ANALYZER/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── local_market_analysis.ipynb
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── src/
│   ├── collect_data.py
│   ├── clean_data.py
│   ├── check_comparability.py
│   ├── analyze_data.py
│   ├── visualize_data.py
│   └── create_notebook.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

### 7. Methodology

The analysis followed these main steps:

**Data preparation:** The downloaded CSV files were loaded into Python using Pandas.

**Data cleaning:** Dates and prices were converted to appropriate data types. Records with invalid dates, missing prices or non-positive prices were removed. Duplicate records were also checked and removed where present.

**Column naming:** Some shortened source column names were given clearer names in the cleaned datasets.

**Data filtering:** The analysis was restricted to Kano and Lagos States and the retail price category.

**Statistical analysis:** Average prices, median prices, standard deviation, minimum prices and maximum prices were calculated.

**Visualisation:** Charts were created to compare average prices, median prices, price distributions and market-type differences.

### 8. Running the Project

First, install Python and clone or download the project repository.

Open the project folder in VS Code and create a virtual environment.

Install the required libraries:

```bash
pip install -r requirements.txt
```

Place the three downloaded original CSV files inside:

```text
data/raw/
```

Run the cleaning script:

```bash
python src/clean_data.py
```

Run the analysis:

```bash
python src/analyze_data.py
```

Generate the charts:

```bash
python src/visualize_data.py
```

The interactive analysis can be opened using:

```text
notebooks/local_market_analysis.ipynb
```

Select the project Python environment as the notebook kernel and run the notebook cells in order.

### 9. Main Findings

The analysis found that Kano had higher average retail prices than Lagos for all three selected commodities.

The percentage differences were:

- Local Rice: approximately 61.56%.
- White Beans: approximately 6.52%.
- Garri: approximately 75.46%.

Garri recorded the greatest percentage difference between the two states.

These results describe the observations in the selected dataset and should not be interpreted as prices paid by every household or every market in either state.

### 10. Limitations

- Only three food commodities were examined.
- The study covers a limited period.
- The number of observations across market types may differ between the states.
- The analysis uses recorded price observations rather than every transaction in the two states.
- Average prices can be influenced by unusually high or low observations.
- The findings should be interpreted within the coverage and limitations of the dataset.

### 11. Data Use and Reproducibility

The project uses a downloaded dataset from the World Bank Microdata Library.

Users who wish to reproduce the analysis should obtain the dataset from its original source and review the applicable terms of use before downloading, modifying or redistributing the files.

The raw data should be kept separate from processed datasets. The cleaning and analysis scripts document the main steps used to produce the results.

### 12. Project Purpose

This project demonstrates how Python can be used to organise, analyse and visualise food price information.

It provides a simple comparison of selected household food prices across two Nigerian states and can serve as a starting point for wider market price analysis.
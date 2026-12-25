# Retail Sales Data Analyzer

A menu-driven Python application built using OOP, NumPy, Pandas, Matplotlib, and Seaborn to clean, analyze, and visualize retail sales data.

## Features
- **Input Validation:** Checks for valid `.csv` file format and detects missing values using loops and conditional statements.
- **OOP Design (`RetailAnalyzer` class):** Includes `load_data()`, `calculate_metrics()`, `filter_data()`, and `display_summary()`.
- **NumPy & Pandas Manipulation:** Handles missing values, computes total sales, average sales, growth rate, sales percentages, and aggregates by product and category.
- **Data Visualization:** Generates a Bar Chart (sales by category), Line Graph (sales trend over time), and Seaborn Heatmap (correlation between price and quantity sold).

## Files Included
- `retail_analyzer.py` – Main Python script
- `retail_sales.csv` – Sample retail sales dataset
- `README.md` – Project documentation

## How to Run
```bash
pip install numpy pandas matplotlib seaborn
python retail_analyzer.py
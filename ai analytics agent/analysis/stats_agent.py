import pandas as pd

def run_analysis(df):
    results = {}

    # Total sales
    results["total_sales"] = df["sales"].sum()

    # Sales by product
    results["sales_by_product"] = df.groupby("product")["sales"].sum().to_dict()

    # Sales by region
    results["sales_by_region"] = df.groupby("region")["sales"].sum().to_dict()

    # Daily sales trend
    results["sales_by_date"] = df.groupby("date")["sales"].sum().to_dict()

    return results

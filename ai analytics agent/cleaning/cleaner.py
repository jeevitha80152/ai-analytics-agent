import pandas as pd

def clean_data(df):
    report = {}

    # 1. Remove duplicates
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    report["duplicates_removed"] = before - after

    # 2. Handle missing values
    missing_before = df.isnull().sum().sum()

    for col in df.columns:
        if df[col].dtype == "object":
            df[col] = df[col].fillna("Unknown")
        else:
            df[col] = df[col].fillna(df[col].median())

    missing_after = df.isnull().sum().sum()
    report["missing_values_filled"] = missing_before - missing_after

    return df, report

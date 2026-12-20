# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 5 - Data Manipulation & Visualization (Pandas & Matplotlib)
# Question Number : 5.1 - End-to-End Sales Data Cleaning & Aggregation
# ==============================================================================

"""Clean sales transactions DataFrame, impute NaNs, filter, and aggregate."""

import numpy as np
import pandas as pd


def build_raw_sales_df() -> pd.DataFrame:
    """Create 17 sales rows (15 unique + 2 duplicates) with intentional NaNs."""
    data = [
        ("ORD101", "2026-01-05", "North", "Electronics", "Mouse", 5, 799.0),
        ("ORD102", "2026-01-06", "South", "Furniture", "Desk Chair", 2, 4500.0),
        ("ORD103", "2026-01-07", "East", "Electronics", "Keyboard", np.nan, 2200.0),
        ("ORD104", "2026-01-08", "West", "Stationery", "Notebook", 20, 120.0),
        ("ORD105", "2026-01-09", "North", "Furniture", "Study Lamp", 4, np.nan),
        ("ORD106", "2026-01-10", "South", np.nan, "Monitor", 3, 11500.0),
        ("ORD107", "2026-01-11", "East", "Stationery", "Pen Pack", 15, 180.0),
        ("ORD108", "2026-01-12", "West", "Electronics", "Webcam", 6, 1850.0),
        ("ORD109", "2026-01-13", "North", "Electronics", "Headset", 4, 1600.0),
        ("ORD110", "2026-01-14", "South", "Stationery", "Marker Set", np.nan, 250.0),
        ("ORD111", "2026-01-15", "East", "Furniture", "Bookshelf", 1, 6200.0),
        ("ORD112", "2026-01-16", "West", "Electronics", "USB Hub", 8, np.nan),
        ("ORD113", "2026-01-17", "North", "Stationery", "Folder Pack", 12, 150.0),
        ("ORD114", "2026-01-18", "South", "Electronics", "SSD 1TB", 3, 5400.0),
        ("ORD115", "2026-01-19", "East", "Furniture", "Side Table", 2, 3100.0),
        # 2 intentional duplicate rows
        ("ORD101", "2026-01-05", "North", "Electronics", "Mouse", 5, 799.0),
        ("ORD104", "2026-01-08", "West", "Stationery", "Notebook", 20, 120.0),
    ]
    columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
    return pd.DataFrame(data, columns=columns)


def main() -> None:
    print("=======================================================")
    print("  Unit 5 | Q5.1 End-to-End Sales Data Cleaning         ")
    print("  Manjeet Kumar | ERP: RU-25-11746                     ")
    print("=======================================================")

    df = build_raw_sales_df()
    print(f"\nRaw Shape: {df.shape} | Duplicate Rows: {df.duplicated().sum()}")
    print("Missing Values Before Cleaning:\n", df.isna().sum())

    # 1. Remove duplicates
    df = df.drop_duplicates().reset_index(drop=True)

    # 2. Impute missing values using median (numeric) and mode (categorical)
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

    # 3. Compute Total_Sales via Series arithmetic & index alignment
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print(f"\nCleaned Shape: {df.shape} | Remaining NaNs: {df.isna().sum().sum()}")

    # 4. Indexing / Filtering with loc and iloc
    high_value = df.loc[df["Total_Sales"] >= 5000, ["Order_ID", "Region", "Category", "Product", "Total_Sales"]]
    print("\n--- High-Value Orders (Total_Sales >= 5000 via loc) ---")
    print(high_value.to_string(index=False))

    print("\n--- First 4 Rows, First 5 Columns (via iloc) ---")
    print(df.iloc[:4, :5].to_string(index=False))

    # 5. Grouped Summaries
    region_summary = df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)
    category_summary = df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2)

    print("\n--- Sales Summary by Region ---")
    print(region_summary)
    print("\n--- Sales Summary by Category ---")
    print(category_summary)
    print("\n--- Descriptive Statistics (describe) ---")
    print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))


if __name__ == "__main__":
    main()

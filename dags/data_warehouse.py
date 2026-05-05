import pandas as pd
import os

def run_data_warehouse():

    # 🔴 PATH صحيح داخل Airflow container
    base_path = "/opt/airflow"

    df = pd.read_csv(f"{base_path}/data_lake/gold/articles_with_category.csv")

    output_path = f"{base_path}/data_warehouse"
    os.makedirs(output_path, exist_ok=True)

    # -------------------------
    # 1. ARTICLES BY CATEGORY
    # -------------------------
    df["category"].value_counts().to_csv(
        f"{output_path}/articles_by_category.csv"
    )

    # -------------------------
    # 2. ARTICLES BY SOURCE
    # -------------------------
    if "source" in df.columns:
        df["source"].value_counts().to_csv(
            f"{output_path}/articles_by_source.csv"
        )

    # -------------------------
    # 3. ARTICLES BY DAY
    # -------------------------
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        df.groupby(df["date"].dt.date).size().to_csv(
            f"{output_path}/articles_by_day.csv"
        )

    print("✅ Data Warehouse created successfully")
import pandas as pd
import os
import re
from collections import Counter

def run_gold():

    df = pd.read_csv("data_lake/silver/articles_clean.csv")

    os.makedirs("data_lake/gold", exist_ok=True)

    # CATEGORY
    def detect_category(text):
        text = str(text).lower()

        if "رياضة" in text:
            return "sports"
        elif "اقتصاد" in text:
            return "economy"
        elif "سياسة" in text:
            return "politics"
        return "general"

    df["category"] = df["content"].apply(detect_category)

    df.to_csv("data_lake/gold/articles_with_category.csv", index=False)

    # STATS
    cat_stats = df["category"].value_counts().reset_index()
    cat_stats.columns = ["category", "count"]

    cat_stats.to_csv("data_lake/gold/categories_stats.csv", index=False)

    print("✅ GOLD DONE")
import pandas as pd
import os
import re

def run_silver():

    df = pd.read_csv("data_lake/bronze/articles.csv")

    def clean(text):
        if pd.isna(text):
            return ""
        text = str(text)
        text = re.sub(r"<.*?>", "", text)
        text = re.sub(r"\s+", " ", text)
        return text.strip()

    df["title"] = df["title"].apply(clean)
    df["content"] = df["content"].apply(clean)

    df = df.drop_duplicates()

    os.makedirs("data_lake/silver", exist_ok=True)

    df.to_csv("data_lake/silver/articles_clean.csv", index=False, encoding="utf-8")

    print("✅ SILVER DONE")
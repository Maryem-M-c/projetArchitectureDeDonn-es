import pandas as pd

df = pd.read_csv("data_lake/gold/articles_with_category.csv")

# -------------------------------
# TEST 1: TITLE
# -------------------------------
missing_title = df["title"].isna().sum()

# -------------------------------
# TEST 2: DATE
# -------------------------------
missing_date = df["date"].isna().sum() if "date" in df.columns else "NO COLUMN"

# -------------------------------
# TEST 3: SHORT CONTENT
# -------------------------------
short_content = df[df["content"].str.len() < 50].shape[0]

print("📊 DATA QUALITY REPORT")
print("Missing title:", missing_title)
print("Missing date:", missing_date)
print("Short content:", short_content)
duplicates = df.duplicated().sum()
print("Duplicates:", duplicates)
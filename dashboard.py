import streamlit as st
import pandas as pd

# ===============================
# CONFIG
# ===============================
st.set_page_config(
    page_title="News Analytics Dashboard",
    page_icon="📰",
    layout="wide"
)

# ===============================
# HEADER
# ===============================
st.title("📰 News Big Data Analytics Dashboard")
st.markdown("Analyse des tendances des articles collectés (Bronze → Silver → Gold → DWH)")

st.divider()

# ===============================
# LOAD DATA
# ===============================
@st.cache_data
def load_data():
    df_cat = pd.read_csv("data_warehouse/articles_by_category.csv")
    df_src = pd.read_csv("data_warehouse/articles_by_source.csv")

    try:
        df_day = pd.read_csv("data_warehouse/articles_by_day.csv")
    except:
        df_day = None

    return df_cat, df_src, df_day

df_cat, df_src, df_day = load_data()

# ===============================
# KPI SECTION
# ===============================
col1, col2, col3 = st.columns(3)

col1.metric("📊 Categories", df_cat.shape[0])
col2.metric("📰 Sources", df_src.shape[0])

if df_day is not None:
    col3.metric("📅 Days tracked", df_day.shape[0])
else:
    col3.metric("📅 Days tracked", 0)

st.divider()

# ===============================
# CHARTS SECTION
# ===============================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Articles par catégorie")
    st.bar_chart(df_cat.set_index("category"))

with col2:
    st.subheader("📰 Articles par source")
    st.bar_chart(df_src.set_index("source"))

st.divider()

# ===============================
# TIME SERIES
# ===============================
if df_day is not None:
    st.subheader("📅 Evolution des articles dans le temps")
    df_day["date"] = pd.to_datetime(df_day["date"], errors="coerce")
    df_day = df_day.dropna()
    st.line_chart(df_day.set_index("date"))
else:
    st.info("ℹ️ Pas encore de données journalières disponibles")

# ===============================
# TABLE VIEW
# ===============================
st.divider()
st.subheader("📄 Data Preview")

tab1, tab2 = st.tabs(["Categories", "Sources"])

with tab1:
    st.dataframe(df_cat)

with tab2:
    st.dataframe(df_src)
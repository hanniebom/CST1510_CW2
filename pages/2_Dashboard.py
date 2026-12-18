"""
2_Dashboard.py - Week 11: metrics and charts from the records table.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
user = require_login()

st.title("Dashboard")
st.caption(f"Signed in as {user}")

conn = connect_database()
df = get_all_records(conn)
conn.close()

# Summary metrics
st.metric("Total records", len(df))

for col in ["cases", "deaths", "recovered", "tests", "population", "active"]:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Pick numeric and text columns automatically so it works with any dataset
numeric_cols = [c for c in df.select_dtypes(include="number").columns if c != "row_id"]
text_cols = [c for c in df.columns if c not in numeric_cols and c != "row_id"]

if text_cols and numeric_cols:
    group_col = st.selectbox("Group by column", text_cols)
    sum_col = st.selectbox("Value to sum", numeric_cols)
    totals = df.groupby(group_col)[sum_col].sum().sort_values(ascending=False).head(10)
    st.subheader(f"Top 10 in {group_col} by {sum_col}")
    st.bar_chart(totals)

if numeric_cols:
    num_col = st.selectbox("Numeric column to chart", numeric_cols)
    st.subheader(f"{num_col} across records")
    st.line_chart(df[num_col])
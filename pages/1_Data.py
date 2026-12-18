"""
1_Data.py - Week 11: browse and search the records table.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
user = require_login()

st.title("Data")
st.caption(f"Signed in as {user}")

conn = connect_database()

columns = get_columns(conn)
col1, col2 = st.columns([1, 2])
with col1:
    column = st.selectbox("Search column", columns, format_func=str.capitalize)

with col2:
    query = st.text_input("Contains text")

if query.strip():
    df = search_records(conn, column, query.strip())
else:
    df = get_all_records(conn)

st.write(f"Showing **{len(df)}** rows.")
st.dataframe(df, use_container_width=True, hide_index=True, height=(len(df) + 1) * 35 + 3)

conn.close()
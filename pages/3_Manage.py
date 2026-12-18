"""
3_Manage.py - Week 11: add, update, and delete records in the database.
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import (
    add_record,
    delete_record,
    get_all_records,
    get_columns,
    update_record,
)
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
user = require_login()

st.title("Manage Records")
st.caption(f"Signed in as {user}")

conn = connect_database()
columns = get_columns(conn)
df = get_all_records(conn)

tab_add, tab_update, tab_delete = st.tabs(["Add", "Update", "Delete"])

with tab_add:
    with st.form("add_form"):
        new_values = {}
        for col in columns:
            new_values[col] = st.text_input(col.capitalize())
        added = st.form_submit_button("Add record")
    if added:
        add_record(conn, new_values)
        st.success("Record added.")
        st.rerun()

with tab_update:
    if len(df) > 0:
        row_id = st.number_input("Row ID to update", min_value=1, step=1)
        col_to_edit = st.selectbox("Column to update", columns, format_func=str.capitalize)
        new_val = st.text_input("New value")
        if st.button("Update record"):
            changed = update_record(conn, int(row_id), col_to_edit, new_val)
            if changed:
                st.success(f"Updated row {row_id}.")
                st.rerun()
            else:
                st.warning(f"No row found with ID {row_id}.")

with tab_delete:
    if len(df) > 0:
        del_id = st.number_input("Row ID to delete", min_value=1, step=1)
        if st.button("Delete record", type="primary"):
            deleted = delete_record(conn, int(del_id))
            if deleted:
                st.success(f"Deleted row {del_id}.")
                st.rerun()
            else:
                st.warning(f"No row found with ID {del_id}.")

conn.close()
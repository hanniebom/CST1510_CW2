"""
main.py - Week 11: Home page, with Register and Log In.

Run with:  streamlit run main.py
"""
import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user
from app_model.session import current_user, log_in, log_out

st.set_page_config(page_title="COVID-19 Data App", layout="wide")

conn = connect_database()
create_user_table(conn)

user = current_user()

if user is not None:
    st.title("COVID-19 Data App")
    st.success(f"Logged in as **{user}**.")
    st.write("Pick a page from the sidebar on the left.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    _, center, _ = st.columns([1, 1.2, 1])
    with center:
        st.title("COVID-19 Data App")
        st.caption("Global COVID-19 country data from disease.sh")
        tab_login, tab_register = st.tabs(["Log in", "Register"])

        with tab_login:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Log in", type="primary", use_container_width=True)
            if submitted:
                ok, message = login_user(conn, username, password)
                if ok:
                    log_in(username.strip())
                    st.rerun()
                else:
                    st.error(message)

        with tab_register:
            with st.form("register_form"):
                new_user = st.text_input("Choose a username")
                new_pass = st.text_input("Choose a password (8+ characters)", type="password")
                created = st.form_submit_button("Create account", type="primary", use_container_width=True)
            if created:
                ok, message = register_user(conn, new_user, new_pass)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()

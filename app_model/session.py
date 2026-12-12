"""
session.py - Week 11: keep track of who is logged in.
"""

import streamlit as st

def current_user():
    """Return the logged-in username, or None."""
    return st.session_state.get("username")

def log_in(username):
    st.session_state["username"] = username

def log_out():
    st.session_state.pop("username", None)

def require_login():
    """Call at the top of any page that needs a logged-in user. Stops the page if not."""
    user = current_user()
    if user is None:
        st.warning("Please log in on the Home page first.")
        st.stop()
    return user
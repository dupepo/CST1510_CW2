"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from pathlib import Path
from app_model.records import load_csv

st.set_page_config(page_title="QUAKEtracker", layout="centered")
init_session()

conn = connect_database()
create_user_table(conn)

# Load earthquake data if the records table does not exist
cur = conn.cursor()
cur.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='records'"
)

if cur.fetchone() is None:
    csv_file = Path(__file__).parent / "DATA" / "raw.csv"

    if csv_file.exists():
        load_csv(conn, csv_file)

st.title("QUAKEtracker")
st.write("Explore earthquake data, analyse activity and discover insights using our data dashboard.")

# Explore the app
st.subheader("Explore QUAKEtracker")

col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.page_link(
            "pages/1_Data.py",
            label="Earthquake Data",
            icon=":material/database:"
        )
        st.caption("Browse, search and sort earthquake records.")

    with st.container(border=True):
        st.page_link(
            "pages/2_Dashboard.py",
            label="Dashboard",
            icon=":material/monitoring:"
        )
        st.caption("Explore earthquake statistics and trends.")

with col2:
    with st.container(border=True):
        st.page_link(
            "pages/3_Manage.py",
            label="Manage Data",
            icon=":material/settings:"
        )
        st.caption("Add, edit and delete earthquake records.")

    with st.container(border=True):
        st.page_link(
            "pages/4_Ask_AI.py",
            label="Ask Earthy",
            icon=":material/chat:"
        )
        st.caption("Ask AI questions about earthquake activity.")

st.divider()

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in", use_container_width=True)
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register", use_container_width=True)
        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()
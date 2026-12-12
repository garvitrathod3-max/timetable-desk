"""Streamlit entry point. Run from the project root with streamlit run app.py."""

import os
import sqlite3
from pathlib import Path

import streamlit as st

import db
import ui

st.set_page_config(page_title="Timetable Desk", page_icon=str(db.ROOT / "assets/favicon.svg"),
                   layout="wide", initial_sidebar_state="collapsed")
st.html(db.ROOT / "assets" / "style.css")
# Browser checks can use an isolated seeded file without changing the project database.
path = Path(os.environ.get("TIMETABLE_DB", db.DB_PATH))
screens = {
    "Overview": ui.overview,
    "Assistant": ui.ask_screen,
    "Timetable": ui.timetable,
    "Add Class": ui.add_class,
    "History": ui.history_screen,
}

with st.container(key="desk"):
    page = st.session_state.setdefault("page", "Overview")
    entering = st.session_state.get("last_page") != page
    if entering:
        st.session_state.alternate = not st.session_state.get("alternate", False)
    st.session_state.last_page = page
    st.session_state.entering = entering
    ui.header(screens, page)
    if not path.is_file():
        st.error("The timetable database is missing. Run the setup command from the project folder.")
        st.code(r".\.venv\Scripts\python.exe -m scripts.seed", language="powershell")
        st.button("Retry")
    else:
        try:
            # Only navigation gets an entrance effect. Filter changes keep their controls.
            entrance = "enter" if st.session_state.alternate else "returning"
            with st.container(key=entrance if entering else "steady"):
                screens[page](path)
        except sqlite3.Error:
            st.error("Couldn’t load this page from the timetable database. Please try again.")
            st.button("Retry")

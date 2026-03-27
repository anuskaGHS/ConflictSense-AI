import streamlit as st

st.set_page_config(
    page_title="ConflictSense AI",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Import pages
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from pages import home, project, analyzer, about

# ── Router ────────────────────────────────────────────────────────────────────
page = st.query_params.get("page", "Home")

PAGE_MAP = {
    "Home":     home.render,
    "Project":  project.render,
    "Analyzer": analyzer.render,
    "About":    about.render,
}

render_fn = PAGE_MAP.get(page, home.render)
render_fn()

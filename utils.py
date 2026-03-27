import streamlit as st

# ── Shared CSS injected on every page ────────────────────────────────────────
GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

*, html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    box-sizing: border-box;
}

/* Restore Material font for internal Streamlit icons to prevent text ligatures (e.g., _arrow_right) */
.material-symbols-rounded, .material-icons, [data-testid="stIconMaterial"], [class*="Icon"], [data-testid="stExpanderToggleIcon"] {
    font-family: "Material Symbols Rounded", "Material Icons" !important;
}

/* Hide default Streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stSidebarNav"] { display: none; }
.block-container { padding-top: 0 !important; max-width: 1100px !important; }
section[data-testid="stSidebar"] { display: none !important; }

/* App background */
.stApp {
    background: linear-gradient(160deg, #060818 0%, #0d1b3e 50%, #0a0f23 100%);
    min-height: 100vh;
}

/* ── NAVBAR ── */
.navbar {
    position: sticky;
    top: 0;
    z-index: 9999;
    background: rgba(6, 8, 24, 0.92);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-bottom: 1px solid rgba(255, 107, 53, 0.2);
    padding: 0 2rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    height: 64px;
    margin-bottom: 0;
}

.navbar-brand, .navbar-brand:hover, .navbar-brand:active, .navbar-brand:visited, .navbar-brand:focus {
    display: flex;
    align-items: center;
    gap: 10px;
    text-decoration: none !important;
    border: none !important;
    box-shadow: none !important;
    outline: none !important;
    background: transparent !important;
}

.navbar-brand-icon {
    font-size: 1.5rem;
}

.navbar-brand-text {
    font-size: 1.05rem;
    font-weight: 800;
    background: linear-gradient(90deg, #ff6b35, #ffa07a);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -0.3px;
}

.navbar-links {
    display: flex;
    align-items: center;
    gap: 0.25rem;
}

.nav-link {
    color: #8899bb !important;
    text-decoration: none !important;
    padding: 0.45rem 1.1rem;
    border-radius: 8px;
    font-size: 0.9rem;
    font-weight: 500;
    transition: all 0.2s ease;
    border: 1px solid transparent;
    cursor: pointer;
}

.nav-link:hover {
    color: #ffffff !important;
    background: rgba(255, 107, 53, 0.1);
    border-color: rgba(255, 107, 53, 0.2);
}

.nav-link.active {
    color: #ff6b35 !important;
    background: rgba(255, 107, 53, 0.12);
    border-color: rgba(255, 107, 53, 0.35);
    font-weight: 600;
}

.nav-cta {
    background: linear-gradient(135deg, #ff6b35, #e85520) !important;
    color: white !important;
    padding: 0.45rem 1.2rem !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    border: none !important;
    margin-left: 0.5rem;
    transition: all 0.2s ease !important;
}

.nav-cta:hover {
    transform: translateY(-1px);
    box-shadow: 0 4px 15px rgba(255, 107, 53, 0.4) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #ff6b35, #e85520) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 0.65rem 1.8rem !important;
    font-size: 0.95rem !important;
    font-weight: 600 !important;
    transition: all 0.25s ease !important;
    letter-spacing: 0.3px !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(255,107,53,0.4) !important;
}

/* ── Cards ── */
.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    padding: 1.8rem;
    margin-bottom: 1.2rem;
    transition: border-color 0.3s;
}
.card:hover { border-color: rgba(255,107,53,0.3); }

/* ── Section headings ── */
.section-tag {
    display: inline-block;
    background: rgba(255,107,53,0.12);
    border: 1px solid rgba(255,107,53,0.3);
    color: #ff6b35;
    border-radius: 20px;
    padding: 3px 14px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    margin-bottom: 0.8rem;
}

.section-title {
    font-size: 2rem;
    font-weight: 800;
    color: #ffffff;
    line-height: 1.2;
    margin-bottom: 0.6rem;
}

.section-sub {
    color: #7a8ba0;
    font-size: 1rem;
    line-height: 1.7;
    margin-bottom: 1.5rem;
}

/* ── Divider ── */
.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(255,107,53,0.3), transparent);
    margin: 2.5rem 0;
}

/* ── Footer ── */
.site-footer {
    text-align: center;
    color: #3a4a5a;
    font-size: 0.82rem;
    margin-top: 4rem;
    padding: 2rem 0 1.5rem;
    border-top: 1px solid rgba(255,255,255,0.05);
    line-height: 2;
}

/* ── Streamlit overrides ── */
textarea {
    background: rgba(255,255,255,0.04) !important;
    border: 1.5px solid rgba(255,107,53,0.25) !important;
    border-radius: 10px !important;
    color: #e8edf2 !important;
}
textarea:focus {
    border-color: rgba(255,107,53,0.7) !important;
    box-shadow: 0 0 0 3px rgba(255,107,53,0.08) !important;
}
.stTextArea label { color: #aabbd0 !important; font-weight: 500 !important; }

div[data-testid="stExpander"] {
    background: rgba(255,255,255,0.02) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
}

[data-testid="stMetricValue"] { color: #ff6b35 !important; font-weight: 800 !important; }
[data-testid="stMetricLabel"] { color: #7a8ba0 !important; }

/* Spinner */
.stSpinner > div { border-top-color: #ff6b35 !important; }

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.03) !important;
    border-radius: 10px !important;
    gap: 4px !important;
}
.stTabs [data-baseweb="tab"] {
    color: #7a8ba0 !important;
    border-radius: 8px !important;
    font-weight: 500 !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(255,107,53,0.15) !important;
    color: #ff6b35 !important;
    font-weight: 600 !important;
}
</style>
"""

PAGES = {
    "Home": "Home",
    "Project": "Project",
    "Analyzer": "Analyzer",
    "About": "About",
}

def inject_css():
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

def navbar(current_page):
    """Render the sticky navbar with active state."""
    links_html = ""
    for label, page_key in PAGES.items():
        active_class = "active" if page_key == current_page else ""
        # Use query param navigation
        links_html += f'<a class="nav-link {active_class}" href="?page={page_key}" target="_self">{label}</a>'

    st.markdown(f"""
    <div class="navbar">
        <a class="navbar-brand" href="?page=Home" target="_self">
            <span class="navbar-brand-icon">🌍</span>
            <span class="navbar-brand-text">ConflictSense AI</span>
        </a>
        <div class="navbar-links">
            {links_html}
        </div>
    </div>
    """, unsafe_allow_html=True)


def footer():
    st.markdown("""
    <div class="site-footer">
        <strong style="color:#ff6b35;">© 2026 ConflictSense AI</strong> | Public Sentiment Analysis on Iran-USA Conflict 2026 | Anuska Ghosh<br>
    </div>
    """, unsafe_allow_html=True)

import streamlit as st
from utils import inject_css, navbar, footer

def render():
    inject_css()
    navbar("About")

    st.markdown("""
    <div style="padding:4rem 0 2rem; text-align:center;">
        <span class="section-tag">The Team</span>
        <div class="section-title" style="font-size:2.6rem; letter-spacing:-1.5px;">About This Project</div>
        <div class="hero-subtitle">
            Built as a comprehensive real-world application for analyzing geopolitical public sentiment.
            </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Project Card ─────────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">The Project</span>
    <div class="section-title" style="font-size:1.8rem;">ConflictSense AI</div>
    <div class="section-sub">
        ConflictSense AI is a real-world NLP project that demonstrates how Artificial Intelligence
        can be used to understand human emotions expressed in text. The project was built around
        one of the most trending and significant global events of 2026 - the Iran-USA Conflict.
    </div>
    <div class="section-sub">
        The goal was to design a complete Natural Language Processing pipeline from scratch -
        including custom dataset creation, text preprocessing, feature extraction, model training
        and real-world deployment as an interactive web application.
    </div>
    """, unsafe_allow_html=True)

    tech = [
        ("Python",          "Core programming language"),
        ("Scikit-learn",    "Machine learning models"),
        ("NLTK",            "NLP preprocessing toolkit"),
        ("Streamlit",       "Web application framework"),
        ("Pandas",          "Data manipulation"),
        ("TF-IDF",          "Feature extraction method"),
    ]
    st.markdown("""<div style="margin-bottom:0.5rem; color:#8899bb; font-size:0.82rem;
                    font-weight:600; text-transform:uppercase; letter-spacing:1px;">
                    Technologies Used</div>""", unsafe_allow_html=True)
    for tech_name, desc in tech:
        st.markdown(f"""
        <div style="display:flex; gap:12px; align-items:center; padding:0.85rem 1rem;
                    background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.06);
                    border-radius:10px; margin-bottom:0.5rem;">
            <div>
                <div style="color:#ffffff; font-size:0.88rem; font-weight:600;">{tech_name}</div>
                <div style="color:#5a6a7a; font-size:0.78rem;">{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Key Achievements ─────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">Achievements</span>
    <div class="section-title" style="font-size:1.8rem;">What We Accomplished</div>
    """, unsafe_allow_html=True)

    achievements = [
        ("Created Dataset",     "#ff6b35", "Created a unique 1,000-statement dataset on the Iran-USA Conflict 2026, a dataset not available anywhere online."),
        ("10-Step Pipeline",      "#a855f7", "Implemented the full NLP preprocessing pipeline from raw text collection to lemmatized tokens."),
        ("Dual Feature Methods",  "#3b82f6", "Applied both Bag of Words and TF-IDF feature extraction for comprehensive model training."),
        ("4 Model Combinations",  "#22c55e", "Trained and compared Naive Bayes and Logistic Regression with both feature methods."),
        ("97% Accuracy",          "#f59e0b", "Logistic Regression achieved 97% accuracy on the test dataset - a robust result for real-world NLP applications."),
        ("Live Deployment",       "#ef4444", "Deployed as a fully functional multi-page web application using Streamlit."),
    ]

    c1, c2, c3 = st.columns(3)
    for i, (title, color, desc) in enumerate(achievements):
        col = [c1, c2, c3][i % 3]
        col.markdown(f"""
        <div style="background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.07);
                    border-radius:14px; padding:1.4rem; margin-bottom:0.8rem; height:170px;
                    transition:border-color 0.3s;" onmouseover="this.style.borderColor='{color}44'"
                    onmouseout="this.style.borderColor='rgba(255,255,255,0.07)'">
            <div style="color:{color}; font-weight:700; font-size:0.92rem;
                        margin-bottom:0.4rem;">{title}</div>
            <div style="color:#5a6a7a; font-size:0.8rem; line-height:1.6;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Disclaimer ────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="background:rgba(245,158,11,0.06); border:1px solid rgba(245,158,11,0.2);
                border-radius:14px; padding:1.5rem 1.8rem;">
        <div style="color:#f59e0b; font-weight:700; font-size:0.9rem; margin-bottom:0.5rem;">
            Project Disclaimer
        </div>
        <div style="color:#7a8ba0; font-size:0.85rem; line-height:1.8;">
            This project was built independently to demonstrate practical, real-world data science applications.
            The dataset was AI-generated to simulate public opinion sentiment and does not represent the actual views
            of any real individual, organization or government. The sentiments classified by this model are for
            educational demonstration only.
        </div>
    </div>
    """, unsafe_allow_html=True)

    footer()

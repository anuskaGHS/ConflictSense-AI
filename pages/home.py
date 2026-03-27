import streamlit as st
from utils import inject_css, navbar, footer

def render():
    inject_css()
    navbar("Home")

    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; padding: 5rem 1rem 3rem;">
        <div style="display:inline-block; background:rgba(255,107,53,0.1); border:1px solid rgba(255,107,53,0.3);
                    border-radius:30px; padding:6px 18px; color:#ff6b35; font-size:0.8rem;
                    font-weight:600; letter-spacing:1px; text-transform:uppercase; margin-bottom:1.5rem;">
            Live Conflict · Iran – USA · 2026
        </div>
        <h1 style="font-size:3.4rem; font-weight:900; color:#ffffff; line-height:1.1;
                   letter-spacing:-2px; margin-bottom:1rem;">
            Understand What the<br>
            <span style="background:linear-gradient(90deg,#ff6b35,#ffa07a,#ff6b35);
                         -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                         background-clip:text;">World Is Feeling</span>
        </h1>
        <p style="color:#7a8ba0; font-size:1.15rem; max-width:600px; margin:0 auto 2.5rem;
                  line-height:1.8;">
            AI-powered sentiment analysis on public opinion about the Iran-USA Conflict 2026.
            Detect <strong style="color:#a855f7;">Fear</strong>,
            <strong style="color:#ef4444;">Anger</strong>,
            <strong style="color:#3b82f6;">Sadness</strong>,
            <strong style="color:#22c55e;">Hope</strong> &
            <strong style="color:#f59e0b;">Neutral</strong> sentiment instantly.
        </p>
        <a href="?page=Analyzer" target="_self" style="text-decoration:none;">
            <button style="background:linear-gradient(135deg,#ff6b35,#e85520); color:white;
                           border:none; border-radius:12px; padding:0.85rem 2.5rem;
                           font-size:1.05rem; font-weight:700; cursor:pointer;
                           box-shadow:0 8px 30px rgba(255,107,53,0.4); letter-spacing:0.3px;">
                Try the Analyzer →
            </button>
        </a>
        &nbsp;&nbsp;
        <a href="?page=Project" target="_self" style="text-decoration:none;">
            <button style="background:rgba(255,255,255,0.05); color:#ccd6e0;
                           border:1px solid rgba(255,255,255,0.12); border-radius:12px;
                           padding:0.85rem 2.5rem; font-size:1.05rem; font-weight:600;
                           cursor:pointer;">
                Learn More
            </button>
        </a>
    </div>
    """, unsafe_allow_html=True)

    # ── Stats ─────────────────────────────────────────────────────────────────
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    stats = [
        ("1,000", "Labeled Statements"),
        ("5", "Sentiment Classes"),
        ("97%", "Model Accuracy"),
        ("2", "ML Models Trained"),
    ]
    for col, (val, label) in zip([c1,c2,c3,c4], stats):
        col.markdown(f"""
        <div style="text-align:center; padding:1.2rem 0;">
            <div style="font-size:2.4rem; font-weight:900; color:#ff6b35;">{val}</div>
            <div style="color:#5a6a7a; font-size:0.85rem; font-weight:500; margin-top:4px;">{label}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Sentiment Cards ───────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; margin-bottom:2rem;">
        <span class="section-tag">What We Detect</span>
        <div class="section-title">5 Layers of Public Emotion</div>
        <div class="section-sub">Every statement about the conflict carries an emotion. Our model identifies which one.</div>
    </div>
    """, unsafe_allow_html=True)

    sentiments = [
        ("😨", "Fear", "#a855f7", "rgba(168,85,247,0.08)", "rgba(168,85,247,0.25)",
         "Statements expressing worry, panic or dread about what the Iran-USA conflict might bring."),
        ("😡", "Anger", "#ef4444", "rgba(239,68,68,0.08)", "rgba(239,68,68,0.25)",
         "Outrage and fury at political decisions, governments or the war itself."),
        ("😢", "Sadness", "#3b82f6", "rgba(59,130,246,0.08)", "rgba(59,130,246,0.25)",
         "Grief and heartbreak over the human suffering and losses caused by the conflict."),
        ("🕊️", "Hope", "#22c55e", "rgba(34,197,94,0.08)", "rgba(34,197,94,0.25)",
         "Optimism and belief that peace between Iran and USA is still achievable."),
        ("📰", "Neutral", "#f59e0b", "rgba(245,158,11,0.08)", "rgba(245,158,11,0.25)",
         "Factual, informational reporting on events without a strong emotional stance."),
    ]

    cols = st.columns(5)
    for col, (emoji, label, color, bg, border, desc) in zip(cols, sentiments):
        col.markdown(f"""
        <div style="background:{bg}; border:1px solid {border}; border-radius:14px;
                    padding:1.4rem 1rem; text-align:center; height:250px;">
            <div style="font-size:2.2rem; margin-bottom:0.5rem;">{emoji}</div>
            <div style="color:{color}; font-weight:700; font-size:1rem; margin-bottom:0.5rem;">{label}</div>
            <div style="color:#6a7a8a; font-size:0.78rem; line-height:1.5;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── How It Works ──────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; margin-bottom:2rem;">
        <span class="section-tag">The Pipeline</span>
        <div class="section-title">How It Works</div>
        <div class="section-sub">A complete NLP pipeline from raw text to accurate prediction.</div>
    </div>
    """, unsafe_allow_html=True)

    steps = [
        ("01", "Text Input", "You type any statement about the Iran-USA conflict in plain English."),
        ("02", "Preprocessing", "The text is cleaned - lowercased, punctuation removed, stopwords filtered, lemmatized."),
        ("03", "TF-IDF Vectorization", "Text is converted into numbers that capture word importance across the dataset."),
        ("04", "Prediction", "Logistic Regression model classifies the sentiment with 97% accuracy."),
    ]
    cols = st.columns(4)
    for col, (num, title, desc) in zip(cols, steps):
        col.markdown(f"""
        <div class="card" style="text-align:center;">
            <div style="font-size:2rem; font-weight:900; color:rgba(255,107,53,0.3);
                        font-family:monospace; margin-bottom:0.5rem;">{num}</div>
            <div style="color:#ffffff; font-weight:700; font-size:0.95rem;
                        margin-bottom:0.5rem;">{title}</div>
            <div style="color:#6a7a8a; font-size:0.82rem; line-height:1.6;">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── CTA ───────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="text-align:center; padding:2rem 0 3rem;">
        <div style="font-size:1.8rem; font-weight:800; color:#ffffff; margin-bottom:0.8rem;">
            Ready to analyze sentiment?
        </div>
        <div style="color:#7a8ba0; margin-bottom:1.8rem;">
            Type any statement and let the AI tell you what emotion it carries.
        </div>
        <a href="?page=Analyzer" target="_self" style="text-decoration:none;">
            <button style="background:linear-gradient(135deg,#ff6b35,#e85520); color:white;
                           border:none; border-radius:12px; padding:0.85rem 2.5rem;
                           font-size:1rem; font-weight:700; cursor:pointer;
                           box-shadow:0 8px 30px rgba(255,107,53,0.35);">
                Launch Sentiment Analyzer →
            </button>
        </a>
    </div>
    """, unsafe_allow_html=True)

    footer()

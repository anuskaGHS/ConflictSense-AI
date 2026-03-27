import streamlit as st
from utils import inject_css, navbar, footer

def render():
    inject_css()
    navbar("Project")

    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="padding:4rem 0 2rem; text-align:center;">
        <span class="section-tag">Real-World NLP Project</span>
        <div class="section-title" style="font-size:2.8rem; letter-spacing:-1.5px;">
            Project Overview
        </div>
        <div class="section-sub" style="max-width:650px; margin:0 auto;">
            A complete Natural Language Processing pipeline built for analyzing public sentiment on the Iran-USA Conflict 2026.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── What is NLP ───────────────────────────────────────────────────────────
    st.markdown("""
    <div style="margin-bottom:1rem;">
        <span class="section-tag">Background</span>
        <div class="section-title" style="font-size:1.8rem;">What is Natural Language Processing?</div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns([3, 2], gap="large")
    with c1:
        st.markdown("""
        <div class="section-sub">
            Natural Language Processing (NLP) is a branch of Artificial Intelligence that enables
            computers to understand, interpret and generate human language. It bridges the gap between
            human communication and machine understanding.
        </div>
        <div class="section-sub">
            NLP powers many tools we use daily, from Google's search engine to chatbots, email spam
            filters, autocomplete suggestions and voice assistants like Siri and Alexa. At its core,
            NLP converts unstructured text data into structured, meaningful information that machines
            can process and learn from.
        </div>
        <div class="section-sub">
            <strong style="color:#ff6b35;">Sentiment Analysis</strong> is one of the most widely used NLP
            applications. It identifies the emotional tone behind a piece of text, helping organizations
            understand public opinion, customer feedback and social trends at scale.
        </div>
        """, unsafe_allow_html=True)

    with c2:
        nlp_apps = [
            ("Search Engines", "Understanding query intent"),
            ("Chatbots", "Conversational AI systems"),
            ("Spam Filters", "Email classification"),
            ("Voice Assistants", "Speech to text processing"),
            ("Sentiment Analysis", "Opinion mining from text"),
        ]
        for title, desc in nlp_apps:
            st.markdown(f"""
            <div style="display:flex; align-items:center; gap:12px; padding:0.85rem 1rem;
                        background:rgba(255,255,255,0.03); border:1px solid rgba(255,255,255,0.07);
                        border-radius:10px; margin-bottom:0.6rem;">
                <div>
                    <div style="color:#ffffff; font-weight:600; font-size:0.88rem;">{title}</div>
                    <div style="color:#5a6a7a; font-size:0.78rem;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── About the Project ─────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">The Project</span>
    <div class="section-title" style="font-size:1.8rem;">About This Project</div>
    <div class="section-sub">
        This project builds a complete NLP pipeline to classify public sentiment about the
        Iran-USA Conflict 2026, one of the most trending geopolitical events of our time.
        Since no dataset existed for this topic, a unique custom dataset of 1,000 labeled
        statements was created from scratch, making this a robust tool for real-world sentiment analysis.
    </div>
    """, unsafe_allow_html=True)



    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Dataset ───────────────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">The Dataset</span>
    <div class="section-title" style="font-size:1.8rem;">Custom Dataset — Iran-USA Conflict 2026</div>
    <div class="section-sub">
        No ready-made dataset existed for this topic. We created an original dataset of 1,000
        public opinion statements - 200 per sentiment class - perfectly balanced to ensure
        unbiased model training.
    </div>
    """, unsafe_allow_html=True)

    sentiments = [
        ("😨", "Fear", "#a855f7", "rgba(168,85,247,0.12)", "200 statements", "Expressions of worry, anxiety and terror about the conflict's escalation."),
        ("😡", "Anger", "#ef4444", "rgba(239,68,68,0.12)", "200 statements", "Outrage at political decisions and the human cost of the war."),
        ("😢", "Sadness", "#3b82f6", "rgba(59,130,246,0.12)", "200 statements", "Grief and heartbreak over suffering and loss caused by the conflict."),
        ("🕊️", "Hope", "#22c55e", "rgba(34,197,94,0.12)", "200 statements", "Optimism, peace wishes and belief in diplomatic resolution."),
        ("📰", "Neutral", "#f59e0b", "rgba(245,158,11,0.12)", "200 statements", "Factual, informational reporting about conflict events."),
    ]
    for emoji, label, color, bg, count, desc in sentiments:
        st.markdown(f"""
        <div style="background:{bg}; border:1px solid {color}33; border-radius:12px;
                    padding:1rem 1.4rem; margin-bottom:0.7rem; display:flex; align-items:center; gap:16px;">
            <span style="font-size:1.8rem;">{emoji}</span>
            <div style="flex:1;">
                <div style="color:{color}; font-weight:700; font-size:0.95rem;">{label}</div>
                <div style="color:#7a8ba0; font-size:0.83rem;">{desc}</div>
            </div>
            <div style="background:{color}22; border:1px solid {color}44; border-radius:8px;
                        padding:4px 12px; color:{color}; font-size:0.8rem; font-weight:600;
                        white-space:nowrap;">{count}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Pipeline ──────────────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">Methodology</span>
    <div class="section-title" style="font-size:1.8rem;">The NLP Pipeline - 10 Steps</div>
    <div class="section-sub">
        Every raw text statement goes through a structured 10-step pipeline before the model
        makes its prediction.
    </div>
    """, unsafe_allow_html=True)

    pipeline = [
        ("01", "Text Data Collection", "Custom dataset of 1,000 statements created on the Iran-USA Conflict 2026 topic."),
        ("02", "Text Cleaning", "Removal of URLs, special symbols, extra spaces and unwanted characters."),
        ("03", "Lowercasing", "All text converted to lowercase for uniformity across the dataset."),
        ("04", "Punctuation Removal", "All punctuation marks stripped from the text."),
        ("05", "Number Handling", "Numeric values removed as they don't contribute to sentiment classification."),
        ("06", "Tokenization", "Sentences split into individual word tokens for word-level processing."),
        ("07", "Stopword Removal", "Common meaningless words like 'the', 'is', 'a' removed from tokens."),
        ("08", "Lemmatization", "Words reduced to their dictionary base form - 'running' becomes 'run'."),
        ("09", "Feature Extraction", "Text converted to numbers using Bag of Words (BoW) and TF-IDF methods."),
        ("10", "Model Building & Evaluation", "Naive Bayes and Logistic Regression trained and evaluated on the dataset."),
    ]
    c1, c2 = st.columns(2)
    for i, (num, title, desc) in enumerate(pipeline):
        col = c1 if i % 2 == 0 else c2
        col.markdown(f"""
        <div style="display:flex; gap:14px; padding:1rem; background:rgba(255,255,255,0.02);
                    border:1px solid rgba(255,255,255,0.06); border-radius:12px; margin-bottom:0.7rem;
                    align-items:flex-start; height:120px;">
            <div style="background:rgba(255,107,53,0.15); border:1px solid rgba(255,107,53,0.3);
                        border-radius:8px; padding:4px 10px; color:#ff6b35; font-weight:800;
                        font-size:0.78rem; font-family:monospace; min-width:36px; text-align:center; flex-shrink:0;">{num}</div>
            <div>
                <div style="color:#e8edf2; font-weight:600; font-size:0.9rem; margin-bottom:3px;">{title}</div>
                <div style="color:#5a6a7a; font-size:0.8rem; line-height:1.5;">{desc}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Models ────────────────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">Results</span>
    <div class="section-title" style="font-size:1.8rem;">Model Performance</div>
    <div class="section-sub">Four model combinations were trained and evaluated. Logistic Regression achieved the best results.</div>
    """, unsafe_allow_html=True)

    models = [
        ("Naive Bayes + BoW",             "0.950", "0.9530", "0.950", "0.9498", False),
        ("Naive Bayes + TF-IDF",           "0.945", "0.9488", "0.945", "0.9447", False),
        ("Logistic Regression + BoW",      "0.970", "0.9714", "0.970", "0.9700", True),
        ("Logistic Regression + TF-IDF",   "0.970", "0.9710", "0.970", "0.9700", True),
    ]
    header = ["Model", "Accuracy", "Precision", "Recall", "F1-Score"]
    header_html = "".join([f'<th style="padding:0.75rem 1rem; color:#ff6b35; font-size:0.82rem; text-align:center; font-weight:700; text-transform:uppercase; letter-spacing:0.5px;">{h}</th>' for h in header])
    rows_html = ""
    for model, acc, prec, rec, f1, best in models:
        bg = "rgba(255,107,53,0.07)" if best else "transparent"
        badge = ' <span style="background:rgba(34,197,94,0.15); color:#22c55e; border-radius:6px; padding:1px 8px; font-size:0.7rem; font-weight:700;">BEST</span>' if best else ""
        rows_html += f"""
        <tr style="background:{bg}; border-bottom:1px solid rgba(255,255,255,0.04);">
            <td style="padding:0.85rem 1rem; color:#ccd6e0; font-weight:500; font-size:0.88rem;">{model}{badge}</td>
            <td style="padding:0.85rem 1rem; color:#22c55e; font-weight:700; text-align:center;">{acc}</td>
            <td style="padding:0.85rem 1rem; color:#ccd6e0; text-align:center;">{prec}</td>
            <td style="padding:0.85rem 1rem; color:#ccd6e0; text-align:center;">{rec}</td>
            <td style="padding:0.85rem 1rem; color:#ccd6e0; text-align:center;">{f1}</td>
        </tr>"""

    st.markdown(f"""
    <div style="background:rgba(255,255,255,0.02); border:1px solid rgba(255,255,255,0.08);
                border-radius:14px; overflow:hidden;">
        <table style="width:100%; border-collapse:collapse;">
            <thead style="background:rgba(255,255,255,0.04);">
                <tr>{header_html}</tr>
            </thead>
            <tbody>{rows_html}</tbody>
        </table>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Outcomes ──────────────────────────────────────────────────────────────
    st.markdown("""
    <span class="section-tag">Outcomes</span>
    <div class="section-title" style="font-size:1.8rem;">Project Outcomes & Learning</div>
    """, unsafe_allow_html=True)

    outcomes = [
        ("Complete NLP Pipeline", "Implemented all 10 preprocessing steps - from raw text collection to model prediction - on a real-world dataset."),
        ("Original Dataset Creation", "Built a unique 1,000-statement dataset on the Iran-USA Conflict 2026 - a topic not available on any public platform."),
        ("Feature Engineering", "Applied both Bag of Words and TF-IDF techniques to convert text into meaningful numerical features."),
        ("Multi-Class Classification", "Successfully classified text into 5 emotion categories using Naive Bayes and Logistic Regression."),
        ("97% Accuracy", "Achieved 97% accuracy on the test set, demonstrating the effectiveness of the NLP pipeline."),
        ("Real-World Deployment", "Deployed the model as a live interactive web application using Streamlit."),
    ]
    c1, c2 = st.columns(2)
    for i, (title, desc) in enumerate(outcomes):
        col = c1 if i % 2 == 0 else c2
        col.markdown(f"""
        <div class="card">
            <div style="display:flex; gap:10px; align-items:flex-start;">
                <div>
                    <div style="color:#ffffff; font-weight:700; font-size:0.92rem; margin-bottom:4px;">{title}</div>
                    <div style="color:#5a6a7a; font-size:0.82rem; line-height:1.6;">{desc}</div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

    footer()

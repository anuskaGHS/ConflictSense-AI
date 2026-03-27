import streamlit as st
import pandas as pd
import re, string, os
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from utils import inject_css, navbar, footer

SENTIMENT_CONFIG = {
    "Fear":    {"emoji":"😨","color":"#a855f7","bg":"rgba(168,85,247,0.08)","border":"rgba(168,85,247,0.35)","bar":"#a855f7","desc":"This statement reflects feelings of worry, anxiety or terror about the Iran-USA conflict and its potential consequences."},
    "Anger":   {"emoji":"😡","color":"#ef4444","bg":"rgba(239,68,68,0.08)","border":"rgba(239,68,68,0.35)","bar":"#ef4444","desc":"This statement expresses frustration, outrage or fury — likely directed at political decisions, governments or the war itself."},
    "Sadness": {"emoji":"😢","color":"#3b82f6","bg":"rgba(59,130,246,0.08)","border":"rgba(59,130,246,0.35)","bar":"#3b82f6","desc":"This statement conveys deep grief, sorrow or heartbreak over the human cost and suffering caused by the conflict."},
    "Hope":    {"emoji":"🕊️","color":"#22c55e","bg":"rgba(34,197,94,0.08)","border":"rgba(34,197,94,0.35)","bar":"#22c55e","desc":"This statement reflects optimism, peace wishes or a belief that the Iran-USA conflict can be resolved through dialogue."},
    "Neutral": {"emoji":"📰","color":"#f59e0b","bg":"rgba(245,158,11,0.08)","border":"rgba(245,158,11,0.35)","bar":"#f59e0b","desc":"This statement is factual and informational — reporting on the conflict without expressing a strong personal emotion."},
}

EXAMPLES = [
    ("Fear",    "I'm terrified that this war between Iran and USA will spiral into a global catastrophe."),
    ("Anger",   "The politicians who started this war should be held accountable for every innocent death."),
    ("Sadness", "My heart breaks seeing families torn apart by this senseless Iran-USA conflict."),
    ("Hope",   "I truly believe peace between Iran and USA is still possible if leaders choose dialogue."),
    ("Neutral", "The United States launched airstrikes on Iranian military facilities on March 1, 2026."),
]

@st.cache_resource
def download_nltk():
    for pkg in ['punkt','punkt_tab','stopwords','wordnet','omw-1.4']:
        nltk.download(pkg, quiet=True)

@st.cache_resource
def load_model():
    download_nltk()
    base = os.path.dirname(os.path.dirname(__file__))
    df = pd.read_csv(os.path.join(base, 'iran_usa_conflict_sentiment.csv'))
    lemmatizer = WordNetLemmatizer()
    stop_words = set(stopwords.words('english'))

    def preprocess(text):
        text = text.lower()
        text = re.sub(r'http\S+|www\S+', '', text)
        text = text.translate(str.maketrans('', '', string.punctuation))
        text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
        text = re.sub(r'\d+', '', text)
        text = re.sub(r'\s+', ' ', text).strip()
        tokens = word_tokenize(text)
        tokens = [w for w in tokens if w not in stop_words and len(w) > 1]
        tokens = [lemmatizer.lemmatize(w) for w in tokens]
        return ' '.join(tokens)

    df['cleaned'] = df['text'].apply(preprocess)
    vectorizer = TfidfVectorizer(max_features=3000)
    X = vectorizer.fit_transform(df['cleaned'])
    model = LogisticRegression(max_iter=1000, random_state=42)
    model.fit(X, df['sentiment'])
    return model, vectorizer, preprocess

def render():
    inject_css()
    navbar("Analyzer")

    st.markdown("""
    <div style="padding:3.5rem 0 2rem; text-align:center;">
        <span class="section-tag">AI-Powered</span>
        <div class="section-title" style="font-size:2.6rem; letter-spacing:-1.5px;">
            Sentiment Analyzer
        </div>
        <div class="section-sub" style="max-width:540px; margin:0 auto;">
            Type any statement about the Iran-USA Conflict 2026 and the model will instantly
            classify its emotional sentiment.
        </div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Loading AI model..."):
        model, vectorizer, preprocess = load_model()

    # ── Input Area ────────────────────────────────────────────────────────────

    user_input = st.text_area(
        "Enter your statement:",
        placeholder="e.g. I am terrified that the Iran-USA war will spiral out of control and drag the entire world into conflict...",
        height=140,
        key="user_input"
    )

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        analyze = st.button("Analyze Sentiment", use_container_width=True)



    # ── Result ────────────────────────────────────────────────────────────────
    if analyze:
        if not user_input.strip():
            st.warning("Please enter a statement to analyze.")
        elif len(user_input.strip().split()) < 4:
            st.warning("Please enter a longer statement for a more accurate result.")
        else:
            with st.spinner("Analyzing sentiment..."):
                cleaned = preprocess(user_input)
                vec = vectorizer.transform([cleaned])
                sentiment = model.predict(vec)[0]
                proba = model.predict_proba(vec)[0]
                confidence = max(proba) * 100
                all_classes = model.classes_

            cfg = SENTIMENT_CONFIG[sentiment]

            # Main result card
            st.markdown(f"""
            <div style="background:{cfg['bg']}; border:2px solid {cfg['border']};
                        border-radius:20px; padding:2.5rem; text-align:center;
                        margin:1.5rem 0; animation: fadeSlide 0.4s ease;">
                <style>@keyframes fadeSlide {{from{{opacity:0;transform:translateY(12px)}}to{{opacity:1;transform:translateY(0)}}}}</style>
                <div style="font-size:4.5rem; margin-bottom:0.5rem;">{cfg['emoji']}</div>
                <div style="font-size:2.2rem; font-weight:900; color:{cfg['color']};
                            margin-bottom:0.6rem; letter-spacing:-0.5px;">{sentiment}</div>
                <div style="color:#aabbd0; font-size:0.95rem; max-width:480px;
                            margin:0 auto 1.5rem; line-height:1.7;">{cfg['desc']}</div>
                <div style="background:rgba(255,255,255,0.06); border-radius:20px;
                            height:10px; width:80%; margin:0 auto 0.5rem; overflow:hidden;">
                    <div style="width:{confidence:.1f}%; height:10px; border-radius:20px;
                                background:linear-gradient(90deg,{cfg['bar']}99,{cfg['bar']});
                                transition:width 1s ease;"></div>
                </div>
                <div style="color:{cfg['color']}; font-size:0.88rem; font-weight:600;">
                    Model Confidence: {confidence:.1f}%
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Probability breakdown
            st.markdown("""
            <div style="margin:1.5rem 0 0.8rem;">
                <div style="color:#8899bb; font-size:0.82rem; font-weight:600;
                            text-transform:uppercase; letter-spacing:1px;">
                    Probability Breakdown — All Sentiments
                </div>
            </div>
            """, unsafe_allow_html=True)

            for cls, prob in sorted(zip(all_classes, proba), key=lambda x: -x[1]):
                c = SENTIMENT_CONFIG[cls]
                pct = prob * 100
                is_top = cls == sentiment
                st.markdown(f"""
                <div style="display:flex; align-items:center; gap:12px; margin-bottom:0.55rem;
                            padding:0.7rem 1rem; background:{"rgba(255,255,255,0.04)" if is_top else "rgba(255,255,255,0.01)"};
                            border:1px solid {"rgba(255,255,255,0.1)" if is_top else "rgba(255,255,255,0.04)"};
                            border-radius:10px;">
                    <span style="font-size:1.2rem; width:28px; text-align:center;">{c['emoji']}</span>
                    <span style="color:{"#ffffff" if is_top else "#6a7a8a"}; font-weight:{"700" if is_top else "400"};
                                font-size:0.88rem; width:80px;">{cls}</span>
                    <div style="flex:1; background:rgba(255,255,255,0.06); border-radius:10px;
                                height:8px; overflow:hidden;">
                        <div style="width:{pct:.1f}%; height:8px; border-radius:10px;
                                    background:{c['bar']};"></div>
                    </div>
                    <span style="color:{c['color']}; font-size:0.85rem; font-weight:600;
                                min-width:48px; text-align:right;">{pct:.1f}%</span>
                </div>
                """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── Examples ──────────────────────────────────────────────────────────────
    st.markdown("""
    <div style="color:#8899bb; font-size:0.82rem; font-weight:600;
                text-transform:uppercase; letter-spacing:1px; margin-bottom:1rem;">
        Example Statements - Try These
    </div>
    """, unsafe_allow_html=True)

    for label, example in EXAMPLES:
        st.markdown(f"""
        <div style="padding:0.9rem 1rem; background:rgba(255,255,255,0.02);
                    border:1px solid rgba(255,255,255,0.07); border-radius:10px; margin-bottom: 0.8rem;">
            <div style="color:#ff6b35; font-size:0.78rem; font-weight:600;
                        margin-bottom:4px;">{label}</div>
            <div style="color:#8899bb; font-size:0.88rem; font-style:italic;">"{example}"</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)

    # ── How It Works ──────────────────────────────────────────────────────────
    with st.expander("How does the model work?"):
        st.markdown("""
        <div style="color:#aabbd0; line-height:1.9; font-size:0.92rem;">
        This app runs a complete <strong style="color:#ff6b35;">NLP Pipeline</strong> on your input text:<br><br>
        <strong style="color:#ffffff;">1. Preprocessing</strong> - Text is lowercased, cleaned of punctuation, URLs, numbers and special characters.<br>
        <strong style="color:#ffffff;">2. Tokenization</strong> - The sentence is split into individual word tokens.<br>
        <strong style="color:#ffffff;">3. Stopword Removal</strong> - Common meaningless words like "the", "is", "a" are removed.<br>
        <strong style="color:#ffffff;">4. Lemmatization</strong> - Words are reduced to their base dictionary form.<br>
        <strong style="color:#ffffff;">5. TF-IDF Vectorization</strong> - Text is converted into numerical features capturing word importance.<br>
        <strong style="color:#ffffff;">6. Logistic Regression</strong> - The trained model predicts the sentiment class with <strong style="color:#22c55e;">97% accuracy</strong>.<br><br>
        <strong style="color:#ffffff;">Dataset:</strong> 1,000 custom statements - 200 each for Fear, Anger, Sadness, Hope and Neutral.
        </div>
        """, unsafe_allow_html=True)

    footer()

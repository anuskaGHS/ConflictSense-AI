# 🌍 ConflictSense AI

**Live Conflict · Iran – USA · 2026**

ConflictSense AI is an interactive, web-based platform that performs AI-powered sentiment analysis on public opinion regarding the 2026 Iran-USA Conflict. Built with Streamlit and natural language processing libraries, it detects five distinct layers of public emotion instantly.

## 🎯 Features

- **Sentiment Analyzer**: Type or paste any text related to the conflict and instantly determine its underlying sentiment.
- **Five Emotion Classes**:
  - 😨 **Fear**: Worry, panic, or dread about potential consequences.
  - 😡 **Anger**: Outrage against political decisions or events.
  - 😢 **Sadness**: Grief over human suffering and losses.
  - 🕊️ **Hope**: Optimism for peace and resolution.
  - 📰 **Neutral**: Factual, unbiased reporting.
- **High-Accuracy ML Model**: Powered by a Logistic Regression model trained on 1,000 manually labeled statements with a 97% accuracy rate. 
- **Modern UI**: A visually appealing, responsive interface with a custom single-page routing system, modern typography, and dynamic CSS styling.

## 🛠️ Technology Stack

- **Frontend**: [Streamlit](https://streamlit.io/) with heavy custom CSS injections for a premium, single-page application feel.
- **Data Manipulation**: `pandas`
- **Machine Learning**: `scikit-learn` (TF-IDF Vectorization, Logistic Regression)
- **NLP Processing**: `nltk` (Tokenization, Lemmatization, Stopword removal)

## 🗂️ Project Structure

- `app.py`: The main entry point and page router.
- `utils.py`: Shared utilities including the custom navigation bar, footer, and global CSS styling.
- `pages/`: Contains the individual pages of the application:
  - `home.py`: The landing page with project overview and statistics.
  - `project.py`: Detailed information about the dataset and model architecture.
  - `analyzer.py`: The core interactive sentiment analysis tool.
  - `about.py`: Information about the project creator.
- `iran_usa_conflict_sentiment.csv`: The dataset containing labeled public statements.
- `requirements.txt`: Project dependencies.

## 🚀 How to Run Locally

1. **Clone the repository** (or download the project folder).
2. **Navigate** to the project directory:
   ```bash
   cd "Iran-USA Conflict"
   ```
3. **Install the dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: Ensure you have downloaded the necessary NLTK data (like `wordnet`, `omw-1.4`, and `stopwords`) if prompted during runtime.*
4. **Run the Streamlit application**:
   ```bash
   streamlit run app.py
   ```
5. **Open your browser** and navigate to `http://localhost:8501`.

## 🧠 The Pipeline: How It Works

1. **Text Input**: User submits a statement via the Analyzer interface.
2. **Preprocessing**: The text undergoes cleaning—lowercasing, punctuation removal, stopword filtering, and lemmatization.
3. **TF-IDF Vectorization**: Text is transformed into numerical features reflecting word importance.
4. **Prediction**: The trained model classifies the statement into one of the 5 sentiment categories.

## 📄 License & Attribution

© 2026 ConflictSense AI | Public Sentiment Analysis on Iran-USA Conflict 2026 | Anuska Ghosh

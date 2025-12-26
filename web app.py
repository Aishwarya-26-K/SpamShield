import streamlit as st
import joblib
import nltk
import string
import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.data.path.append("C:/nltk_data")

# Load model and vectorizer
model = joblib.load("svm_spam_model.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

# Preprocessing
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+|https\S+", '', text)
    text = re.sub(r"\d+", '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = word_tokenize(text)
    words = [word for word in words if word not in stopwords.words('english')]
    return ' '.join(words)

# Page config
st.set_page_config(page_title="SpamShield", page_icon="📬", layout="centered")

# Logo & header
st.markdown("<h1 style='text-align:center; color:#3a86ff;'>📬 SpamShield</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Protect yourself from spam with AI!</p>", unsafe_allow_html=True)

# Message input
user_input = st.text_area("✉️ Paste or type your message here", height=150)

if st.button("🔍 Analyze"):
    if not user_input.strip():
        st.warning("⚠️ Please enter a message.")
    else:
        cleaned = preprocess_text(user_input)
        vec = vectorizer.transform([cleaned])
        prediction = model.predict(vec)[0]
        confidence = model.predict_proba(vec)[0][prediction]

        color = "#ff4b4b" if prediction == 1 else "#3adb76"
        label = "SPAM ❌" if prediction == 1 else "HAM ✅"

        st.markdown(f"""
            <div style='padding: 20px; background-color: {color}; border-radius: 10px; text-align: center;'>
                <h2 style='color:white;'>{label}</h2>
                <p style='color:white;'>Confidence: {confidence*100:.2f}%</p>
            </div>
        """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("<small style='color:gray;'>© 2025 SpamShield by You 😎</small>", unsafe_allow_html=True)





  



# --- 3_Spam_Detector.py ---
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os
import json
from datetime import datetime

from utils.styling import apply_custom_background, display_logo


st.set_page_config(page_title="Spam Detector", page_icon="📩", layout="wide")
apply_custom_background()
display_logo()

st.title("📩 Spam Message Detector")

# --- Load model ---
model = joblib.load("save ML model/spam_classifier.pkl")

# --- Predict function ---
def predict_message(message):
    message = str(message)
    label_int = model.predict([message])[0]
    proba = model.predict_proba([message])[0]
    confidence = proba[label_int]
    label = "spam" if label_int == 1 else "ham"
    return label, confidence

# --- Save History ---
def save_history(user, msg, label, confidence):
    history_file = "history.json"
    if os.path.exists(history_file):
        try:
            with open(history_file, "r") as f:
                history = json.load(f)
            if not isinstance(history, dict):
                history = {}
        except Exception:
            history = {}
    else:
        history = {}

    if user not in history:
        history[user] = []

    history[user].append({
        "message": msg,
        "label": label,
        "confidence": float(confidence),
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

    with open(history_file, "w") as f:
        json.dump(history, f, indent=4)

# --- UI ---
message = st.text_area("Enter a message:", placeholder="Type or paste your message here...")
uploaded_file = st.file_uploader("Or upload a CSV/TXT file", type=["csv", "txt"])

if st.button("Analyze", type="primary"):
    if message.strip():
        label, confidence = predict_message(message)
        st.success(f"Prediction: **{label.upper()}** — Confidence: {confidence:.2f}")
        save_history("guest", message, label, confidence)
    elif uploaded_file is not None:
        filename = uploaded_file.name.lower()
        df = None

        try:
            if filename.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
                if 'message' not in df.columns:
                    uploaded_file.seek(0)
                    df = pd.read_csv(uploaded_file, header=None)
                    df.columns = ["message"]
            elif filename.endswith(".txt"):
                content = uploaded_file.read().decode("utf-8").splitlines()
                df = pd.DataFrame(content, columns=["message"])
        except Exception as e:
            st.error(f"Failed to read file: {e}")

        if df is not None and "message" in df.columns:
            st.markdown("### 🔍 Prediction Results:")
            spam_count, ham_count = 0, 0
            for i, msg in df["message"].dropna().items():
                label, confidence = predict_message(msg)
                st.write(f"**Message {i+1}:** {msg}")
                st.success(f"Prediction: **{label.upper()}** — Confidence: {confidence:.2f}")
                save_history("guest", msg, label, confidence)
                if label == "spam":
                    spam_count += 1
                else:
                    ham_count += 1
            st.info(f"✅ Total Ham: {ham_count} | 🚫 Total Spam: {spam_count}")
        else:
            st.warning("No valid messages found in the uploaded file.")
    else:
        st.warning("Please enter a message or upload a file.")


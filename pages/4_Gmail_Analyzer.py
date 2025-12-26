# --- 4_Gmail_Analyzer.py ---
import streamlit as st
from utils.styling import apply_custom_background, display_logo
import os
import json
import joblib
from datetime import datetime
import pandas as pd
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from bs4 import BeautifulSoup
import base64

st.set_page_config(page_title="Gmail Analyzer | SpamShield", page_icon="📬", layout="wide")
apply_custom_background()
display_logo()

st.title("📬 Gmail Inbox Spam Analyzer")

# Load ML model
model = joblib.load("save ML model/spam_classifier.pkl")

# Function to predict message label and confidence
def predict_message(message):
    message = str(message)
    label_int = model.predict([message])[0]
    proba = model.predict_proba([message])[0]
    confidence = proba[label_int]  # Probability of predicted class
    label = "spam" if label_int == 1 else "ham"
    return label, confidence

# Gmail API Scopes
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

# Gmail OAuth and Fetch Emails
def get_gmail_service():
    flow = InstalledAppFlow.from_client_secrets_file('gmail_credentials.json', SCOPES)
    creds = flow.run_local_server(port=0)
    service = build('gmail', 'v1', credentials=creds)
    return service

def get_unread_emails(service, max_results=5):
    results = service.users().messages().list(userId='me', labelIds=['INBOX'], q="is:unread", maxResults=max_results).execute()
    messages = results.get('messages', [])
    email_bodies = []

    for msg in messages:
        msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
        payload = msg_data.get('payload', {})
        parts = payload.get('parts', [])

        for part in parts:
            if part.get('mimeType') == 'text/plain':
                data = part['body'].get('data')
                if data:
                    decoded = base64.urlsafe_b64decode(data).decode("utf-8")
                    email_bodies.append(decoded)
                    break

    return email_bodies

# Run Gmail OAuth and Prediction
if st.button("🔓 Connect to Gmail and Analyze Unread Emails"):
    try:
        service = get_gmail_service()
        emails = get_unread_emails(service)

        if emails:
            st.subheader("📨 Unread Emails Analysis")
            for i, email in enumerate(emails):
                label, confidence = predict_message(email)
                st.markdown(f"**Email {i+1}:**")
                st.write(email[:200] + ("..." if len(email) > 200 else ""))
                st.success(f"Prediction: **{label.upper()}** — Confidence: {confidence:.2f}")
        else:
            st.info("No unread emails found.")

    except FileNotFoundError:
        st.error("`gmail_credentials.json` not found. Please add it to the root directory.")
    except HttpError as error:
        st.error(f"An error occurred: {error}")

st.markdown("""
<br><br>
---
<center>
    <small style="color:#0059b3;">&copy; 2025 SpamShield Gmail Analyzer</small>
</center>
""", unsafe_allow_html=True)
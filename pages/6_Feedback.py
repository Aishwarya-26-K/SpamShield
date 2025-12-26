# --- 6_Feedback.py ---
import streamlit as st
import json
from datetime import datetime
import os
from utils.styling import apply_custom_background, display_logo


st.set_page_config(page_title="Feedback | SpamShield", page_icon="💬", layout="centered")
apply_custom_background()
display_logo()

st.title("💬 Share Your Feedback")

username = st.session_state.get("username", "guest")
feedback = st.text_area("What would you like to tell us?", placeholder="Enter your feedback here...")

if st.button("Submit Feedback"):
    if feedback.strip():
        feedback_entry = {
            "user": username,
            "feedback": feedback,
            "time": str(datetime.now())
        }
        with open("feedback.json", "a") as f:
            json.dump(feedback_entry, f)
            f.write("\n")
        st.success("✅ Feedback submitted! Thank you.")
    else:
        st.warning("Please enter some feedback before submitting.")

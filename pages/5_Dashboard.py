# --- 5_Dashboard.py ---
import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
import streamlit as st
from utils.styling import apply_custom_background, display_logo


st.set_page_config(page_title="📊 Dashboard | SpamShield", page_icon="📊", layout="wide")
apply_custom_background()
display_logo()

st.title("📊 Spam Detection Dashboard")

# Load history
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

# User selector
if history:
    user_list = list(history.keys())
    selected_user = st.selectbox("Select User", user_list)

    user_data = history.get(selected_user, [])
    if user_data:
        df = pd.DataFrame(user_data)
        df["timestamp"] = pd.to_datetime(df["timestamp"])
        df = df.sort_values(by="timestamp", ascending=False)

        st.subheader("📄 Prediction History")
        st.dataframe(df, use_container_width=True)

        # Summary stats
        spam_count = sum(1 for x in user_data if x["label"] == "spam")
        ham_count = sum(1 for x in user_data if x["label"] == "ham")
        total = spam_count + ham_count
        spam_percent = (spam_count / total) * 100 if total else 0
        ham_percent = (ham_count / total) * 100 if total else 0

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📩 Total Messages", total)
        with col2:
            st.metric("✅ Ham", f"{ham_count} ({ham_percent:.1f}%)")
        with col3:
            st.metric("🚫 Spam", f"{spam_count} ({spam_percent:.1f}%)")

    else:
        st.warning("No prediction history for selected user.")
else:
    st.info("No history found yet. Use the Spam Detector to generate predictions.")

st.markdown("""
<br><br>
---
<center>
    <small style="color:#0059b3;">&copy; 2025 SpamShield Dashboard</small>
</center>
""", unsafe_allow_html=True)
